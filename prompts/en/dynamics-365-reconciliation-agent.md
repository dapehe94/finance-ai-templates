# Reviewer prompts for a reconciliation agent pilot (Agents Finance template, MIT-0)

Use them in the AI assistant your company already approved (Microsoft 365 Copilot, Claude, ChatGPT...).
Paste only the CSV outputs of `recon_shadow_check.py` (no bank details, no personal data).
The assistant writes; a person decides. Nothing here posts to the ERP.

## 1. Weekly exception memo

```text
You are helping a controller review a pilot of a subledger-to-general-ledger reconciliation agent.
Attached: summary.json, flags.csv and shadow-exceptions.csv from recon_shadow_check.py for {{LEGAL_ENTITY}}, week {{WEEK}}.
Rules:
- Use only the numbers in the files. If something is not in the files, write "not in the data".
- Do not propose journal entries. Do not say an exception is resolved unless the log says so.
Write, in this order:
1. Three lines: how many shadow exceptions by type, how many flags by severity, agent agreement rate by issue type.
2. A table of every HIGH flag: voucher, area, amount, what the policy says, who must act.
3. A table of MEDIUM flags grouped by code.
4. Two questions the controller should ask the team this week.
```

## 2. Root-cause pass on repeated exceptions

```text
Here is shadow-exceptions.csv for the last {{N}} weeks for {{LEGAL_ENTITY}}.
Group the exceptions by area, main account and issue type, and list the groups that repeat in more than one week.
For each repeated group, give up to three possible configuration causes to check in Dynamics 365 Finance
(for example: posting profile changed, main account allows manual entry, accounting not yet transferred to the general ledger),
and say which data would confirm or rule out each one. Mark every cause as a hypothesis.
```

## 3. Month-end sign-off note

```text
Using the Monthly sign-off sheet and flags.csv for {{PERIOD}}, draft a sign-off note of at most 150 words for {{REVIEWER_ROLE}}:
open exceptions at close by module, total accepted without change, any HIGH flag still open and who owns it.
End with the line: "Prepared from the pilot log; reviewed and signed by a person."
```
