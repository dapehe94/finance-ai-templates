# Oracle Fusion finance agents: outcome prompts and SOP template

Agents Finance template (MIT-0), based on Oracle's 26D documentation for the Ledger Agentic Application,
Payables Period Close Workspace and Cash Processing Agent. Not Oracle's text. Replace every {{VARIABLE}}.
Never paste personal data or credentials into a prompt. Review every result before acting on it.

## 1. Ledger Agentic Application: period flux outcome (research, no corrections)

```text
Outcome: explain the material movements in {{LEDGER}} between {{PRIOR_PERIOD}} and {{CURRENT_PERIOD}}.
Scope: balance sheet and P&L accounts in {{ACCOUNT_RANGE}}, legal entities {{ENTITIES}}.
Materiality: explain every account whose movement exceeds {{AMOUNT_THRESHOLD}} {{CURRENCY}} or {{PCT_THRESHOLD}}% of the prior balance, whichever is lower.
For each account:
1. Give the movement, the top journals that drive it (journal name, source, category, preparer, approver) and the share of the movement they explain.
2. Separate subledger-sourced journals from manual journals. Flag manual journals posted in the last {{DAYS}} days of the period.
3. State the root cause in one sentence, using only posted journals and subledger evidence.
4. Mark "unexplained" if less than {{COVERAGE}}% of the movement is supported by evidence. Do not guess.
Do not create, change or reverse any journal. Produce an evidence pack ordered by absolute movement.
Follow the attached SOP for the format.
```

## 2. Ledger Agentic Application: accounting exceptions (retain for review)

```text
Outcome: list every accounting exception blocking the close of {{LEDGER}} for {{CURRENT_PERIOD}}.
Group them by type (missing currency rate, inactive segment value, other).
For each group give the count, the amount affected, the oldest item and the journal sources involved.
For missing currency rates, show the rate you would apply and its source, but do not apply it.
For inactive segment values, show the active value the policy maps to, but do not apply it.
Classify each group as "eligible for automatic correction under the uploaded policy" or "needs accountant review", and say which policy rule you used.
Make no corrections in this run.
```

## 3. Payables Period Close Workspace: close posture (Ask Oracle)

```text
For ledger {{LEDGER}} and period {{CURRENT_PERIOD}}: what is preventing the Payables close?
List the exception groups by their effect on close readiness, with counts and amounts:
unaccounted invoices, invoices on hold by hold reason, unvalidated invoices, payments not accounted, and anything else in scope.
For the top {{N}} groups, give the next action, who owns it under our SOP, and the evidence.
```

## 4. Cash Processing Agent: bank statement reconciliation review

```text
Show unreconciled statement lines older than {{DAYS}} days for bank account {{BANK_ACCOUNT}}.
For each suggested matching rule, list the statement lines and transactions it would match, the reference fields used and the tolerance.
Do not approve automatic reconciliation. I will approve rules one by one after review.
```

## 5. SOP template to attach to Ledger outcomes

```markdown
# SOP: {{PROCESS}} for {{LEDGER}}

Owner: {{ROLE}} | Approver: {{ROLE}} | Version: {{VERSION}} | Effective: {{DATE}}

## Objective
What the outcome must produce and for whom (e.g. flux commentary for the controller's close review).

## Scope
Ledgers, legal entities, account ranges, periods. Out of scope: {{EXCLUSIONS}}.

## Materiality and thresholds
- Explain movements above {{AMOUNT_THRESHOLD}} or {{PCT_THRESHOLD}}%.
- Evidence coverage required: {{COVERAGE}}% of each movement.

## Evidence rules
- Use posted journals and subledger transactions only. Cite journal and batch names.
- Never infer a cause without a transaction that supports it. Write "unexplained" instead.

## Decision rights
- The agent may: read, analyse, draft explanations, propose corrections.
- The agent may not: post, reverse or change journals unless the accounting exceptions policy
  marks the exception as eligible AND {{ROLE}} has switched automatic correction on in writing.
- Escalate to {{ROLE}} when: {{ESCALATION_RULES}}.

## Output format
Table: account | movement | drivers | root cause | coverage % | status. Then the evidence pack.

## Review
{{ROLE}} reviews every outcome before it is used in the close. Record the review in the monthly review sheet.
```
