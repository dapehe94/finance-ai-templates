# Bank reconciliation in Excel: 4 prompts for ChatGPT, Claude or Copilot

Agents Finance template, free to use and adapt. Replace the text in [BRACKETS]. Use them with the workbook `bank-reconciliation-template.en.xlsx`.

## 1. Turn messy exports into the template layout (only if you need it).

```text
I am preparing a bank reconciliation for [MONTH YEAR]. Attached are two exports: the bank statement and the movements of the bank account from our accounting system.
Rewrite each one as a table with exactly these columns:
- Bank statement: Date (DD/MM/YYYY) | Description | Amount
- Ledger: Date (DD/MM/YYYY) | Reference | Description | Amount
Use one Amount column with a sign: positive = money in, negative = money out. If the export has separate debit and credit columns, convert them and tell me which column you treated as money out.
Do not drop, merge, sort or reword any row. Remove only header, page and balance lines, and list every line you removed.
At the end give me, for each table: the number of rows and the sum of the Amount column, so I can compare them with the original files.
```

## 2. Propose a classification for every unmatched line.

```text
Attached is my bank reconciliation workbook for [MONTH YEAR]. In the Bank and Ledger sheets, the Match column was filled by a formula that pairs lines by amount. Work only on the lines marked Unmatched.
For each Unmatched line propose ONE classification from this list and give the reason in one sentence:
- Timing: in the ledger, will reach the bank next month (deposit in transit, payment not yet charged).
- Book it: in the bank, missing from the ledger (fees, interest, loan instalments, returned receipts).
- Posting error: recorded in the ledger with the wrong amount; pair it with the bank line it should match and show the difference.
- Duplicate: the same transaction recorded twice in the ledger (same reference, same amount).
- Ask: you cannot tell from the data.
Use only what is in the file: dates, references, descriptions and amounts. If a reason depends on something not in the file, choose Ask and say what you would need.
Return a table: sheet, row, date, description, amount, proposed classification, reason. Then show the totals per classification with the sums written out.
```

## 3. Draft the proposed entries and the reconciliation statement.

```text
I have typed the classifications into the workbook and the Reconciliation sheet shows a difference of [0.00].
1. For every line classified Book it, Posting error or Duplicate, draft a proposed journal entry dated [31/12/2026]: accounts, debit, credit and a one-line description. Check that debits equal credits. Where the split of an amount is not in the file (for example capital and interest in a loan instalment), write SPLIT FROM [DOCUMENT] instead of guessing. Label everything PROPOSAL - NOT POSTED.
2. Show the net effect of the entries on the ledger bank balance, with the sum written out, and confirm that ledger closing balance + net effect equals the adjusted bank balance.
3. Write the reconciliation statement in two blocks: bank side (closing balance per statement, deposits in transit, outstanding payments, adjusted balance) and ledger side (closing balance per ledger, each proposed entry, adjusted balance).
```

## 4. Write the note for the reviewer.

```text
Write a reconciliation note for the person who reviews and signs it, in plain language, maximum 150 words: account and month, closing balances, adjusted balance, the items in transit with the date they should clear, the proposed entries and their total, and every item still marked Ask with its amount.
No adjectives and no reassurance. If something is open, say it is open.
```

Guide: https://agentsfinance.io/entries/tutorial-bank-reconciliation-excel-template-chatgpt-claude-copilot/
