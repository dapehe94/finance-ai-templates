# SAP Joule for treasury: agent status table, shadow check and pilot kit

Agents Finance template (MIT-0). Not affiliated with SAP. Explained in:
- EN https://agentsfinance.io/entries/guide-sap-joule-treasury-cash-management-agents-2026/
- ES https://agentsfinance.io/es/entradas/guia-sap-joule-tesoreria-gestion-caja-agentes-2026/

| File | What it is |
| --- | --- |
| `sap-joule-treasury-pilot.en.xlsx` / `.es.xlsx` | Workbook: SAP's treasury agents and their status on 24 Nov 2026 with sources, 14-step pilot checklist, policy parameters, shadow log with formulas, AI Units estimator with formulas |
| `joule_cash_transfer_check.py` | Python 3.9+ (standard library). Re-checks transfer proposals against your policy outside the agent and counts AI Units |
| `positions.example.csv` / `proposals.example.csv` / `policy.example.json` | Fictitious group: 8 bank accounts, 8 proposals, policy |
| `check.example.txt` / `check.example.csv` | Output of the script on the example |
| `treasury-policy-template.en.md` / `.es.md` | Treasury policy text to adapt before uploading it to the agent |
| `prompts.en.md` / `prompts.es.md` | Prompts for Joule and for the daily and monthly review |
| `build_workbook.py` | Rebuilds the workbooks (needs openpyxl) |

Run:

```bash
python3 joule_cash_transfer_check.py --self-test
python3 joule_cash_transfer_check.py positions.example.csv proposals.example.csv policy.example.json --out check.csv
```

Exit code 1 means review needed (a proposal is not READY or an account stays below its minimum).

Sources (checked 24 November 2026): SAP Cash and Treasury Assistant page, SAP News Center AI release highlights
Q4 2025 and Q3 2026, SAP Sapphire 2026 Innovation News Guide, Feature Scope Description for Cash Positioning
Agent (14 May 2026), SAP Community post on activation constraints (20 October 2026), SAP AI pricing page.
