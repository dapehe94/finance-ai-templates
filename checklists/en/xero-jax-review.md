# Xero JAX auto-reconcile: checklist (Agents Finance template, MIT-0)

## Before you switch it on (once)
- [ ] Check your plan includes auto bank reconciliation (Standard plans and above; Lite/Starter need the AI Automate add-on; plan names differ by country).
- [ ] Try it in the Xero demo company first.
- [ ] Tidy contacts and the chart of accounts; review bank rules (JAX applies them).
- [ ] Agree the start date with your accountant or bookkeeper and write it down (JAX only reviews lines imported after that date).
- [ ] Pick ONE bank account to start: the cleanest, most repetitive one. Do not use "Save for all accounts" yet.
- [ ] Decide who reviews and how often; copy policy.example.json and set your thresholds and sensitive accounts.
- [ ] Turn it on (subscriber or administrator): Accounting > Bank accounts > account > Reconcile > Auto-reconcile > Turn on Auto Bank Reconciliation > Save.

## Every week (15-30 minutes)
- [ ] Review reconciled > Filter: last 7 days, method = Prediction. Check every line (hover the label for JAX's reasoning).
- [ ] Filter method = Match: confirm each payment JAX applied to an invoice or bill went to the right document.
- [ ] Filter by amount range: everything above your high-value threshold.
- [ ] Check account code AND tax rate on Memory/Prediction lines; changing the account resets the tax rate to that account's default.
- [ ] Attach missing receipts from the files column.
- [ ] Fix mistakes the documented way: edit code/tax inline, Remove & Redo for wrong transactions or wrong invoice/bill, Unreconcile when the payment is right but the statement line is wrong.
- [ ] Log what you checked (review-log.csv) and run jax_review_sample.py.

## Month end
- [ ] Run the script with planned_lock_date = month end; it must say "OK to set the lock date".
- [ ] Compare aged receivables and payables with last month: unexpected "paid" invoices or bills?
- [ ] VAT/GST: check the tax rates on JAX-created transactions before filing.
- [ ] Only then set the lock date (after it, Remove & Redo needs the lock removed).
- [ ] Sign off: who reviewed, period, number of lines checked, corrections made.

## Turn it off for an account if
- [ ] Prediction or Memory errors repeat after corrections, or the account carries owner, loan or intercompany movements you cannot sample safely.
