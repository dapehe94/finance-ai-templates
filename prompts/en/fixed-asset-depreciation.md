# Fixed asset depreciation schedule: four prompts

Agents Finance template, free to use and adapt. Use them with the workbook depreciation-schedule-template.en.xlsx. Replace everything in [brackets].

## Prompt 1

```text
I am updating our fixed asset register for [YEAR]. Attached are [the purchase invoices / the ledger export of the fixed asset accounts] for this year's additions.
For each item give me one row with exactly these columns: ID (leave blank) | Description | Class | In service | Cost | Residual value | Life (months) | Disposal date | Disposal proceeds | Accum. dep. 31/12/[PREVIOUS YEAR].
Rules:
- Cost = price before recoverable VAT, plus delivery and installation on the same invoice. Show the working for each cost.
- In service = the date the asset started to be used, not the invoice date. If the documents do not show it, write ASK.
- Class and life: use only this policy table: [PASTE YOUR CLASSES AND LIVES IN MONTHS]. If an item fits no class, write ASK.
- Do not decide whether an item is an asset or an expense. If it is below [CAPITALISATION THRESHOLD] or looks like a repair, list it separately under "To decide", with the reason.
- Accum. dep. for this year's additions = 0.
End with the number of rows and the total cost, so I can compare them with the ledger.
```

## Prompt 2

```text
Attached is our fixed asset register and depreciation schedule for [YEAR]. Formulas calculate every figure: do not recalculate or change any number. Review the Register sheet and list, with the row number:
1. Missing or impossible data: blank cost, date or life; residual value above cost; in-service date after 31/12/[YEAR]; disposal date before the in-service date.
2. Lives that do not match this policy: [PASTE POLICY TABLE].
3. Rows where Opening check says CHECK, and the most likely reason (wrong opening balance, wrong date or wrong life).
4. Fully depreciated assets still in use, and disposals with no proceeds.
5. Anything that looks like the same asset twice (same description, cost and date).
Return a table: row, ID, issue, what to check, who should confirm. If a category has nothing, write "none".
```

## Prompt 3

```text
In the Rollforward sheet the tie-out says DIFFERENCE. Cost ties. Accumulated depreciation is [8,965.00] in the ledger and [9,065.00] in the schedule: a difference of [-100.00].
Using only the Schedule [YEAR] sheet, list the asset-and-month combinations whose depreciation adds up exactly to the difference, most recent months first, with the sum written out. For each one, tell me what to look for in the ledger to confirm it: a missing entry, an entry posted twice or an entry posted to the wrong account.
Do not propose a balancing entry until I confirm the cause.
```

## Prompt 4

```text
Cause confirmed: [the December depreciation of A-007 was not posted]. Draft the following, labelled PROPOSAL - NOT POSTED:
1. The missing entry, dated [31/12/YEAR]: accounts, debit, credit and a one-line description.
2. If it is not yet in the ledger, the entry for each disposal in the Register: remove cost and accumulated depreciation, record the proceeds and the gain or loss shown in the Rollforward sheet. Check that debits equal credits and show the sums.
3. A note for the reviewer, maximum 120 words: charge for the year, additions, disposals, net book value at 31/12, the gain or loss on disposal and anything still marked ASK or "To decide".
Use only these account names: [PASTE YOUR FIXED ASSET ACCOUNTS]. If you need an account that is not in the list, write ACCOUNT? instead of inventing one.
```
