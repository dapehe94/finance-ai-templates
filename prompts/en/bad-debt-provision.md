# Bad debt provision matrix: four prompts for ChatGPT, Claude or Copilot

Agents Finance template, free to use and adapt. Replace every {{VARIABLE}}. Review every answer before you use it, and do not paste personal data you are not allowed to share.

Guide: https://agentsfinance.io/entries/tutorial-bad-debt-provision-matrix-excel-chatgpt-claude-copilot/

## Prompt 1 — Turn the aged receivables report into template rows and tie it out

```text
I attach our open receivables report at {{CUT_OFF_DATE}}, exported from our accounting system. The receivables balance in our trial balance is {{TB_BALANCE}}.
1. Return a table with exactly these columns, one row per open invoice or credit note: Customer | Document | Invoice date | Due date | Outstanding. Dates as YYYY-MM-DD, amounts with two decimals, credit notes as negative amounts.
2. Do not merge, round or drop any line. If a line has no due date, write MISSING instead of guessing one.
3. Show the sum of Outstanding and the difference against {{TB_BALANCE}}. If the difference is not 0.00, list the lines that could explain it (unapplied cash, credit notes, balances in other accounts). Do not adjust anything.
4. List separately: lines with no due date, negative balances and customers with balances in more than one currency.
```

## Prompt 2 — Loss rates from your own history

```text
Below is our history for the last {{YEARS}} year-ends: for each ageing band, the balance at year-end and how much of that balance was later written off as uncollectable.
{{HISTORY_TABLE}}
1. For each band and year, calculate the observed loss rate = written off / balance at year-end. Show each division.
2. Calculate the average rate per band across the years, showing the sum and the division.
3. Point out any band where the rate does not rise with age, or where one year is very different from the others, and tell me what question I should ask about it. Do not smooth or change any figure.
4. Ask me whether anything known today (a customer group in trouble, new payment terms, the outlook for our sector) should move a rate up or down. Do not propose final rates: I decide them.
```

## Prompt 3 — Who needs an individual assessment

```text
I attach the Receivables sheet of our provision template at {{CUT_OFF_DATE}} and these notes from our credit controller: {{CREDIT_NOTES}}.
Using only the sheet and the notes:
1. List the customers that may need an individual assessment instead of the matrix: insolvency proceedings, legal claims or disputes, balances more than {{DAYS}} days past due, broken payment plans, or several invoices overdue at once.
2. For each one give: customer, documents, amount, days past due, the fact in the data or the notes that triggered it, and the evidence I should look for before deciding (court notice, correspondence, payments received after the cut-off).
3. Do not propose percentages. Mark anything you inferred rather than read as INFERRED.
```

## Prompt 4 — The note for the year-end file and the auditor

```text
Here are the Summary and Matrix sheets of our bad debt provision at {{CUT_OFF_DATE}}. Last year's allowance was {{OPENING_ALLOWANCE}}. Our loss rates come from {{RATE_SOURCE}}.
Write a note of no more than 250 words for the year-end file and the auditor:
1. Method: a provision matrix by ageing band for the portfolio, and an individual assessment for named customers; where the rates come from.
2. A table: opening allowance, matrix provision, individual provisions, required allowance, movement booked. Recalculate every total and tell me if anything does not add up.
3. The customers assessed individually, with the reason in one line each.
4. The judgements a reviewer should challenge (rates, adjustment for current conditions, individual percentages).
Do not add facts that are not in the data; write [TO CONFIRM] where something is missing.
```
