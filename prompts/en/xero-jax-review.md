# Prompts (Agents Finance template, MIT-0)

## Questions to try in JAX during the weekly review
Xero says JAX can answer questions about outstanding invoices, overdue customers and payments due in a period.
These questions are our suggestion; check every answer against the Reconciled screen or a standard report.

1. Which customer invoices changed to paid between {{START_DATE}} and {{END_DATE}}?
2. Which supplier bills changed to paid between {{START_DATE}} and {{END_DATE}}?
3. Which customers are overdue today, and by how much?
4. What payments are due in the next 14 days?

## Draft the review note from the script output (Claude, ChatGPT or similar)
Remove names, bank details and anything personal from the CSV before you paste it.

```
You are helping a bookkeeper document a weekly review of Xero bank lines reconciled automatically by JAX.
Below is review-sample.csv produced by jax_review_sample.py for {{PERIOD}} on the bank account {{ACCOUNT}}.
1. Group the lines by reason (MUST / CHECK / SAMPLE) and list, for each, what the reviewer has to look at in Xero.
2. Flag any line still marked checked = no that is dated on or before {{LOCK_DATE}}.
3. Draft a short sign-off note: period, lines reviewed, corrections made ({{CORRECTIONS}}), open items.
Do not invent corrections or amounts that are not in the data. If something is unclear, ask.

{{PASTE_CSV}}
```
