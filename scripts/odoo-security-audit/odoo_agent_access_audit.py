#!/usr/bin/env python3
"""odoo_agent_access_audit.py - read-only access audit of an Odoo database
before (and after) you connect an AI agent or MCP server to it.

Agents Finance template (https://agentsfinance.io), licence MIT-0.
Built on Odoo's documented external APIs (JSON-2 in Odoo 19+, XML-RPC in 17/18)
and on the fields Odoo itself uses for 2FA, login cooldown and API keys.

It only READS. It never changes users, keys or settings.
Run it with an administrator API key (Settings access is needed to see every
user's API keys and the system parameters). Keep the key in an environment
variable, never in the command line or in a file under version control.

  export ODOO_API_KEY=...            # a 1-day key is enough (Odoo 20: scope RPC)
  python3 odoo_agent_access_audit.py --url https://erp.example.com --db mydb \
      --company-domain example.com --agent-login ai-agent@example.com

  python3 odoo_agent_access_audit.py --selftest     # no server needed
"""
import argparse, csv, datetime as dt, json, os, sys, urllib.request, xmlrpc.client

ACCOUNTING_GROUPS = {
    'account.group_account_manager': 'Accounting administrator',
    'account.group_account_user': 'Full accounting (can post entries)',
    'account.group_account_invoice': 'Invoicing',
}
ADMIN_GROUP = 'base.group_system'
SEV_ORDER = {'HIGH': 0, 'MEDIUM': 1, 'INFO': 2}


# --------------------------------------------------------------------------- backends
class Json2:
    """Odoo 19+ JSON-2 API: POST /json/2/<model>/<method>, bearer API key."""
    def __init__(self, url, db, key):
        self.url, self.db, self.key = url.rstrip('/'), db, key

    def call(self, model, method, **params):
        req = urllib.request.Request(
            f'{self.url}/json/2/{model}/{method}', data=json.dumps(params).encode(),
            headers={'Authorization': f'bearer {self.key}', 'X-Odoo-Database': self.db,
                     'Content-Type': 'application/json; charset=utf-8',
                     'User-Agent': 'odoo_agent_access_audit/1.0'})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())


class XmlRpc:
    """Odoo 17/18 (deprecated in 19, removal announced for Odoo 22): /xmlrpc/2."""
    def __init__(self, url, db, login, key):
        self.db, self.key = db, key
        common = xmlrpc.client.ServerProxy(f'{url.rstrip("/")}/xmlrpc/2/common', allow_none=True)
        self.uid = common.authenticate(db, login, key, {})
        if not self.uid:
            sys.exit('Authentication failed (check login and API key).')
        self.obj = xmlrpc.client.ServerProxy(f'{url.rstrip("/")}/xmlrpc/2/object', allow_none=True)

    def call(self, model, method, **params):
        args = []
        if method == 'search_read':
            args = [params.pop('domain', [])]
        return self.obj.execute_kw(self.db, self.uid, self.key, model, method, args, params)


class Fake:
    """Fictitious database for --selftest (mirrors the shapes Odoo returns)."""
    def __init__(self, data):
        self.d = data

    def call(self, model, method, **p):
        if method == 'fields_get':
            return {f: {'type': 'x'} for f in self.d['fields']}
        if model == 'ir.model.data':
            mod, name = p['domain'][0][2], p['domain'][1][2]
            gid = self.d['xmlids'].get(f'{mod}.{name}')
            return [{'res_id': gid}] if gid else []
        if model == 'ir.config_parameter':
            return [{'key': k, 'value': v} for k, v in self.d['params'].items()]
        if model == 'res.users':
            return [u for u in self.d['users'] if u['share'] == p['domain'][1][2]]
        if model == 'res.users.apikeys':
            return self.d['keys']
        raise ValueError((model, method))


# --------------------------------------------------------------------------- helpers
def parse_dt(v):
    if not v:
        return None
    return dt.datetime.strptime(v[:19], '%Y-%m-%d %H:%M:%S')


def domain_of(user):
    for v in (user.get('login') or '', user.get('email') or ''):
        if '@' in v:
            return v.rsplit('@', 1)[1].lower()
    return ''


def audit(api, company_domains, agent_login=None, stale_days=90, max_key_days=90, now=None):
    now = now or dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    findings = []

    def add(sev, check, subject, detail, fix):
        findings.append({'severity': sev, 'check': check, 'subject': subject, 'detail': detail, 'fix': fix})

    # group ids from xml ids
    gid = {}
    for xid in list(ACCOUNTING_GROUPS) + [ADMIN_GROUP]:
        mod, name = xid.split('.')
        r = api.call('ir.model.data', 'search_read', domain=[['module', '=', mod], ['name', '=', name]], fields=['res_id'])
        if r:
            gid[xid] = r[0]['res_id']
    ufields = api.call('res.users', 'fields_get', attributes=['type'])
    gfield = 'all_group_ids' if 'all_group_ids' in ufields else 'groups_id'
    has_totp = 'totp_enabled' in ufields

    params = {p['key']: p['value'] for p in api.call(
        'ir.config_parameter', 'search_read',
        domain=[['key', 'in', ['auth_totp.policy', 'base.login_cooldown_after', 'base.login_cooldown_duration']]],
        fields=['key', 'value'])}
    policy = params.get('auth_totp.policy')

    # C01 2FA policy
    if not policy:
        add('HIGH', 'C01 2FA policy', 'database', 'Two-factor authentication is not enforced; a guessed password is enough to log in.',
            'Settings > Permissions > Enforce two-factor authentication (Employees only, or All users).')
    else:
        add('INFO', 'C01 2FA policy', 'database', f'2FA enforced: {policy}. Users without an authenticator app get an e-mail code.',
            'Ask users with accounting rights to enable an authenticator app (stronger than the e-mail code).')

    # C02 login cooldown
    after = int(params.get('base.login_cooldown_after', 5))
    dur = int(params.get('base.login_cooldown_duration', 60))
    if after == 0:
        add('HIGH', 'C02 Login cooldown', 'database', 'base.login_cooldown_after = 0: login rate limiting is switched off.',
            'Set it back to 5 (the default) in Settings > Technical > System Parameters.')
    else:
        add('INFO', 'C02 Login cooldown', 'database',
            f'Cooldown after {after} failures for {dur}s, counted per source IP and per server process.',
            'Add fail2ban or proxy rate limiting on "Login failed" log lines (Odoo deployment docs).')

    internal = api.call('res.users', 'search_read', domain=[['active', '=', True], ['share', '=', False]],
                        fields=['login', 'name', 'email', 'login_date', 'create_date', gfield] + (['totp_enabled'] if has_totp else []))
    portal = api.call('res.users', 'search_read', domain=[['active', '=', True], ['share', '=', True]], fields=['login'])
    internal = [u for u in internal if u['login'] not in ('__system__', 'public', 'portaltemplate', 'default')]

    def roles(u):
        gs = set(u.get(gfield) or [])
        out = [label for xid, label in ACCOUNTING_GROUPS.items() if gid.get(xid) in gs]
        if gid.get(ADMIN_GROUP) in gs:
            out.insert(0, 'Settings administrator')
        return out

    admins = [u for u in internal if gid.get(ADMIN_GROUP) in set(u.get(gfield) or [])]
    by_id = {u['id']: u for u in internal}
    company_domains = [d.lower() for d in company_domains]

    for u in internal:
        r = roles(u)
        sensitive = bool(r)
        # C03 users without 2FA
        if has_totp and not u.get('totp_enabled') and not policy:
            add('HIGH' if sensitive else 'MEDIUM', 'C03 No 2FA', u['login'],
                f'Internal user without 2FA. Rights: {", ".join(r) or "internal user"}.',
                'Enable 2FA for this user or enforce it database-wide (C01).')
        # C04 external collaborators with internal access
        d = domain_of(u)
        if company_domains and d and d not in company_domains:
            add('HIGH' if sensitive and not u.get('totp_enabled') else 'MEDIUM', 'C04 External collaborator', u['login'],
                f'Internal account from another domain ({d}). Rights: {", ".join(r) or "internal user"}.',
                'Confirm it is still needed, require an authenticator app, set an end date and review rights to the minimum.')
        # C05 stale accounts
        last = parse_dt(u.get('login_date'))
        created = parse_dt(u.get('create_date'))
        if last and (now - last).days > stale_days:
            add('MEDIUM', 'C05 Stale account', u['login'], f'Last login {(now - last).days} days ago. Rights: {", ".join(r) or "internal user"}.',
                'Archive the user or remove its rights.')
        elif not last and created and (now - created).days > 14 and u['login'] != agent_login:
            add('MEDIUM', 'C05 Stale account', u['login'], 'Never logged in (created more than 14 days ago).',
                'Archive the user if nobody uses it.')
        # C06 default admin login
        if u['login'] == 'admin':
            add('MEDIUM', 'C06 Default login', u['login'], 'An administrator still uses the login "admin", the first one an attacker tries.',
                'Rename the login (Odoo deployment docs: do not use "admin").')

    # C07 number of administrators
    if len(admins) > 2:
        add('MEDIUM', 'C07 Too many administrators', 'database',
            f'{len(admins)} users have Settings administrator rights: ' + ', '.join(a['login'] for a in admins) + '.',
            'Keep two named administrators at most; nobody uses them for day-to-day work.')

    # C08 API keys
    keys = api.call('res.users.apikeys', 'search_read', domain=[], fields=['name', 'user_id', 'scope', 'create_date', 'expiration_date'])
    for k in keys:
        owner_id = k['user_id'][0] if isinstance(k['user_id'], list) else k['user_id']
        owner = by_id.get(owner_id, {})
        label = f'key "{k["name"]}" (scope: {k.get("scope") or "global"}) of {owner.get("login", owner_id)}'
        exp = parse_dt(k.get('expiration_date'))
        created = parse_dt(k.get('create_date'))
        if not exp:
            add('HIGH', 'C08 API key never expires', label, 'Persistent key: if it leaks it works until someone deletes it.',
                'Delete it and create a new key with an expiry date (rotate every 90 days or less).')
        elif (exp - now).days > max_key_days:
            add('MEDIUM', 'C08 API key lifetime', label, f'Expires in {(exp - now).days} days (limit set for this audit: {max_key_days}).',
                'Recreate it with a shorter lifetime.')
        if created and (now - created).days > 365:
            add('MEDIUM', 'C08 Old API key', label, f'Created {(now - created).days} days ago.', 'Check it is still used; rotate or delete it.')
        if owner and gid.get(ADMIN_GROUP) in set(owner.get(gfield) or []) and owner.get('login') != agent_login:
            add('INFO', 'C08 Administrator key', label, 'Key of a Settings administrator: whoever holds it has full rights.',
                'Use it only for admin scripts with a 1-day expiry; never give it to an agent.')

    # C09 the agent account
    if agent_login:
        a = next((u for u in internal if u['login'] == agent_login), None)
        if not a:
            add('HIGH', 'C09 Agent account', agent_login, 'No active internal user with this login.', 'Create a dedicated user for the agent.')
        else:
            gs = set(a.get(gfield) or [])
            if gid.get(ADMIN_GROUP) in gs:
                add('HIGH', 'C09 Agent is administrator', agent_login, 'The agent user has Settings administrator rights.',
                    'Remove them. An agent never needs to manage users, keys or modules.')
            if gid.get('account.group_account_manager') in gs:
                add('HIGH', 'C09 Agent is accounting administrator', agent_login,
                    'The agent can change the chart of accounts, journals, taxes and lock dates.',
                    'Give it Invoicing (or read-only accounting) for the first phase.')
            elif gid.get('account.group_account_user') in gs:
                add('MEDIUM', 'C09 Agent can post entries', agent_login, 'Full accounting rights: the agent can post and reconcile.',
                    'Start with Invoicing or read-only accounting and leave posting to a person.')
            if not policy and has_totp and not a.get('totp_enabled'):
                add('MEDIUM', 'C09 Agent password works over RPC', agent_login,
                    'Without 2FA, the external API also accepts this user\'s password, not only API keys.',
                    'Enforce 2FA (C01): Odoo then only accepts API keys for RPC calls.')
            akeys = [k for k in keys if (k['user_id'][0] if isinstance(k['user_id'], list) else k['user_id']) == a['id']]
            if not akeys:
                add('INFO', 'C09 Agent keys', agent_login, 'The agent user has no API key yet.', 'Create one with a short expiry when you connect it.')
            for k in akeys:
                if k.get('scope') in (None, False, '', 'rpc'):
                    add('INFO', 'C09 Agent key is global', f'key "{k["name"]}"', 'This key works for the whole external API (no scope, or the generic "rpc" scope), not only for an MCP server.',
                        'On Odoo 20, connect the MCP client with OAuth or a key created with the MCP scope.')

    if portal:
        add('INFO', 'C10 Portal users', 'database', f'{len(portal)} active portal users' +
            (' (not covered by the "Employees only" 2FA policy).' if policy == 'employee_required' else '.'),
            'Choose "All users" if portal accounts can see invoices or personal data.')

    findings.sort(key=lambda f: (SEV_ORDER[f['severity']], f['check'], f['subject']))
    verdict = 'NO-GO' if any(f['severity'] == 'HIGH' for f in findings) else 'GO with review'
    summary = {'verdict': verdict, 'internal_users': len(internal), 'admins': len(admins), 'api_keys': len(keys),
               'high': sum(f['severity'] == 'HIGH' for f in findings),
               'medium': sum(f['severity'] == 'MEDIUM' for f in findings),
               'info': sum(f['severity'] == 'INFO' for f in findings)}
    return summary, findings


def report_md(summary, findings, title):
    lines = [f'# {title}', '',
             f'**Verdict: {summary["verdict"]}** - {summary["high"]} HIGH, {summary["medium"]} MEDIUM, {summary["info"]} INFO. '
             f'{summary["internal_users"]} internal users, {summary["admins"]} administrators, {summary["api_keys"]} API keys.', '',
             '| Severity | Check | Subject | Finding | Fix |', '|---|---|---|---|---|']
    for f in findings:
        lines.append('| {severity} | {check} | {subject} | {detail} | {fix} |'.format(**{k: str(v).replace('|', '/') for k, v in f.items()}))
    return '\n'.join(lines) + '\n'


# --------------------------------------------------------------------------- self-test
def selftest():
    now = dt.datetime(2026, 12, 1, 9, 0, 0)
    ago = lambda days: (now - dt.timedelta(days=days)).strftime('%Y-%m-%d %H:%M:%S')
    fwd = lambda days: (now + dt.timedelta(days=days)).strftime('%Y-%m-%d %H:%M:%S')
    G = {'base.group_system': 2, 'account.group_account_manager': 30, 'account.group_account_user': 31, 'account.group_account_invoice': 32}
    users = [
        {'id': 2, 'login': 'admin', 'email': 'admin@example-co.test', 'share': False, 'login_date': ago(1), 'create_date': ago(300), 'all_group_ids': [1, 2, 30], 'totp_enabled': False},
        {'id': 10, 'login': 'maria@example-co.test', 'email': 'maria@example-co.test', 'share': False, 'login_date': ago(2), 'create_date': ago(200), 'all_group_ids': [1, 30], 'totp_enabled': True},
        {'id': 11, 'login': 'gestor@asesoria-ejemplo.test', 'email': 'gestor@asesoria-ejemplo.test', 'share': False, 'login_date': ago(3), 'create_date': ago(100), 'all_group_ids': [1, 31], 'totp_enabled': False},
        {'id': 12, 'login': 'agente-ia@example-co.test', 'email': 'agente-ia@example-co.test', 'share': False, 'login_date': False, 'create_date': ago(30), 'all_group_ids': [1, 2, 30], 'totp_enabled': False},
        {'id': 13, 'login': 'antiguo@example-co.test', 'email': 'antiguo@example-co.test', 'share': False, 'login_date': ago(200), 'create_date': ago(400), 'all_group_ids': [1, 32], 'totp_enabled': False},
        {'id': 14, 'login': 'cliente@cliente-ejemplo.test', 'email': 'cliente@cliente-ejemplo.test', 'share': True, 'login_date': False, 'create_date': ago(50), 'all_group_ids': [9], 'totp_enabled': False},
    ]
    keys = [{'name': 'MCP server', 'user_id': [12, 'Agent'], 'scope': None, 'create_date': ago(400), 'expiration_date': False},
            {'name': 'Excel add-in', 'user_id': [11, 'Gestor'], 'scope': None, 'create_date': ago(5), 'expiration_date': fwd(85)}]
    bad = Fake({'fields': ['all_group_ids', 'totp_enabled'], 'xmlids': G, 'users': users, 'keys': keys,
                'params': {'base.login_cooldown_after': '0'}})
    s1, f1 = audit(bad, ['example-co.test'], 'agente-ia@example-co.test', now=now)
    assert s1['verdict'] == 'NO-GO', s1
    checks = {f['check'] for f in f1}
    for c in ('C01 2FA policy', 'C02 Login cooldown', 'C03 No 2FA', 'C04 External collaborator', 'C05 Stale account',
              'C06 Default login', 'C08 API key never expires', 'C08 Old API key',
              'C09 Agent is administrator', 'C09 Agent is accounting administrator'):
        assert c in checks, c
    # fixed database
    users[0]['login'] = 'it-admin@example-co.test'
    users[3]['all_group_ids'] = [1, 32]
    users[2]['totp_enabled'] = True
    del users[4]
    good = Fake({'fields': ['all_group_ids', 'totp_enabled'], 'xmlids': G, 'users': users,
                 'keys': [{'name': 'MCP server', 'user_id': [12, 'Agent'], 'scope': None, 'create_date': ago(0), 'expiration_date': fwd(30)}],
                 'params': {'auth_totp.policy': 'all_required'}})
    s2, f2 = audit(good, ['example-co.test'], 'agente-ia@example-co.test', now=now)
    assert s2['verdict'] == 'GO with review', (s2, [f for f in f2 if f['severity'] == 'HIGH'])
    print(f'selftest OK: bad database -> {s1["verdict"]} ({s1["high"]} HIGH, {s1["medium"]} MEDIUM); '
          f'fixed database -> {s2["verdict"]} ({s2["high"]} HIGH, {s2["medium"]} MEDIUM)')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--url'); ap.add_argument('--db')
    ap.add_argument('--api', choices=['json2', 'xmlrpc'], default='json2', help='json2 for Odoo 19+, xmlrpc for 17/18')
    ap.add_argument('--login', help='login of the auditing administrator (xmlrpc only)')
    ap.add_argument('--company-domain', action='append', default=[], help='your e-mail domain(s); others are flagged as external')
    ap.add_argument('--agent-login', help='login of the user the AI agent / MCP server will use')
    ap.add_argument('--stale-days', type=int, default=90)
    ap.add_argument('--max-key-days', type=int, default=90)
    ap.add_argument('--out', default='odoo_access_audit.md'); ap.add_argument('--csv', default='odoo_access_audit.csv')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    key = os.environ.get('ODOO_API_KEY')
    if not (a.url and a.db and key):
        ap.error('--url, --db and the ODOO_API_KEY environment variable are required')
    api = Json2(a.url, a.db, key) if a.api == 'json2' else XmlRpc(a.url, a.db, a.login, key)
    summary, findings = audit(api, a.company_domain, a.agent_login, a.stale_days, a.max_key_days)
    with open(a.out, 'w', encoding='utf-8') as fh:
        fh.write(report_md(summary, findings, f'Odoo access audit - {a.db} - {dt.date.today().isoformat()}'))
    with open(a.csv, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['severity', 'check', 'subject', 'detail', 'fix']); w.writeheader(); w.writerows(findings)
    print(f'{summary["verdict"]}: {summary["high"]} HIGH, {summary["medium"]} MEDIUM, {summary["info"]} INFO -> {a.out}, {a.csv}')
    return 1 if summary['verdict'] == 'NO-GO' else 0


if __name__ == '__main__':
    sys.exit(main() or 0)
