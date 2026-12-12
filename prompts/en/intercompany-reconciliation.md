# Intercompany reconciliation: five prompts

Agents Finance template, free to use and adapt. Replace the [BRACKETS] with your data. Use them in order, in the same chat, with the CSV attached.

## Prompt 1 · Check the data before matching

```text
Attached is a CSV with the intercompany lines of two entities in our group at [PERIOD END]: [ENTITY A] (what [ENTITY B] owes it) and [ENTITY B] (what it owes [ENTITY A]). Amounts are in [CURRENCY]; payments are negative.
Before matching anything:
1. Tell me how many lines each entity has and its total, with the sum written out.
2. Compare each total with these ledger balances: [ENTITY A] [BALANCE A], [ENTITY B] [BALANCE B]. If a total does not agree, stop and tell me.
3. List any line with a blank date, reference or amount, and any line dated after [PERIOD END].
Do not match, correct or delete anything yet.
```

## Prompt 2 · Match line by line

```text
Now match the two entities' lines. Apply these rules in order:
1. Same reference and same amount: MATCHED.
2. Same reference, different amount: AMOUNT DIFFERENCE. Show both amounts and the difference.
3. No line with that reference on the other side: ONE SIDE ONLY. Say which entity has it.
4. Never match two lines only because their amounts look alike.
Return one table: reference | description | amount [ENTITY A] | amount [ENTITY B] | difference | status.
Then check your own work: the differences must add up to total [ENTITY A] minus total [ENTITY B]. Write that sum out. If it does not agree, say so; do not adjust any figure to make it agree.
```

## Prompt 3 · Name the cause of each difference

```text
For each line that is not MATCHED, give the most likely cause, using only these labels:
- TIMING: booked by one entity this period and by the other next period (goods or invoices in transit).
- CASH IN TRANSIT: a payment one entity has booked and the other has not received yet.
- AMOUNT ERROR: same transaction, different amount (look for typing errors such as swapped digits).
- MISSING ENTRY: a charge that only one side has booked, with nothing in transit.
- FX: same amount in the original currency, different after conversion.
- DUPLICATE: the same transaction twice on one side.
For each one write: who should fix it ([ENTITY A], [ENTITY B], or nobody because it clears next month), the document that proves it, and one question for the other entity's accountant. If you are not sure, write UNSURE and why. Do not propose journal entries.
```

## Prompt 4 · Draft the balance confirmation

```text
Draft a short email from me to the accountant of [ENTITY B] to agree our intercompany balance at [PERIOD END]. Include our balance, their balance, the difference and a table with each open item: what we think happened and what we need from them (a document or an entry). Ask for a reply by [DATE]. Neutral tone, no blame, at most 150 words plus the table. Use only the figures in the tables above.
```

## Prompt 5 · Propose the entries and the elimination

```text
Confirmed by both sides: [PASTE WHAT EACH SIDE CONFIRMED]. Draft the following, labelled PROPOSAL - NOT POSTED:
1. The correcting entries for each entity: date, accounts, debit and credit. Use only these account names: [PASTE YOUR INTERCOMPANY ACCOUNTS]. If you need another account, write ACCOUNT? instead of inventing one.
2. Each entity's balance after those entries, with the sum written out. The two must be equal; if they are not, stop and show the gap.
3. The consolidation elimination for the agreed balance.
4. A note for the reviewer, at most 100 words: starting difference, items cleared, items still open and who owns them.
```
