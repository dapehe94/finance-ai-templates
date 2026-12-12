# Xero JAX auto-reconcile: weekly review kit

Agents Finance template (MIT-0), not published or endorsed by Xero. Explained in:
- EN: https://agentsfinance.io/entries/guide-xero-jax-auto-reconcile-review-routine-2026/
- ES: https://agentsfinance.io/es/entradas/guia-xero-jax-conciliacion-automatica-revision-semanal-2026/

## Files

| File | What it is |
| --- | --- |
| `jax_review_sample.py` | Picks which auto-reconciled lines a person must check (all Prediction lines, Match lines that applied a payment to an invoice or bill above a threshold, high amounts, Memory/Prediction on sensitive accounts, tax rates not allowed for an account, missing contact or receipt) plus a reproducible random sample of the rest. Tells you whether it is safe to set the lock date. Python 3.9+, standard library only. |
| `policy.example.json` | Thresholds, sensitive account codes, allowed tax rates per account, planned lock date and column mapping. The account codes and UK VAT rate names are examples: use your own chart of accounts. |
| `review-log.example.csv` | Fictitious review log with 22 bank lines (no real data). |
| `review-sample.example.csv`, `check.example.txt` | Output of the script on the example (tested 28 November 2026). |
| `checklist.en.md`, `checklist.es.md` | Switch-on checklist and weekly / month-end review routine. |
| `prompts.en.md`, `prompts.es.md` | Questions to try in JAX and a prompt to draft the review note from the script output. |

## Run it

```
python3 jax_review_sample.py review-log.example.csv --policy policy.example.json --out review-sample.csv
```

Exit code 0 = nothing blocks the lock date; 1 = must-check lines dated on or before `planned_lock_date` are still unchecked; 2 = input error.

## Where the review log comes from

Xero shows the method (Rule, Match, Memory, Prediction, Manual) on the Review reconciled screen
(Accounting > Bank accounts > Reconcile > Review reconciled). On 28 November 2026 we found no Xero documentation
of an export of that screen with the method column, so either type the lines into the log as you review
(filter by method and period) or map the columns of an export you already have in `policy.json -> columns`.
Required columns: date (YYYY-MM-DD), amount (negative = money out), method.

## Limits

The script only checks the rules you define on the log you give it. It does not connect to Xero, does not read
JAX's reasoning and does not replace your accountant's review.
