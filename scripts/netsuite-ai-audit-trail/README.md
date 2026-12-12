# NetSuite AI Connector audit kit (Agents Finance)

Agents Finance template based on Oracle NetSuite documentation read on 3 December 2026:
the November monthly release for NetSuite 2026.2 ("AI Client Identification in System Notes"),
"Viewing System Notes for Changes Made by AI Features" and "Connect to the NetSuite AI Connector Service"
(Execution Log: 21 days of data in production, 7 in sandbox).

Guide: https://agentsfinance.io/entries/guide-netsuite-ai-connector-audit-trail-system-notes-ai-used-2026/
Guía en español: https://agentsfinance.io/es/entradas/guia-netsuite-ai-connector-auditoria-system-notes-registro-2026/

## Files

| File | What it is |
|---|---|
| `netsuite_ai_audit.py` | Read-only review script (Python 3.9+, standard library, no network). Never connects to NetSuite. |
| `policy.example.json` | Allowed AI clients, AI-enabled users, sensitive record types and fields, approvals. |
| `system-notes.sample.csv` | 10 invented System Notes rows with the AI Used column. |
| `exec-log-2026-11-05.csv`, `exec-log-2026-11-30.csv` | Two invented captures of Execution Log > AI Connector Service (MCP). |
| `sample-report.md`, `sample-report.csv` | Report produced from the sample files (7 HIGH, 8 MEDIUM). |
| `checklist.en.md`, `checklist.es.md` | Set-up and weekly review checklist. |

All names, e-mails, record IDs, amounts and client strings are invented, except `openai-mcp/1.0.0`,
which is the example Oracle gives in its release note. `example-claude/1.0` is a placeholder: copy the
exact string your own client leaves in System Notes.

## Run

```bash
python3 netsuite_ai_audit.py --self-test
python3 netsuite_ai_audit.py --policy policy.json --system-notes notes.csv \
  --exec-log exec-log-2026-11-23.csv exec-log-2026-11-30.csv --out review-2026-11
```

Exit code 1 means at least one HIGH finding: do not sign off the period until each one is explained.

## Input columns

System Notes CSV: `Date, Record Type, Record ID, User, Role, Context, AI Used, Action, Field, Old Value, New Value`
(rename your export's headers to these). Execution Log capture: `Date, Duration, Status, User, HTTP Status, Method, URL Path`,
one file per capture with the capture date in the file name (`exec-log-YYYY-MM-DD.csv`) or a `captured_on` column.
Dates as `YYYY-MM-DD HH:MM`, all in the same time zone.

## Checks

- A1 AI change to a sensitive record type or field (HIGH unless listed in `approved_changes`)
- A2 client not in `allowed_client_patterns` (HIGH), value shortened by NetSuite (MEDIUM)
- A3 AI-attributed change by a user who is not AI-enabled (HIGH)
- A4 AI change with no Execution Log call by that user within 10 minutes (MEDIUM)
- A5 AI change to a role or permission (HIGH)
- A6 non-UI change by an AI-enabled user with AI Used empty (MEDIUM)
- L1 Execution Log captures more than 20 days apart in production (6 in sandbox) (HIGH)
- L2 caller not in `ai_enabled_users` (MEDIUM), L3 five or more failed calls by one user (MEDIUM)

## Licence

MIT-0. Provided as is, without warranty. Check every finding in NetSuite itself before acting on it.
