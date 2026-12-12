# Odoo access audit - af_audit20 - 2026-12-01

**Verdict: NO-GO** - 11 HIGH, 4 MEDIUM, 2 INFO. 5 internal users, 2 administrators, 3 API keys.

| Severity | Check | Subject | Finding | Fix |
|---|---|---|---|---|
| HIGH | C01 2FA policy | database | Two-factor authentication is not enforced; a guessed password is enough to log in. | Settings > Permissions > Enforce two-factor authentication (Employees only, or All users). |
| HIGH | C02 Login cooldown | database | base.login_cooldown_after = 0: login rate limiting is switched off. | Set it back to 5 (the default) in Settings > Technical > System Parameters. |
| HIGH | C03 No 2FA | admin | Internal user without 2FA. Rights: Settings administrator, Accounting administrator, Invoicing. | Enable 2FA for this user or enforce it database-wide (C01). |
| HIGH | C03 No 2FA | agente-ia@example-co.test | Internal user without 2FA. Rights: Settings administrator, Accounting administrator, Invoicing. | Enable 2FA for this user or enforce it database-wide (C01). |
| HIGH | C03 No 2FA | antiguo@example-co.test | Internal user without 2FA. Rights: Invoicing. | Enable 2FA for this user or enforce it database-wide (C01). |
| HIGH | C03 No 2FA | gestor@asesoria-ejemplo.test | Internal user without 2FA. Rights: Full accounting (can post entries), Invoicing. | Enable 2FA for this user or enforce it database-wide (C01). |
| HIGH | C03 No 2FA | maria@example-co.test | Internal user without 2FA. Rights: Accounting administrator, Invoicing. | Enable 2FA for this user or enforce it database-wide (C01). |
| HIGH | C04 External collaborator | gestor@asesoria-ejemplo.test | Internal account from another domain (asesoria-ejemplo.test). Rights: Full accounting (can post entries), Invoicing. | Confirm it is still needed, require an authenticator app, set an end date and review rights to the minimum. |
| HIGH | C08 API key never expires | key "MCP server Claude" (scope: rpc) of agente-ia@example-co.test | Persistent key: if it leaks it works until someone deletes it. | Delete it and create a new key with an expiry date (rotate every 90 days or less). |
| HIGH | C09 Agent is accounting administrator | agente-ia@example-co.test | The agent can change the chart of accounts, journals, taxes and lock dates. | Give it Invoicing (or read-only accounting) for the first phase. |
| HIGH | C09 Agent is administrator | agente-ia@example-co.test | The agent user has Settings administrator rights. | Remove them. An agent never needs to manage users, keys or modules. |
| MEDIUM | C05 Stale account | antiguo@example-co.test | Last login 200 days ago. Rights: Invoicing. | Archive the user or remove its rights. |
| MEDIUM | C06 Default login | admin | An administrator still uses the login "admin", the first one an attacker tries. | Rename the login (Odoo deployment docs: do not use "admin"). |
| MEDIUM | C08 Old API key | key "MCP server Claude" (scope: rpc) of agente-ia@example-co.test | Created 400 days ago. | Check it is still used; rotate or delete it. |
| MEDIUM | C09 Agent password works over RPC | agente-ia@example-co.test | Without 2FA, the external API also accepts this user's password, not only API keys. | Enforce 2FA (C01): Odoo then only accepts API keys for RPC calls. |
| INFO | C08 Administrator key | key "audit script (admin)" (scope: rpc) of admin | Key of a Settings administrator: whoever holds it has full rights. | Use it only for admin scripts with a 1-day expiry; never give it to an agent. |
| INFO | C10 Portal users | database | 1 active portal users. | Choose "All users" if portal accounts can see invoices or personal data. |
