# Your 2027 budget in Excel with ChatGPT, Claude or Copilot: five prompts

Agents Finance template (https://agentsfinance.io/entries/tutorial-2027-budget-excel-chatgpt-claude-copilot-2026-actuals/). Free to use and adapt.
Use it with the sample file actuals-2026-sample.en.csv (invented data) or with your own January-November actuals.
The assistant drafts; the finance team decides the assumptions and checks every figure.

## Sample assumptions for step 2 (invented)

- Revenue: +6% on each month of 2026, same seasonality.
- Cost of sales: same % of revenue as in 2026.
- Staff: November 2026 payroll +3% from January, plus one new hire from April at 3,200 a month all-in.
- Rent: +2.5% from January (indexation clause in the lease).
- Software and IT: no change.
- Marketing: 1,200 a month, plus the trade fair at 4,500 in October.
- Travel: same as 2026.
- Professional fees and other overheads: +2.5%.

## Prompt 1 · Close 2026 on paper

```text
You are helping me prepare next year's budget. Attached are our monthly actuals for January to November 2026, one row per P&L line, with a notes column.
Do not build the budget yet.

1. Add a December 2026 estimate for every line: the average of September, October and November, leaving out any amount the notes column describes as one-off or annual.
2. Give the full-year 2026 estimate per line (January to November actuals plus the December estimate) and the EBITDA (revenue minus all costs).
3. Give a "normalised 2026" column that removes only the amounts the notes call one-off, and its EBITDA.
4. Show cost of sales as a % of revenue for 2026.
5. Use only the data in the file. If a note is unclear, ask me instead of guessing.

Output: one table (line, December estimate, 2026 estimate, normalised 2026), then a list of every adjustment you made and why.
```

## Prompt 2 · Write the assumptions down

```text
Here are the assumptions we agreed for 2027, in my own words:
{{YOUR_NOTES}}

Turn them into an assumptions table with these columns: line, rule, value, starting month, source (who agreed it).
- Use only what I wrote. Do not add growth rates, inflation or hires I did not mention.
- If a line has no assumption, write "keep 2026 normalised" and list it under "Lines to confirm".
- End with up to five questions about anything that is unclear or contradictory.
```

## Prompt 3 · Build the 2027 budget with formulas

```text
Build the 2027 budget by month (January to December) for every line, using the normalised 2026 figures from step 1 and the assumptions table from step 2.
- Put the assumptions on a sheet called Assumptions and the budget on a sheet called Budget_2027.
- Every budget cell must be a formula that points to the assumptions or to the 2026 figures. No typed numbers in the budget.
- Add an EBITDA row and a full-year total column.
- Add a Checks sheet: the twelve months add up to the total for every line, and EBITDA equals revenue minus costs.
Give me the workbook as a downloadable .xlsx file and list the full-year total per line in the chat.
```

## Prompt 4 · Check the budget

```text
Check the 2027 budget before anyone sees it.
1. For every line, compare 2027 with the 2026 estimate and with normalised 2026, in amount and %.
2. Flag every line that moves more than {{THRESHOLD}}% against normalised 2026 and give the reason from the assumptions table. If you cannot explain a change from the assumptions, say "unexplained".
3. Confirm that all checks on the Checks sheet pass.
4. Name the three assumptions that move EBITDA the most.
Do not change the budget. Just report.
```

## Prompt 5 · One page for management

```text
Write a one-page summary of the 2027 budget for {{AUDIENCE}}.
- Three numbers first: 2027 revenue, 2027 EBITDA and the change against normalised 2026.
- The main assumptions, one line each, exactly as in the assumptions table.
- What happens to EBITDA if revenue grows {{ALTERNATIVE_GROWTH}}% instead of the budgeted rate, all other assumptions unchanged.
- Up to five questions for the department heads, one per line that needs their input.
Plain language, no jargon, under 300 words. Do not round figures more than to the nearest euro and do not add facts that are not in the workbook.
```

Expected results with the sample file: budget-2027-expected.en.csv
