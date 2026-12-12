# Prompts for a SAP Joule treasury pilot

Agents Finance templates (MIT-0). Not SAP documentation: what Joule answers depends on your edition,
release, activated agents and your user's authorisations. Replace the {{VARIABLES}}.

## 1. Morning cash position (in Joule, cash manager)
```text
Show today's cash position for company codes {{COMPANY_CODES}} in {{CURRENCY}}.
For each bank account give the opening balance, expected inflows, expected outflows and projected
closing balance, and the date of the last bank statement. List the accounts below their minimum balance
first. Do not propose transfers for any account whose last statement is older than {{N}} business day(s);
list those accounts separately.
```

## 2. Ask for proposals with explicit limits (in Joule)
```text
Propose bank transfers to bring every account in {{COMPANY_CODES}} back to its minimum balance.
Rules: same currency only, no transfer above {{CURRENCY}} {{CAP}}, never use accounts {{EXCLUDED_ACCOUNTS}},
between company codes only {{FROM}} -> {{TO}}. For each proposal state the source, destination, amount,
value date, the policy rule applied and both accounts' projected closing balance after the transfer.
Do not execute anything.
```

## 3. Challenge a proposal (in Joule, before accepting)
```text
For proposal {{PROPOSAL_ID}}: which expected cash flows did you use for the source account, from which
documents or payment runs, and what happens to its balance if the largest expected inflow arrives one day
late? Is there an alternative source that keeps every account above its minimum?
```

## 4. Daily shadow review (in any approved AI assistant, with an anonymised export)
```text
You are a treasury control reviewer. Attached are today's positions (CSV), the agent's transfer proposals
(CSV) and our policy (JSON). Do not recalculate the closing balances yourself: use the result file from
joule_cash_transfer_check.py. Summarise in a table: proposals BLOCKED and why, proposals that need a second
approver, accounts still below minimum, idle cash above maximum and bank concentration warnings. Then list
three questions the cash manager should ask before releasing any payment. Plain language, no new figures.
```

## 5. Monthly sign-off note (in any approved AI assistant)
```text
From this month's shadow log (CSV) write a one-page note for the treasurer: number of proposals, accepted
unchanged, edited, rejected and blocked, the three most frequent block reasons, any policy rule that caused
repeated edits, AI Units consumed versus the estimate, and a recommendation: keep scope, widen scope or pause.
Quote only the figures in the log.
```
