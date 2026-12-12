# Balance confirmation letters for your auditor: five prompts

Agents Finance template, free to use and adapt. Original text of this directory; not text from the cited sources.
Entry: https://agentsfinance.io/entries/prompt-balance-confirmation-letters-chatgpt-claude-copilot/

Use the five prompts in one chat, with your aged receivables attached. Replace the [BRACKETS]. The auditor chooses the customers, sends the letters and receives the replies; you sign the authorisation; the assistant fills in and adds up. Never let it send, chase or post anything.

## 1. Fill in the selection and tie it to the ledger.

```text
Attached is our aged receivables at [YEAR END]: one row per open invoice, with customer ID, customer, billing email, date the email was last changed, invoice, invoice date, due date, amount and "selected_by_auditor" (Y/N). Amounts are in [CURRENCY].
1. Add up all rows and compare the total with our receivables ledger balance of [LEDGER BALANCE]. Write the sum out. If it does not agree, stop and tell me.
2. For each customer marked Y, give one row: customer ID | customer | balance at [YEAR END] | number of open invoices | invoice numbers and amounts. Show how each balance adds up.
3. Give the total of the selected balances and its share of the ledger balance.
4. List anything odd: credit balances, invoices dated after [YEAR END], blank emails.
Do not add, drop or change any customer. The auditor chose the list.
```

## 2. Draft the letter as a mail merge.

```text
Draft one confirmation letter on our letterhead for me to review and sign. If the auditor gave us a template, follow it exactly: [PASTE TEMPLATE OR WRITE "NONE"].
The letter must:
- Say that our auditors, [AUDIT FIRM], are auditing our accounts at [YEAR END], and that we authorise and ask the customer to reply directly to them.
- Show the balance we hold and the open invoices, and ask the customer to confirm it or give its own balance and the reason for any difference.
- Give only the auditor's reply details: [AUDITOR'S REPLY DETAILS]. No reply address of ours.
- Be under 200 words, plain and polite, with space for the customer's signature and date.
Use merge fields in «angle quotes»: «Customer», «Balance», «Invoices». Then give me the data table for Word with exactly those columns, one row per selected customer, from the table above.
```

## 3. Flag addresses for the auditor.

```text
Check the billing email of each selected customer. Flag it if: it was changed in the last 90 days before [YEAR END]; it uses a free webmail domain while the customer's name suggests a company domain; or it is blank.
Return: customer ID | email | date last changed | reason for the flag | what we can give the auditor to support it (contract, earlier correspondence, website).
Do not correct any email. The auditor decides which addresses to use.
```

## 4. Explain the replies that disagree.

```text
The auditor has sent us these replies to explain: [PASTE REPLIES]. Our balances are in the table above.
For each customer:
1. Write our balance, their balance and the difference (theirs minus ours).
2. Give the difference one label: AGREED, CASH IN TRANSIT (they paid before year end, we received it after), DISPUTE (they withhold an amount and say why), CUT-OFF (goods or services around year end that one side booked in the other year), POSTING ERROR, or UNKNOWN.
3. Name the document that proves it (bank statement, delivery note, credit note, email) and who on our side should fetch it.
Then add up the differences and write the sum out. Do not propose journal entries and do not decide whether anything is a misstatement; that is for us and the auditor.
```

## 5. Status note and documents for non-replies.

```text
With the tables above, write:
1. Replies received, by number and by value of the selected balances, with the sums written out.
2. For each customer that did not reply: its balance and the documents we hold that the auditor may ask for (receipts after [YEAR END] for those invoices, delivery notes, sales near year end). Do not say whether they are enough; the auditor decides.
3. Exceptions still open, with owner and target date.
4. Anything that may need an entry before we close, labelled TO DISCUSS WITH THE AUDITOR.
5. A note for [CFO], under 120 words.
```

## Sample (invented)

- receivables-sample.en.csv: eight customers, ledger 61,240.00; six selected by the auditor, 53,390.00.
- replies-sample.en.csv: five replies, three exceptions adding up to -2,130.00; C04 did not reply.
