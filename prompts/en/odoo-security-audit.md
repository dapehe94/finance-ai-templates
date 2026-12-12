# Prompts — Odoo access audit (Agents Finance template, MIT-0)

Remove logins and e-mail addresses from the report before you paste it (replace them with USER-1, USER-2…).
Review every answer: the AI does not see your Odoo, only the text you give it.

## 1. From report to action plan
```text
You are the financial controller of {{COMPANY}}, which runs its accounting in Odoo {{VERSION}}.
Below is the output of a read-only access audit (severity, check, subject, finding, fix).
1. Group the findings into: fix today (all HIGH), fix this week (MEDIUM), keep an eye on (INFO).
2. For each line, write the exact action, who should do it (Odoo administrator, finance lead,
   external advisor) and how we will check it is done (what the next audit should show).
3. Say clearly whether we can connect the AI agent "{{AGENT_USER}}" now: only if there are 0 HIGH.
Do not invent Odoo menus or features that are not in the report's "Fix" column.

REPORT:
{{PASTE_REPORT_WITHOUT_LOGINS}}
```

## 2. Access request for the AI agent (to be approved by a person)
```text
Draft a one-page access request for an AI agent that will connect to our Odoo through
{{MCP_OR_API}}. Use these facts only:
- Purpose: {{WHAT_THE_AGENT_WILL_DO}} (e.g. answer questions on overdue receivables)
- Odoo user: a dedicated user, rights: {{RIGHTS}} (e.g. Invoicing, or read-only accounting)
- Key: {{KEY_TYPE}} (e.g. read-only API key on Odoo 20), expiry {{EXPIRY_DAYS}} days, owner {{OWNER}}
- What it must never do: validate entries, register payments, change taxes, accounts or lock dates
- Review: monthly audit report attached, key renewed by {{OWNER}}
End with an approval box: approver name, date, expiry date of the access.
```

## 3. Monthly access review note
```text
Compare these two access audit reports (last month and this month) and write a short
review note for the finance file: what was fixed, what is new, what is still open and
who owns each open item. Keep the severity labels. Report text only; do not guess.

LAST MONTH:
{{REPORT_1}}

THIS MONTH:
{{REPORT_2}}
```
