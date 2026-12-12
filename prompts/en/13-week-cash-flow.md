# 13-week cash flow forecast: four prompts

Agents Finance template, free to use and adapt. Replace the [BRACKETS] with your own data. Guide: https://agentsfinance.io/entries/guide-13-week-cash-flow-forecast-template-excel-chatgpt-claude-copilot/

## Prompt 1 · Turn your open invoices into forecast rows

```text
Attached are two exports from our accounting system at [DATE]: the aged receivables (open customer invoices) and the aged payables (open supplier invoices). I am building a 13-week cash flow forecast that starts on [MONDAY].
For each open invoice, give me one row with exactly these columns: Category | Description | Expected date | Amount | Certainty | Source or note.
Rules:
1. Customer invoices: Category "Customer receipts (open invoices)", positive amount. Expected date = due date + the usual delay I give you here: [CUSTOMER: DAYS LATE]. If I gave no delay for a customer, use the due date and write "no history" in the note.
2. Supplier invoices: Category "Suppliers", negative amount, on the date of our next payment run after the due date. Our payment runs are on [DAYS].
3. Certainty: Firm if the date is agreed in writing, Likely otherwise. Never Firm for a disputed invoice; list disputed ones separately.
4. Do not drop, merge or round any invoice. At the end, give the number of rows and the total for each export, with the sum written out, so I can compare them with the reports.
```

## Prompt 2 · Find what is missing

```text
Attached is my 13-week cash flow workbook (Items sheet) and our bank statements for the last three months.
1. List every payment that appears in the bank statements at least twice in those three months (payroll, social security, rent, loans, insurance, subscriptions, card settlements) and tell me whether the Items sheet has it for each month of the forecast. Show the ones missing as a table: description, usual amount, usual day of the month, months missing.
2. Here are our tax payment dates for the period, taken from the official calendar: [PASTE DATES AND TAXES]. Check that each one is in the Items sheet.
3. Point out any item that looks duplicated (same description and amount within 7 days) and any item whose sign does not fit its category.
Do not change the workbook. Propose rows; I will add the ones I agree with.
```

## Prompt 3 · Explain the tight weeks

```text
The Forecast sheet of the attached workbook marks some weeks as TIGHT (below our minimum cash of [AMOUNT]) or NEGATIVE.
For each of those weeks:
1. Name the three largest payments and the receipts it depends on, with their certainty.
2. List the levers I could use, only from what is in the Items sheet: Possible or discretionary payments I could move, customers whose receipt I could chase, the credit facility. For each lever, say how many weeks it moves and which rows I would change.
3. Tell me what happens if [CUSTOMER] pays [4] weeks later than the date in the sheet: which weeks turn TIGHT or NEGATIVE.
Use only the figures in the workbook and write every sum out. Do not recommend which lever to use; I will change the dates in the Items sheet and the formulas will recalculate.
```

## Prompt 4 · Roll the week and write the note

```text
Last week's forecast is in the attached workbook (week 1) and last week's bank movements are in the attached statement.
1. Compare forecast and actual by category for that week. List every difference above [AMOUNT] and the most likely reason: timing (it moved to another week), amount, or not forecast at all.
2. Tell me which Items rows to update or delete and which new rows to add for the new week 13.
3. Write a note for the CFO, maximum 120 words: real closing balance, the lowest week in the new forecast and its balance, weeks below the minimum, the two largest risks, and what we are doing about them. No adjectives and no reassurance. If something is uncertain, say so.
```
