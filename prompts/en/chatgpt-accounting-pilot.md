# Prompts for a ChatGPT for Accounting pilot

Agents Finance templates (MIT-0). Not OpenAI documentation: what ChatGPT returns depends on your plan, workspace
settings, the connectors you installed and the permissions of the user you signed in with. Replace the {{VARIABLES}}.

## 1. Bill and receipt entries as a CSV, nothing created (Accounting plugin)
```text
Company: {{COMPANY}}. Period: {{PERIOD}}. Use only the invoices and receipts in {{SOURCE}} (folder or mail label).
Use the chart of accounts in {{CHART_FILE}} and these coding rules: {{RULES}}.
Do not create, update or send anything in any connected app.
Return one CSV row per document with exactly these columns:
proposal_id,company,doc_type,counterparty,doc_number,doc_date,account,net,tax_rate,tax,gross,source_ref,prepared_by,approved_by,status_in_app,write_route,chatgpt_flag
prepared_by = chatgpt, approved_by empty, status_in_app empty, write_route = {{ROUTE}}.
In chatgpt_flag write why a line is unclear (missing number, unreadable amount, tax rate you are not sure of,
possible duplicate). Never guess an account or a tax rate: flag it.
```

## 2. Bank reconciliation with the evidence on both sides
```text
Reconcile {{BANK_EXPORT}} with the ledger for account {{ACCOUNT}} in {{COMPANY}}, {{PERIOD}}.
Give three separate tables: proposed matches, possible duplicates, and unmatched items (missing transactions,
fee or currency differences). For every row show the source row and amount on each side. Do not post anything.
End with the difference between the bank closing balance and the ledger balance, and what explains it.
```

## 3. Month-end report in your template
```text
Use my template {{TEMPLATE_FILE}} for {{COMPANY}}. Current period {{PERIOD}}, comparison {{PRIOR_PERIOD}}.
Keep my layout. Explain every change above {{MATERIALITY}} and, for each explanation, cite the workpaper or report
and the figure it comes from. List any figure you could not tie to a record as "unsupported".
```

## 4. Before a retry
```text
The last request to create {{DOC_TYPE}} {{DOC_NUMBER}} for {{COUNTERPARTY}} did not confirm. Do not try again.
Search {{APP}} for documents from {{COUNTERPARTY}} dated {{DATE}} with amount {{AMOUNT}} and tell me whether one
already exists, with its ID and status.
```

## 5. Switching clients (accountants and bookkeepers)
```text
Before anything else: tell me which company and which connected account you are using now, and the last three
documents you see in it. Stop if it is not {{COMPANY}}.
```

## 6. Monthly review of the pilot
```text
From review-log.csv, count proposals accepted, edited and rejected, the reasons for edits, and the gate's BLOCK
codes. Which rule or prompt change would have avoided the three most frequent edits? Do not change anything.
```
