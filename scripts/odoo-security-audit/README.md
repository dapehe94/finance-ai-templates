# Odoo access audit before AI agents / Auditoría de accesos de Odoo antes de los agentes de IA

Agents Finance template, licence MIT-0 (use, copy and adapt freely, no attribution required).
Guide: https://agentsfinance.io/entries/guide-odoo-security-audit-2fa-api-keys-ai-agents-2026/
Guía: https://agentsfinance.io/es/entradas/guia-seguridad-odoo-2fa-claves-api-agentes-ia-2026/

## Files / Ficheros
| File | What it is |
|---|---|
| `odoo_agent_access_audit.py` | Read-only audit (Python 3.9+, standard library only): 2FA policy, login cooldown, users without 2FA, external collaborators, stale accounts, `admin` login, number of administrators, API keys (no expiry, long-lived, old, admin keys) and the AI agent's own user. Verdict NO-GO if any HIGH. |
| `sample-report-before-fixes.md/.csv` | Output on a fictitious Odoo 20 Community test database before the fixes (11 HIGH). |
| `sample-report-after-fixes.md/.csv` | Same database after the fixes (1 HIGH left: the external collaborator without an authenticator app). |
| `checklist.en.md`, `checklist.es.md` | Hardening and go-live checklist. |
| `prompts.en.md`, `prompts.es.md` | Prompts to turn the report into an action plan and a monthly access review. |

## Run / Ejecutar
```bash
export ODOO_API_KEY=...   # admin key, 1-day expiry; Odoo 20: scope RPC
python3 odoo_agent_access_audit.py --url https://erp.example.com --db mydb \
  --company-domain example.com --agent-login ai-agent@example.com
# Odoo 17/18 (XML-RPC):
python3 odoo_agent_access_audit.py --api xmlrpc --login it-admin@example.com --url ... --db ...
# No server needed:
python3 odoo_agent_access_audit.py --selftest
```
Exit code 1 = NO-GO. Writes `odoo_access_audit.md` and `odoo_access_audit.csv`.

Tested on 1 December 2026 against Odoo 19.0 Community (JSON-2 and XML-RPC, same result) and Odoo 20.0
Community (JSON-2), both built from the official GitHub branches, with fictitious users and data.
Not tested on Odoo Online/Odoo.sh or Enterprise. The reports contain logins (e-mail addresses):
treat them as personal data and do not paste them into an AI tool without removing them.
