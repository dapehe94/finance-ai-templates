# Claude Code settings secret audit / Auditoría de secretos en la configuración de Claude Code

Agents Finance template, licence MIT-0 (use, copy and adapt freely, no attribution required).
Based on Claude Code's documentation (settings files, permissions), its changelog (2.1.323) and the
November 2026 research by Apiiro, GitGuardian and Sysdig. Not published by Anthropic or by those firms.
Guide: https://agentsfinance.io/entries/guide-claude-code-settings-local-json-secrets-erp-keys-2026/
Guía: https://agentsfinance.io/es/entradas/guia-claude-code-settings-local-json-secretos-claves-erp-2026/

## Files / Ficheros
| File | What it is |
|---|---|
| `claude_settings_secret_audit.py` | Read-only audit (Python 3.9+, git, standard library only) of every git repo under a folder: agent files present, tracked by git, `settings.local.json` in history, repo-level `.gitignore`, `.dockerignore` vs Dockerfile, literal secrets in rules, env and MCP blocks (Stripe, Xero, QuickBooks/Intuit, Holded, Odoo, NetSuite, OAuth client secrets, database URIs, generic tokens), broad allow rules. Values are masked. Exit code 1 if any HIGH. |
| `sample-report-before-fixes.md/.csv` | Self-test output on a fictitious repo before the fixes (8 HIGH, 2 MEDIUM). |
| `sample-report-after-fixes.md/.csv` | Same repo after removing values, untracking the file and adding ignore files (1 HIGH: secrets in git history). |
| `sample-report-after-rotation.md/.csv` | Same repo with `--history-rotated` (0 HIGH, 1 MEDIUM reminder). |
| `settings.shared.example.json` | Shared `.claude/settings.json` with deny rules for `.env`, secrets and bank exports and ask rules for curl, psql and WebFetch. |
| `gitignore-dockerignore-snippets.txt` | Lines for the repository's own `.gitignore` and `.dockerignore`. |
| `checklist.en.md`, `checklist.es.md` | Find, contain, prevent and go/no-go checklist. |
| `prompts.en.md`, `prompts.es.md` | Prompts to inventory and rewrite saved approvals without printing secrets, and a rotation memo. |

## Run / Ejecutar
```bash
python3 claude_settings_secret_audit.py --selftest          # fictitious repo, no real data
python3 claude_settings_secret_audit.py ~/finance-scripts   # every git repo below the folder
python3 claude_settings_secret_audit.py . --no-history      # skip git history
python3 claude_settings_secret_audit.py . --history-rotated # only after every credential was rotated
```
Writes `claude_settings_audit.md` and `claude_settings_audit.csv` (or `--out DIR`).

Tested on 2 December 2026 with Python 3.13 and git 2.47 (self-test, plus a run over 111 local repositories:
no literal secret flagged). The patterns catch common formats, not every password: a clean report is not
proof. All credentials in the self-test are invented. Rotate first, then clean up.
