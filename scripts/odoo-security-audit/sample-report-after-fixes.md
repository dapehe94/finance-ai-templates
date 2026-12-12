# Odoo access audit - af_audit20 - 2026-12-01

**Verdict: NO-GO** - 1 HIGH, 0 MEDIUM, 5 INFO. 4 internal users, 1 administrators, 3 API keys.

| Severity | Check | Subject | Finding | Fix |
|---|---|---|---|---|
| HIGH | C04 External collaborator | gestor@asesoria-ejemplo.test | Internal account from another domain (asesoria-ejemplo.test). Rights: Full accounting (can post entries), Invoicing. | Confirm it is still needed, require an authenticator app, set an end date and review rights to the minimum. |
| INFO | C01 2FA policy | database | 2FA enforced: all_required. Users without an authenticator app get an e-mail code. | Ask users with accounting rights to enable an authenticator app (stronger than the e-mail code). |
| INFO | C02 Login cooldown | database | Cooldown after 5 failures for 60s, counted per source IP and per server process. | Add fail2ban or proxy rate limiting on "Login failed" log lines (Odoo deployment docs). |
| INFO | C08 Administrator key | key "audit script (admin)" (scope: rpc) of it-admin@example-co.test | Key of a Settings administrator: whoever holds it has full rights. | Use it only for admin scripts with a 1-day expiry; never give it to an agent. |
| INFO | C09 Agent key is global | key "MCP server Claude (read-only, 30 days)" | This key works for the whole external API (no scope, or the generic "rpc" scope), not only for an MCP server. | On Odoo 20, connect the MCP client with OAuth or a key created with the MCP scope. |
| INFO | C10 Portal users | database | 1 active portal users. | Choose "All users" if portal accounts can see invoices or personal data. |
