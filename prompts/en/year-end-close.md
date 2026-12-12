# Year-end close: six prompts for ChatGPT, Claude or Copilot

Agents Finance template. Free to use and adapt. Replace the text in [BRACKETS]. Use a work or business plan and remove names you do not need.

## 1. Turn the checklist into a dated plan

```text
You are helping me plan the year-end close for the financial year ending 31/12/2026.
Below are our checklist and our key dates: [KEY DATES, e.g. last payroll 23/12, adviser deadline 31/01/2027].
Turn them into a plan from today to [CLOSE DEADLINE] as a table: task, owner, due date, evidence that proves it is done, depends on.
Put the tasks that must happen on or before 31/12 first.
Do not invent owners: write OWNER? where I have not given one.
At the end, ask me up to five questions about anything you had to assume.

[PASTE THE CHECKLIST]
```

## 2. Tie every balance to its support

```text
Attached is an extract of our balance sheet at 31/12/2026. For each account it has the ledger balance, the balance in the supporting document (bank statement, aged list, count, register) and a description of that document. Credit balances are negative.
For each account write: ledger balance, support balance, difference = ledger - support, with the subtraction shown.
Mark any difference above [TOLERANCE, e.g. 1.00] as DOES NOT TIE.
Then, using only the support description, say in one sentence what could explain it. If the description does not explain it, write UNEXPLAINED: ASK.
Do not propose entries yet. End with the number of accounts that tie and that do not tie.
```

## 3. Ask the year-on-year questions

```text
Using the same file, compare each balance at 31/12/2026 with 31/12/2025 and show the change in amount and in %, with the calculation.
Flag every account where the change is more than [20]% AND more than [5,000].
For each flagged account, write the two or three questions a reviewer would ask the person who prepared it.
Do not answer the questions and do not guess the reasons.
```

## 4. Draft the adjusting entries, and nothing else

```text
For every account marked DOES NOT TIE that the support description explains, draft a proposed adjusting entry dated 31/12/2026: accounts, debit, credit and the calculation behind the amount (for example, months of prepaid cover).
Check that debits equal credits in each entry and say so.
Do not draft an entry for anything unexplained, anything that needs judgement (doubtful debts, provisions, write-downs) or anything with a missing figure. List those under DECISIONS FOR A PERSON, with the information needed to decide.
Label everything PROPOSAL - NOT POSTED.
```

## 5. Recheck after the entries

```text
Apply only the proposed entries above to the ledger balances and show a new table: ledger before, entry, ledger after, support, new difference.
Tell me which accounts still do not tie and why, and the total effect of the entries on profit, with the sum shown.
```

## 6. Write the close status note

```text
Write a close status note for [the CFO / the business owner] in plain language, maximum 250 words: what is reconciled, the proposed entries and their total effect on profit, the open decisions with amounts, and what is still missing, with owners and dates from the plan.
No adjectives and no reassurance: if something is open, say it is open.
```

