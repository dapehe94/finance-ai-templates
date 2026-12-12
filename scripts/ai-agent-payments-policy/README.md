# AI agent payments: policy workbook and pre-payment guard

Agents Finance template (MIT-0), published 17 November 2026 with the guide
https://agentsfinance.io/entries/guide-ai-agent-payments-excel-elo-approval-limits-2026/
(Spanish: https://agentsfinance.io/es/entradas/guia-agente-ia-pagos-excel-elo-limites-aprobacion-2026/).

Nothing here pays anything or connects to a bank. All data is fictitious.

| File | What it is |
| --- | --- |
| `payment_batch_guard.py` | Python 3 (standard library). Checks a proposed payment batch against the vendor master, paid history and a JSON policy: boleto check digits, amount and due date; Pix key format (CPF, CNPJ incl. alphanumeric, email, +55 phone, random key); IBAN mod-97; duplicates; recent bank-detail changes; self-approval; approval bands; auto-pay limits and daily caps; possible split payments. Writes `flags.csv` and `flags.decisions.csv`; exit code 1 if any row is BLOCK. |
| `policy.example.json` | Example policy (phase 2, auto-pay up to 2,000 per payment, 10,000 per day). |
| `payments.example.csv`, `vendors.example.csv`, `paid_history.example.csv` | Fictitious batch of 10 payments, 4 vendors and 1 paid bill. |
| `flags.example.csv`, `flags.example.decisions.csv` | Output of the run below. |
| `agent-payments-policy.en.xlsx` / `.es.xlsx` | Workbook: autonomy phases, policy, payment log with formulas, 14 pre-payment controls, monthly review. |
| `build_workbook.py` | Rebuilds both workbooks (needs `openpyxl`). |
| `agent-rules.en.md` / `.es.md` | Instructions to paste into the payment agent. |

```bash
python3 payment_batch_guard.py --selftest
python3 payment_batch_guard.py payments.example.csv vendors.example.csv paid_history.example.csv policy.example.json --out flags.example.csv --today 2026-11-17
# 10 payments: AUTO_OK 2, READY 1, NEEDS_APPROVAL 1, BLOCK 6 | 9 flags (7 high)
```

Format checks are not bank checks: a valid Pix key or IBAN can still belong to a fraudster. Confirm bank-detail changes
by phone on a number you already had.
