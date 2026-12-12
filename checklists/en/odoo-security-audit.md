# Odoo access checklist before an AI agent or MCP server connects

Agents Finance template (MIT-0), based on Odoo's documentation (2FA, external API, deployment security)
and on the Odoo 19 and 20 source code we tested on 1 December 2026. Tick every line on a copy of your
database first, then in production.

## A. Logins (the Buda lesson: one guessed password was enough)
- [ ] Settings > Permissions > **Enforce two-factor authentication** is on. "All users" if portal users see invoices or personal data.
- [ ] Every user with accounting rights (Invoicing, Full accounting, Accounting administrator) uses an **authenticator app**, not only the e-mail code.
- [ ] External collaborators (outside accountant, consultant, implementation partner) have their own named user, the **minimum rights**, an authenticator app and an **end date** in your access log.
- [ ] Users who left or have not logged in for 90 days are **archived**.
- [ ] No administrator uses the login `admin`; there are two named administrators at most and nobody works day to day with them.
- [ ] System parameter `base.login_cooldown_after` is not 0 (default 5 failures, `base.login_cooldown_duration` 60 s).
- [ ] On self-hosted Odoo: the cooldown counts per IP and per server process, so add **fail2ban or proxy rate limiting** on "Login failed" log lines, `list_db = False`, a strong master password and `proxy_mode` behind HTTPS.

## B. The agent's own user
- [ ] A **dedicated internal user** for the agent (e.g. `ai-agent@yourcompany`), never a person's account and never an administrator.
- [ ] Rights for phase 1: **Invoicing or read-only accounting**. No Accounting administrator (it can change accounts, taxes, journals and lock dates) and no Settings rights.
- [ ] With 2FA enforced, Odoo accepts only **API keys** (not the password) for that user's external API calls: check it.
- [ ] On Odoo 20 built-in MCP: OAuth for internal users, or an API key with the **MCP scope**; read-only tools until reads have proved useful.

## C. API keys
- [ ] Every key has a **description** that says who uses it and for what, and an **expiry date**. No persistent keys (administrators can still create them).
- [ ] Agent keys expire in **30 days or less**; renewal is a calendar task with an owner.
- [ ] Keys are stored in a secrets manager or environment variable, never in a prompt, a chat, a spreadsheet or a Git repository.
- [ ] Administrator keys are used only for admin scripts like the audit, with a **1-day** expiry, and deleted afterwards.

## D. Before go-live and every month
- [ ] Run `odoo_agent_access_audit.py` with a 1-day admin key. Go-live only with **0 HIGH**.
- [ ] Keep the report (Markdown and CSV) as evidence of the monthly access review.
- [ ] Re-run after any change of rights, new external collaborator or new integration.
- [ ] If a key or password may have leaked: delete the key, reset the password, review your server logs and the records changed by that user.
