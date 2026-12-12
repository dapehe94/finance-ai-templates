#!/usr/bin/env python3
"""claude_settings_secret_audit.py - find ERP, bank and payment credentials that
Claude Code (and other coding agents) left in project files, before you push,
share a folder or build a Docker image.

Agents Finance template (https://agentsfinance.io), licence MIT-0.
Based on Claude Code's documentation on settings files and permissions and on
the research published by Apiiro, GitGuardian and Sysdig in November 2026.

It only READS. It never edits, deletes or rotates anything, and it never prints
a secret: every match is masked (first 4 characters + length).

What it checks, for every git repository under the folder you give it:
  1. Agent files present: .claude/settings.local.json, .claude/settings.json,
     CLAUDE.md, .mcp.json, .claude/.credentials.json, .codex/auth.json,
     .cursor/mcp.json, .gemini/settings.json
  2. Whether each one is tracked by git, and whether settings.local.json was
     EVER committed (git history, all branches)
  3. Whether the repository's OWN .gitignore ignores settings.local.json
     (Claude Code only writes the rule to your global git excludes file)
  4. Whether a Dockerfile exists and .dockerignore leaves .claude/ out
     (COPY . . copies the working tree, not the git index)
  5. Literal secrets inside permission rules, env blocks and MCP definitions,
     with finance-specific patterns (Stripe, Xero, QuickBooks/Intuit, Holded,
     Odoo, NetSuite, Sage, bank and database credentials) plus generic ones
     (Authorization/Bearer headers, VAR=value, URL user:password, -p flags)
  6. Broad allow rules such as Bash(curl *) that approve any request

Usage:
  python3 claude_settings_secret_audit.py ~/code            # scan all repos below
  python3 claude_settings_secret_audit.py . --no-history     # skip git history
  python3 claude_settings_secret_audit.py . --history-rotated  # after rotating what history held
  python3 claude_settings_secret_audit.py --selftest         # builds a fictitious repo and audits it

Writes claude_settings_audit.md and claude_settings_audit.csv in the current
folder (or --out DIR). Exit code 1 if there is any HIGH finding.
"""
import argparse, csv, fnmatch, json, os, re, shutil, subprocess, sys, tempfile

AGENT_FILES = [
    '.claude/settings.local.json', '.claude/settings.json', 'CLAUDE.md', '.mcp.json',
    '.claude/.credentials.json', '.codex/auth.json', '.cursor/mcp.json', '.gemini/settings.json',
]
LOGIN_FILES = {'.claude/.credentials.json', '.codex/auth.json'}  # agent sign-in tokens: never in a repo
SEV_ORDER = {'HIGH': 0, 'MEDIUM': 1, 'INFO': 2}

# (name, regex). Group 1, if present, is the secret value; otherwise the whole match.
PATTERNS = [
    ('Stripe live secret or restricted key', r'\b((?:sk|rk)_live_[A-Za-z0-9]{10,})'),
    ('Stripe test key', r'\b((?:sk|rk)_test_[A-Za-z0-9]{10,})'),
    ('Xero API call with a literal token', r'api\.xero\.com.{0,300}?Bearer\s+([A-Za-z0-9._\-]{20,})|Bearer\s+([A-Za-z0-9._\-]{20,}).{0,300}?api\.xero\.com'),
    ('QuickBooks/Intuit API call with a literal token', r'intuit\.com.{0,300}?Bearer\s+([A-Za-z0-9._\-]{20,})|Bearer\s+([A-Za-z0-9._\-]{20,}).{0,300}?intuit\.com'),
    ('Holded API key header', r'(?i)\bkey:\s*([a-f0-9]{24,})'),
    ('Odoo API key or password in a call', r'(?i)(?:odoo[^"\']{0,120}?(?:api[_-]?key|password|passwd)\s*[=:,]\s*[\'"]?)([^\s\'",)]{8,})'),
    ('NetSuite token-based auth secret', r'(?i)(?:consumer_secret|token_secret|oauth_token_secret|NETSUITE_[A-Z_]*SECRET)\s*[=:]\s*[\'"]?([^\s\'"]{8,})'),
    ('Client secret (OAuth app: Xero, Intuit, Sage, banks...)', r'(?i)(?:client[_-]?secret)\s*["\']?\s*[=:]\s*["\']?([^\s\'",]{8,})'),
    ('Database URI with password', r'\b((?:postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|mssql|redis)://[^\s:/@\'"]+:[^\s@\'"]+@[^\s\'"]+)'),
    ('URL with user:password', r'https?://[^\s/:@\'"]+:([^\s@/\'"]{4,})@'),
    ('Authorization / Bearer header with a literal value', r'(?i)(?:authorization:\s*(?:bearer|basic|token)\s+|bearer\s+)([A-Za-z0-9._~+/=\-]{16,})'),
    ('API key header with a literal value', r'(?i)(?:x-api-key|api-key|apikey|x-n8n-api-key|xero-tenant-id)\s*:\s*([A-Za-z0-9._\-]{16,})'),
    ('VAR=value secret before a command', r'\b([A-Z][A-Z0-9_]*(?:PASSWORD|PASSWD|PWD|TOKEN|SECRET|API_KEY|APIKEY|ACCESS_KEY|PRIVATE_KEY))=([^\s$\'"][^\s\'"]{5,})'),
    ('Password flag with a literal value', r'(?:sshpass\s+-p\s*|mysql[^"\']*?\s-p)([^\s$\'"][^\s\'"]{3,})'),
    ('AWS access key id', r'\b((?:AKIA|ASIA)[A-Z0-9]{16})\b'),
    ('Anthropic / OpenAI API key', r'\b((?:sk-ant-|sk-proj-)[A-Za-z0-9_\-]{20,})'),
    ('Private key block', r'(-----BEGIN [A-Z ]*PRIVATE KEY-----)'),
]
COMPILED = [(n, re.compile(p)) for n, p in PATTERNS]
SECRETISH_ENV = re.compile(r'(?i)(password|passwd|secret|token|api[_-]?key|private[_-]?key|access[_-]?key|credential)')
BROAD_RULES = re.compile(r'^Bash\((curl|wget|python3?|node|npx|psql|mysql|ssh|sshpass|bash|sh|http|httpie)( \*|:\*|\s*\*)?\)$')
VAR_REF = re.compile(r'^\$\{?[A-Za-z_][A-Za-z0-9_]*\}?$')


def mask(v):
    v = v or ''
    return (v[:4] + '…' if len(v) > 4 else '…') + f' ({len(v)} chars)'


def find_secrets(text):
    """Return list of (pattern name, masked value). Skips values that are $VARIABLE references."""
    out, seen = [], set()
    for name, rx in COMPILED:
        for m in rx.finditer(text):
            groups = [g for g in m.groups() if g] if m.groups() else []
            val = groups[-1] if groups else m.group(0)
            if VAR_REF.match(val) or val.startswith('$') or val.startswith('${'):
                continue
            if name.startswith('Authorization') and val.lower() in ('token', 'bearer'):
                continue
            key = (val,)
            if key in seen:
                continue
            seen.add(key)
            out.append((name, mask(val)))
    return out


def git(repo, *args, check=False):
    r = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(r.stderr.strip())
    return r


def find_repos(root):
    repos = []
    for dirpath, dirnames, filenames in os.walk(root):
        if '.git' in dirnames or '.git' in filenames:
            repos.append(dirpath)
        dirnames[:] = [d for d in dirnames if d not in ('.git', 'node_modules', '.venv', 'venv', '__pycache__')]
    return repos


def dockerignore_excludes_claude(repo):
    p = os.path.join(repo, '.dockerignore')
    if not os.path.exists(p):
        return False
    excluded = False
    for line in open(p, encoding='utf-8', errors='replace'):
        pat = line.strip()
        if not pat or pat.startswith('#'):
            continue
        neg = pat.startswith('!')
        pat = pat[1:] if neg else pat
        pat = pat.lstrip('/').rstrip('/')
        hit = any(fnmatch.fnmatch(t, pat) for t in ('.claude', '.claude/settings.local.json')) or pat in ('**/.claude', '.claude/**', '**/.claude/**', '*')
        if hit:
            excluded = not neg
    return excluded


def rules_and_env(path):
    """Yield (where, text) pieces from a JSON settings or MCP file; whole text if not JSON."""
    raw = open(path, encoding='utf-8', errors='replace').read()
    try:
        data = json.loads(raw)
    except Exception:
        yield ('file', raw)
        return
    perms = data.get('permissions', {}) if isinstance(data, dict) else {}
    for kind in ('allow', 'ask', 'deny'):
        for rule in perms.get(kind, []) or []:
            yield (f'permissions.{kind}', str(rule))
    env = data.get('env', {}) if isinstance(data, dict) else {}
    for k, v in (env or {}).items():
        yield (f'env.{k}', f'{k}={v}')
    servers = data.get('mcpServers', {}) if isinstance(data, dict) else {}
    for name, cfg in (servers or {}).items():
        yield (f'mcpServers.{name}', json.dumps(cfg))
    rest = {k: v for k, v in data.items() if k not in ('permissions', 'env', 'mcpServers')} if isinstance(data, dict) else data
    if rest:
        yield ('other keys', json.dumps(rest))


def audit_repo(repo, history=True, rotated=False):
    f = []
    def add(sev, check, file, detail, fix):
        f.append({'repo': repo, 'severity': sev, 'check': check, 'file': file, 'detail': detail, 'fix': fix})

    tracked = set(git(repo, 'ls-files').stdout.split('\n'))
    has_dockerfile = any(n.lower().startswith('dockerfile') or n.lower() in ('compose.yaml', 'docker-compose.yml')
                         for n in os.listdir(repo))
    # 3. repo-level ignore, without the user's global excludes file
    ign = subprocess.run(['git', '-C', repo, '-c', 'core.excludesFile=/dev/null', 'check-ignore', '-q', '--no-index',
                          '.claude/settings.local.json'], capture_output=True)
    if ign.returncode != 0:
        add('MEDIUM', 'Repo .gitignore does not ignore settings.local.json', '.gitignore',
            'Only your global git excludes file protects it; a fresh clone, another machine or a colleague can commit it.',
            'Add the line  **/.claude/settings.local.json  to the repository .gitignore and commit it.')
    if has_dockerfile and not dockerignore_excludes_claude(repo):
        add('HIGH', 'Docker build context includes .claude/', '.dockerignore',
            'A Dockerfile exists and .dockerignore does not exclude .claude/; COPY . . ships the working tree, ignored files included.',
            'Add  .claude/  (and CLAUDE.md, .mcp.json, .env if they hold secrets) to .dockerignore; rebuild and re-push images.')

    for rel in AGENT_FILES:
        path = os.path.join(repo, rel)
        exists = os.path.exists(path)
        is_tracked = rel in tracked
        if rel in LOGIN_FILES and (exists or is_tracked):
            add('HIGH', 'Agent sign-in token file inside the repository', rel,
                'This file is the coding agent\'s own login and should live only in your home folder.',
                'Remove it from the repo and history, sign out and sign in again to invalidate it.')
            continue
        if not exists:
            continue
        secrets = []
        for where, text in rules_and_env(path):
            for name, masked in find_secrets(text):
                secrets.append((where, name, masked))
            if rel.endswith('.json') and where.startswith('env.') and SECRETISH_ENV.search(where):
                val = text.split('=', 1)[1] if '=' in text else ''
                if val and not val.startswith('$') and not any(w == where for w, _, _ in secrets):
                    secrets.append((where, 'Secret-looking env variable with a literal value', mask(val)))
            if where == 'permissions.allow' and BROAD_RULES.match(text.strip()):
                add('MEDIUM', 'Broad allow rule', rel, f'{text.strip()} approves any such command, including one written by a prompt injection.',
                    'Replace it with a narrow prefix for the exact endpoint, with secrets as $VARIABLES, or move it to ask.')
        for where, name, masked in secrets:
            sev = 'HIGH' if (is_tracked or rel != '.claude/settings.local.json' or 'Stripe test' not in name) else 'MEDIUM'
            if 'Stripe test' in name:
                sev = 'MEDIUM'
            add(sev, f'Literal secret: {name}', rel, f'In {where}: {masked}' + (' — file is TRACKED by git' if is_tracked else ''),
                'Rotate the credential at the provider first, then delete the rule (/permissions) and use a $VARIABLE in commands.')
        if is_tracked and rel == '.claude/settings.local.json':
            add('HIGH', 'settings.local.json is tracked by git', rel,
                'Personal approvals (and any secret in them) go out with every push.',
                'git rm --cached .claude/settings.local.json, add it to .gitignore, rotate whatever it ever held.')
    # 2. history
    if history:
        log = git(repo, 'log', '--all', '--format=%h', '--', '.claude/settings.local.json').stdout.split()
        if log:
            hist = git(repo, 'log', '--all', '-p', '--format=', '--', '.claude/settings.local.json').stdout
            added = '\n'.join(l[1:] for l in hist.split('\n') if l.startswith('+') and not l.startswith('+++'))
            hs = find_secrets(added)
            sev = 'MEDIUM' if (rotated or not hs) else 'HIGH'
            add(sev, 'settings.local.json is in git history' + (' (rotation declared with --history-rotated)' if rotated else ''), '.claude/settings.local.json',
                f'{len(log)} commit(s) touched it; {len(hs)} secret-looking value(s) in past versions'
                + (': ' + '; '.join(f'{n} {m}' for n, m in hs[:5]) if hs else '') + '.',
                'Rotate every credential it ever held; history, forks and pushed images keep copies even if you rewrite history.')
    if not f:
        add('INFO', 'No findings', '', 'No agent file with literal secrets, no tracking or Docker exposure found.', 'Re-run before each push or image build.')
    return f


def write_reports(findings, outdir):
    findings.sort(key=lambda x: (SEV_ORDER[x['severity']], x['repo'], x['file']))
    n = {s: sum(1 for x in findings if x['severity'] == s) for s in SEV_ORDER}
    verdict = 'NO-GO: fix HIGH findings before you push, share or build' if n['HIGH'] else 'OK to push (review MEDIUM findings)'
    with open(os.path.join(outdir, 'claude_settings_audit.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['severity', 'repo', 'file', 'check', 'detail', 'fix'])
        w.writeheader()
        for x in findings:
            w.writerow({k: x[k] for k in w.fieldnames})
    with open(os.path.join(outdir, 'claude_settings_audit.md'), 'w', encoding='utf-8') as fh:
        fh.write(f"# Claude Code settings secret audit\n\nVerdict: **{verdict}**  \nHIGH {n['HIGH']} · MEDIUM {n['MEDIUM']} · INFO {n['INFO']}\n\n")
        fh.write('| Severity | Repo | File | Check | Detail | Fix |\n|---|---|---|---|---|---|\n')
        for x in findings:
            cells = [x['severity'], os.path.basename(os.path.abspath(x['repo'])), x['file'], x['check'], x['detail'], x['fix']]
            fh.write('| ' + ' | '.join(c.replace('|', '\\|') for c in cells) + ' |\n')
        fh.write('\nValues are masked (first 4 characters + length). Rotate before you clean up.\n')
    return n, verdict


def selftest(outdir):
    tmp = tempfile.mkdtemp(prefix='cc-audit-')
    repo = os.path.join(tmp, 'month-end-scripts')
    os.makedirs(os.path.join(repo, '.claude'))
    def run(*a):
        subprocess.run(['git', '-C', repo, *a], check=True, capture_output=True)
    subprocess.run(['git', 'init', '-q', repo], check=True)
    run('config', 'user.email', 'test@example.com'); run('config', 'user.name', 'Test')
    # Fictitious values only. They look like real formats but are invented.
    fake_xero = 'eyJhbGciOiJSUzI1NiIsImtpZCI6ImZha2UifQ.ZmFrZXRva2VuZm9yYXVkaXR0ZXN0'
    fake_stripe = 'sk_live_' + 'FAKE0000000000000000000000'
    fake_holded = 'a1b2c3d4e5f60718293a4b5c6d7e8f90'
    local = {'permissions': {'allow': [
        f'Bash(curl -s -H "Authorization: Bearer {fake_xero}" -H "xero-tenant-id: $XERO_TENANT_ID" https://api.xero.com/api.xro/2.0/Invoices?where=Status=="AUTHORISED")',
        f'Bash(curl https://api.stripe.com/v1/balance_transactions -u {fake_stripe}:)',
        f'Bash(curl -H "key: {fake_holded}" https://api.holded.com/api/invoicing/v1/documents/purchase)',
        'Bash(PGPASSWORD=Gl-Cl0se-2026 psql -h db.internal -U finance -c "select * from gl_balances")',
        'Bash(curl *)',
        'Bash(curl -H "Authorization: Bearer $QBO_ACCESS_TOKEN" https://quickbooks.api.intuit.com/v3/company/$QBO_REALM/reports/TrialBalance)',
        'Bash(python3 scripts/close_checks.py *)',
    ]}}
    open(os.path.join(repo, '.claude', 'settings.local.json'), 'w').write(json.dumps(local, indent=2))
    shared = {'permissions': {'deny': ['Read(./.env)', 'Read(./secrets/**)']},
              'env': {'ODOO_URL': 'https://erp.example.com', 'ODOO_API_KEY': '7f3e9a1c5b2d4e6f8a0b1c2d3e4f5a6b7c8d9e0f'}}
    open(os.path.join(repo, '.claude', 'settings.json'), 'w').write(json.dumps(shared, indent=2))
    open(os.path.join(repo, 'Dockerfile'), 'w').write('FROM python:3.12-slim\nWORKDIR /app\nCOPY . .\nCMD ["python3","scripts/close_checks.py"]\n')
    open(os.path.join(repo, '.gitignore'), 'w').write('.env\n__pycache__/\n')
    os.makedirs(os.path.join(repo, 'scripts'))
    open(os.path.join(repo, 'scripts', 'close_checks.py'), 'w').write('print("ok")\n')
    run('add', '-A'); run('commit', '-q', '-m', 'close scripts')  # settings.local.json gets committed: the mistake
    findings_before = audit_repo(repo)
    nb, vb = write_reports(list(findings_before), outdir)
    os.replace(os.path.join(outdir, 'claude_settings_audit.md'), os.path.join(outdir, 'selftest-before.md'))
    os.replace(os.path.join(outdir, 'claude_settings_audit.csv'), os.path.join(outdir, 'selftest-before.csv'))
    # The fixes (rotation is done at each provider and cannot be simulated here)
    clean = {'permissions': {'allow': [
        'Bash(curl -s -H "Authorization: Bearer $XERO_ACCESS_TOKEN" -H "xero-tenant-id: $XERO_TENANT_ID" https://api.xero.com/api.xro/2.0/Invoices*)',
        'Bash(python3 scripts/close_checks.py *)']}}
    open(os.path.join(repo, '.claude', 'settings.local.json'), 'w').write(json.dumps(clean, indent=2))
    shared['env'] = {'ODOO_URL': 'https://erp.example.com'}
    open(os.path.join(repo, '.claude', 'settings.json'), 'w').write(json.dumps(shared, indent=2))
    open(os.path.join(repo, '.gitignore'), 'a').write('**/.claude/settings.local.json\n')
    open(os.path.join(repo, '.dockerignore'), 'w').write('.git\n.env\n.claude/\nCLAUDE.md\n.mcp.json\n')
    run('rm', '-q', '--cached', '.claude/settings.local.json'); run('add', '-A'); run('commit', '-q', '-m', 'untrack local settings')
    findings_after = audit_repo(repo)
    na, va = write_reports(list(findings_after), outdir)
    os.replace(os.path.join(outdir, 'claude_settings_audit.md'), os.path.join(outdir, 'selftest-after.md'))
    os.replace(os.path.join(outdir, 'claude_settings_audit.csv'), os.path.join(outdir, 'selftest-after.csv'))
    findings_rot = audit_repo(repo, rotated=True)
    nr, vr = write_reports(list(findings_rot), outdir)
    os.replace(os.path.join(outdir, 'claude_settings_audit.md'), os.path.join(outdir, 'selftest-after-rotation.md'))
    os.replace(os.path.join(outdir, 'claude_settings_audit.csv'), os.path.join(outdir, 'selftest-after-rotation.csv'))
    shutil.rmtree(tmp)
    print(f'selftest before fixes: HIGH {nb["HIGH"]} MEDIUM {nb["MEDIUM"]} -> {vb}')
    print(f'selftest after fixes:  HIGH {na["HIGH"]} MEDIUM {na["MEDIUM"]} -> {va}')
    print(f'selftest after rotation declared: HIGH {nr["HIGH"]} MEDIUM {nr["MEDIUM"]} -> {vr}')
    ok = nr['HIGH'] == 0 and nb['HIGH'] > 0 and any('history' in x['check'] for x in findings_after) and not any(
        x['check'].startswith('Literal secret') for x in findings_after)
    print('SELFTEST', 'PASSED' if ok else 'FAILED')
    return 0 if ok else 2


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('root', nargs='?', default='.', help='folder that contains one or more git repositories')
    ap.add_argument('--no-history', action='store_true', help='do not read git history')
    ap.add_argument('--history-rotated', action='store_true',
                    help='you have rotated every credential found in history: report it as MEDIUM, not HIGH')
    ap.add_argument('--out', default='.', help='folder for the reports')
    ap.add_argument('--selftest', action='store_true', help='audit a fictitious repository built on the fly')
    a = ap.parse_args()
    if shutil.which('git') is None:
        sys.exit('git is required')
    if a.selftest:
        sys.exit(selftest(a.out))
    repos = find_repos(os.path.abspath(a.root))
    if not repos:
        sys.exit(f'No git repository found under {a.root}')
    findings = []
    for r in repos:
        findings += audit_repo(r, history=not a.no_history, rotated=a.history_rotated)
    n, verdict = write_reports(findings, a.out)
    print(f'{len(repos)} repositories · HIGH {n["HIGH"]} · MEDIUM {n["MEDIUM"]} · {verdict}')
    print('Reports: claude_settings_audit.md, claude_settings_audit.csv')
    sys.exit(1 if n['HIGH'] else 0)


if __name__ == '__main__':
    main()
