# Payment reminder prompts for ChatGPT, Claude or Copilot

Agents Finance template (agentsfinance.io), free to use and adapt. Written by Agents Finance, not by any vendor.
Companion file: aged-receivables-sample.en.csv (invented example data, as at 4 December 2026).
Guide: https://agentsfinance.io/entries/prompt-payment-reminder-emails-chatgpt-claude-aged-receivables/

Review every answer and every email before anything is sent. Use a business or work plan, follow your
company's policy on customer data, and replace every {{PLACEHOLDER}}:

- DATE: the "as at" date of the export. LANGUAGE: language of the emails.
- PAYMENT_DETAILS: payment link or bank details. PAY_BY_DATE: the date you ask them to pay by.
- SIGNATURE: name, role and company. NEXT_STEP: the only next step you have decided for final notices
  (for example "a call from our finance manager" or "pausing new orders").
- EXTRA_TERMS: interest, fees or anything else you have decided to mention, or "none".
- REPLY: the customer's reply, without bank details. INVOICE_DETAILS: invoice, amount, due date and notes.
- LAST_WEEK_TOTALS: last week's bucket totals, or "not available".

## Prompt 1. Check the aged receivables before chasing anyone

```text
You are helping an accounts receivable team. Attached is our aged receivables export as at {{DATE}}.
Do not write any emails yet.

1. Recalculate days past due from the due date and {{DATE}}. List any row where your figure differs from the file.
2. Give the total open balance, the amount not yet due, and the past-due amount in these buckets: 1-30, 31-60, 61-90, over 90 days.
3. List separately, with the reason taken from the notes column:
   - disputed invoices,
   - invoices with a promise to pay and its date,
   - credit notes or payments that are not applied to an invoice,
   - payments that may already have arrived,
   - customers marked as needing someone's approval before contact.
4. Use only the data in the file. If a column is missing or a note is unclear, say so instead of guessing.

Output: one table with the bucket totals, then the lists above. End with: "Check before chasing: ..." and the rows a person must look at first.
```

## Prompt 2. Build this week's chase list

```text
Using the same file and the checks you just made, build this week's chase list.

Rules:
- Leave out invoices that are not yet due, disputed invoices, invoices with a promise to pay that has not yet passed, payments that may already have arrived, and customers that need approval first.
- Net any unapplied credit note against the same customer's open invoices and show the net amount.
- Group invoices by customer so each customer gets one message, not one per invoice.
- Tone by the oldest invoice in the group: 1-30 days friendly, 31-60 days firm, over 60 days final notice.
- Sort by tone (final notice first), then by amount, largest first.

Output: a table with customer, contact, invoices, net amount, oldest days past due, tone and one line of context from the notes. Then the excluded items, each with its reason.
```

## Prompt 3. Draft the reminder emails

```text
Draft one email per customer on the chase list, in {{LANGUAGE}}.

For each email:
- Subject line that includes the invoice numbers.
- Greeting with the contact name from the file.
- The invoices, amounts and due dates exactly as in the file, and the net amount if a credit note applies.
- How to pay: {{PAYMENT_DETAILS}}.
- One clear request: payment by {{PAY_BY_DATE}}, or a reply with the payment date or a reason if something is wrong.
- Signed as {{SIGNATURE}}.

Tone: friendly emails assume an oversight and stay under 100 words. Firm emails say the invoice is overdue and ask for a payment date, under 140 words. Final notices are formal and factual, under 160 words, and state only this next step: {{NEXT_STEP}}.

Do not mention late-payment interest, fees, collection agencies or legal action unless I add them here: {{EXTRA_TERMS}}. Do not invent facts, dates or promises that are not in the file.
```

## Prompt 4. Answer the customer's reply

```text
A customer has replied to a payment reminder. Their reply and the invoice details are below.

Reply: {{REPLY}}
Invoice details: {{INVOICE_DETAILS}}

1. Classify the reply: says already paid, disputes the invoice, asks for more time or a payment plan, asks for a copy of the invoice, or other.
2. Write a short, polite answer that asks only for what we need to close the point (for "already paid": date, amount and the reference they used).
3. Write a note for our team: what to check in the ledger or bank, who decides, and what to write in the notes column.

Do not agree to a payment plan, a discount or a credit note. Write "NEEDS DECISION" where a person has to decide.
```

## Prompt 5. Weekly collections summary for management

```text
From the aged receivables file and the chase list, write a summary for the CFO in under 200 words:
- Past-due total and the change by bucket against last week's figures: {{LAST_WEEK_TOTALS}}.
- The five largest past-due balances, with status (chased, promised, disputed, waiting for approval).
- Cash we can reasonably expect in the next 14 days: only promises with a date and payments already received but not matched, each listed.
- Disputes and decisions needed, with the owner if the notes name one.

Use only the data provided. Mark any estimate as an estimate.
```

## Copilot in Outlook (short version)

```text
Write a firm but polite payment reminder to {{CONTACT}} at {{CUSTOMER}} for invoices {{INVOICES}}, total {{AMOUNT}}, due {{DUE_DATES}}. Ask them to pay by {{PAY_BY_DATE}} using {{PAYMENT_DETAILS}}, or to reply with a payment date. Keep it under 140 words. Do not mention interest, fees or legal action.
```
