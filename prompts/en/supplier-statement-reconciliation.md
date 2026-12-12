# Supplier statement reconciliation in Excel: 4 prompts for ChatGPT, Claude or Copilot

Agents Finance template, free to use and adapt. Replace the text in [BRACKETS]. Use them with the workbook `supplier-statement-reconciliation-template.en.xlsx`. Review every answer before you use it.

## 1. Turn a PDF statement into rows.

```text
Attached is a statement of account from our supplier [SUPPLIER] for [PERIOD], as a PDF.
Turn it into a table with exactly these columns: Date (DD/MM/YYYY) | Document no. | Type | Amount
Sign rule: invoices and other charges positive, credit notes and payments negative (Amount = what the line does to the balance we owe).
Copy every document number exactly as printed, including letters, dashes and leading zeros. Do not merge, sort, round or skip lines. Leave out only page headers, totals and the balance brought forward, and list what you left out.
At the end give me: the number of lines, the sum of the Amount column, and the opening and closing balances printed on the statement. Check that opening + sum = closing. If it does not, say so and do not adjust anything.
```

## 2. Propose a classification for each gap.

```text
Attached is my supplier statement reconciliation workbook for [SUPPLIER], [PERIOD]. On the Statement and Ledger sheets, the Status and Effect columns are formulas that match lines by document number. Work only on the lines whose Effect is not zero.
For each of those lines propose ONE classification and give the reason in one sentence:
- Book it: a genuine document missing from our ledger (an invoice or credit note we have not recorded).
- Fix ours: our ledger is wrong (a different amount from the supplier's document, or the same document entered twice).
- In transit: we recorded it and the supplier has not yet (a payment we sent close to the statement date, goods we returned).
- Query supplier: the supplier's line looks wrong, or it is a charge we have not agreed to.
If you cannot tell from the dates, document numbers, types and amounts in the file, write "I can't tell" and name the document that would settle it. Do not assume a document exists.
Return a table: sheet, row, document no., amount, effect, proposed classification, reason, document to check. Then give the total effect per classification, with the sums written out.
```

## 3. One query email, not five.

```text
Using the lines classified as Query supplier and In transit in the attached workbook, draft ONE email to [SUPPLIER CONTACT] about their statement dated [DATE].
Structure: one line with both balances (theirs and ours) and the difference; a numbered list of the open points, each with document number, date, amount and what we need from them (a copy, a credit note, the basis for a charge); one short line with the date and reference of each payment in transit.
Polite and factual, no blame, maximum 180 words. Write [CHECK] wherever a fact is not in the file. Do not send anything: I will review it and send it myself.
```

## 4. Proposed entries and the payment-approver note.

```text
The workbook now shows the status Agreed.
1. For every line classified Book it or Fix ours, draft a proposed entry for our ledger: date, supplier account, the other account, debit, credit and a one-line description. Where the expense account or the tax split is not in the file, write ACCOUNT FROM [INVOICE] instead of guessing. Label everything PROPOSAL - NOT POSTED.
2. Write a note of at most 120 words for the person who approves payments: both closing balances, the agreed balance, the proposed entries and their total, the payments in transit, and every point still queried with the supplier, with its amount. Say clearly that queried amounts should not be paid until the supplier answers.
```

Guide: https://agentsfinance.io/entries/tutorial-supplier-statement-reconciliation-excel-template-chatgpt-claude-copilot/
