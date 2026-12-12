# ChatGPT for Accounting: connector table, entry gate and pilot kit

Agents Finance template (MIT-0). Not affiliated with OpenAI or with any accounting software vendor. Explained in:
- EN https://agentsfinance.io/entries/guide-chatgpt-for-accounting-plugins-ledger-write-access-2026/
- ES https://agentsfinance.io/es/entradas/guia-chatgpt-para-contabilidad-conectores-que-pueden-escribir-2026/

| File | What it is |
| --- | --- |
| `chatgpt-accounting-pilot.en.xlsx` / `.es.xlsx` | Workbook: the eight launch connectors (what they read, whether they write, documented controls, availability, source), software outside the list (Holded, Odoo 20, a3, Sage 50), 12-step pilot checklist, review log with formulas |
| `chatgpt_entry_gate.py` | Python 3.9+ (standard library). Checks ChatGPT's proposed bill, invoice and receipt entries outside ChatGPT before anyone approves them |
| `proposals.example.csv` / `chart.example.csv` / `ledger.example.csv` / `policy.example.json` | Fictitious company: 10 proposals, chart of accounts, booked documents, policy |
| `check.example.txt` / `check.example.csv` | Output of the script on the example |
| `prompts.en.md` / `prompts.es.md` | Prompts for entries as CSV, bank reconciliation, month-end report, retries, client switching and the monthly review |
| `build_workbook.py` | Rebuilds the workbooks (needs openpyxl) |

Run:

```bash
python3 chatgpt_entry_gate.py --self-test
python3 chatgpt_entry_gate.py proposals.example.csv chart.example.csv ledger.example.csv policy.example.json --out check.csv
```

Exit code 1 means a person has to look (a proposal is not READY).

Sources (checked 25 November 2026): OpenAI's ChatGPT for Accounting page, Help Center article "Using ChatGPT for
accounting work" and ChatGPT release notes (18 November 2026); OpenAI plugin listings for QuickBooks, Xero, BILL,
FreshBooks, NetSuite, QuickStart, Rillet and Campfire; Intuit, Xero, BILL, FreshBooks, Rillet and Campfire documentation;
ChatGPT Learn page on computer use.
