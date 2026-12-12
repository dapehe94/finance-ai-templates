# Claude Code and finance credentials: clean-up and prevention checklist

Agents Finance template based on Claude Code's documentation (settings files, permissions,
changelog 2.1.323) and on the research by Apiiro, GitGuardian and Sysdig (November 2026).
Licence MIT-0. Tick each line; keep the completed list with your month-end evidence.

## A. Find out (15 minutes per laptop)
- [ ] Update Claude Code (`claude update`) and note the version: 2.1.323 or later keeps approvals that look like secrets for the session only.
- [ ] Run `python3 claude_settings_secret_audit.py ~/code` (or the folder with your finance scripts) and save the .md report.
- [ ] Open `/permissions` in every project with findings and read each allow rule: any token, password, API key, `VAR=value` or `user:pass@` in it?
- [ ] List which systems the values belong to: ERP (Xero, QuickBooks, NetSuite, Odoo, Holded, Sage), bank or payment (Stripe, bank API), database, n8n/Make, AI API.

## B. Contain (same day)
- [ ] Rotate every credential found, at the provider, before you delete anything. Deleting the file or rewriting git history does not reach forks, other clones or images already pushed.
- [ ] For each rotated credential, check the provider's activity log back to the first commit date (failed logins, new apps, exports, payments).
- [ ] Delete the rules that held secrets (`/permissions` or edit the file).
- [ ] `git rm --cached .claude/settings.local.json` if it is tracked, and commit.
- [ ] If a Docker image was built from the folder, rebuild it with the new `.dockerignore` and delete the old tags from the registry.

## C. Prevent (once per repository)
- [ ] Add `**/.claude/settings.local.json` to the repository's own `.gitignore` (not only the global one on your laptop).
- [ ] Add `.claude/`, `CLAUDE.md`, `.mcp.json` and `.env*` to `.dockerignore`.
- [ ] Commit a shared `.claude/settings.json` with deny rules for `.env`, `secrets/` and bank exports, and `ask` for `curl`, `psql` and `WebFetch` (see settings.shared.example.json). Remember: deny, then ask, then allow; an `ask` rule wins over a narrower `allow`.
- [ ] Keep ERP and bank tokens in environment variables or a secrets manager and write `$XERO_ACCESS_TOKEN`, never the value, so an approved rule stores the name.
- [ ] Never paste connection strings or API keys into CLAUDE.md.
- [ ] Turn on secret scanning / push protection in your git host.
- [ ] Re-run the audit before every push of a finance repository and before every image build.

## D. Go / no-go
- [ ] Audit shows 0 HIGH (use `--history-rotated` only after section B is done).
- [ ] Owner of each ERP or bank integration has confirmed the rotation in writing.
