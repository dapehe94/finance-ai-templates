# Financial statement analysis: six prompts

Agents Finance template, free to use and adapt. Replace the [BRACKETS] with your data. Use them in order, in the same chat, with the balance sheet and income statement attached. Check every figure before you rely on it.

## Prompt 1 · Check the figures before any ratio

```text
Attached are the balance sheet and income statement of [COMPANY] for [YEAR 1] and [YEAR 2], in [CURRENCY AND UNITS]. Before any analysis:
1. Show the figures as you read them, one column per year.
2. Check that total assets equal equity plus liabilities in each year, and that revenue minus every expense line equals the net profit. Write each sum out.
3. List any line I will need for the usual ratios that is missing, and mark it MISSING.
Do not estimate missing figures and do not calculate any ratio yet.
```

## Prompt 2 · See what moved, and what grew faster than sales

```text
Now build two tables from the checked figures:
1. Every line with its change from [YEAR 1] to [YEAR 2], in amount and in %.
2. Every income statement line as a % of revenue, in both years.
Then list, in plain words, the lines that grew faster than revenue and the balance sheet lines that changed by more than [THRESHOLD]%. Use only the figures above.
```

## Prompt 3 · Calculate the ratios with the formula in view

```text
Calculate these ratios for both years, using exactly these definitions:
- Current ratio = current assets / current liabilities
- Quick ratio = (current assets - inventories) / current liabilities
- Working capital = current assets - current liabilities
- Debt to equity = (long-term + short-term bank debt) / equity
- Net debt / EBITDA = (bank debt - cash) / EBITDA, where EBITDA = net profit + income tax + finance costs + depreciation
- Interest cover = (EBITDA - depreciation) / finance costs
- Gross margin %, EBITDA margin % and net margin %, all over revenue
- ROE = net profit / year-end equity; ROA = net profit / total assets
- Customer days = trade receivables / revenue x 365; Inventory days = inventories / cost of sales x 365; Supplier days = trade payables / cost of sales x 365
For each ratio show the formula, the figures you used and the result (2 decimals; days as whole numbers). If an input is MISSING, skip that ratio and say so. Do not compare with industry averages unless I give them to you.
```

## Prompt 4 · Explain the story, keeping facts and guesses apart

```text
Using only the tables and ratios above, explain in at most 8 bullets what happened between [YEAR 1] and [YEAR 2]: profitability, working capital, cash and debt, and how they connect.
Split each bullet into FACT (what the figures show, with the figure) and POSSIBLE REASON (marked HYPOTHESIS). For every hypothesis, say which document or person would confirm it.
Context you may use: [WHAT YOU KNOW ABOUT THE YEAR, OR "none"].
```

## Prompt 5 · Prepare the questions a bank or auditor would ask

```text
Acting as the credit analyst of a bank that lends to [COMPANY], write the 10 questions you would ask after reading these statements and ratios. Order them by importance. For each one: the figure or ratio behind it, and the document that would answer it. Do not answer the questions and do not give a credit opinion.
```

## Prompt 6 · Write the one-page note for management

```text
Write a note for [AUDIENCE] of at most 250 words, labelled DRAFT - FIGURES TO BE CHECKED, with: three headline facts with their figures, the two risks you see, and three actions to consider, each with an owner to be named by me. Use only figures that appear in the tables above; if you need another one, write [FIGURE?] instead of estimating it.
```
