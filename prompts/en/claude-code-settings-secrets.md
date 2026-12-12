# Prompts: audit and clean Claude Code permissions without exposing the secrets

Agents Finance templates, licence MIT-0. Run them inside Claude Code in the affected project.
They ask the agent to work on rule NAMES and masked values only. Review every change it proposes.

## 1. Inventory of saved approvals (read-only)
```
Read .claude/settings.local.json and .claude/settings.json. Do not print any token, password,
key or connection string: replace every literal secret with [REDACTED-<first 4 chars>].
Make a table with one row per permission rule: file, allow/ask/deny, the rule with secrets
redacted, which system it calls (ERP, bank, payment provider, database, other) and whether it
contains a literal secret (yes/no). Then list the rules broader than one command, such as
Bash(curl *). Do not edit any file.
```

## 2. Rewrite the rules with environment variables
```
For every rule in the inventory that contains a literal secret, propose a replacement that
references an environment variable instead (for example $XERO_ACCESS_TOKEN, $STRIPE_API_KEY,
$HOLDED_API_KEY, $PGPASSWORD) and is limited to the exact endpoint or script. Show the old rule
redacted and the new rule side by side. Do not write the file until I reply "apply".
After I reply "apply", edit .claude/settings.local.json, then show `git status` and
`git check-ignore -v .claude/settings.local.json`.
```

## 3. Rotation memo for the finance owner
```
Using the audit report claude_settings_audit.md (values are already masked), write a short memo
for the controller: which systems are affected, which credential must be rotated at each
provider, which activity log to check and from which date (first commit that touched the file),
and who must confirm. One table, no secrets, no speculation about misuse.
```
