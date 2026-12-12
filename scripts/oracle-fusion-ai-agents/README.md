# Oracle Fusion finance AI agents: 26D list, AI Units estimator and pilot kit

Agents Finance template (MIT-0). Not affiliated with Oracle. Explained in:
- EN https://agentsfinance.io/entries/guide-oracle-fusion-ai-agents-finance-list-ai-units-2026/
- ES https://agentsfinance.io/es/entradas/guia-agentes-ia-oracle-fusion-finanzas-lista-ai-units-2026/

| File | What it is |
| --- | --- |
| `oracle-fusion-finance-agents.en.xlsx` / `.es.xlsx` | Workbook: finance agents in 26D (what each does, whether it changes data, access, our control), AI Units estimator with formulas, Oracle's factor table, 14-step pilot checklist, monthly review and sign-off |
| `oracle_ai_units_estimator.py` | Python 3.9+ (standard library) estimator. Applies Oracle's rule: ceil(input+output tokens / 10,000) x Action Value Factor, per action |
| `workloads.example.csv` | Fictitious workloads (volumes and tokens are assumptions, not Oracle figures) |
| `config.example.json` | Allocation (30,000 AI Units per production environment per month), pooled units, list price |
| `estimate.example.csv` / `estimate.example.txt` | Output of the script on the example |
| `prompts.en.md` / `prompts.es.md` | Outcome prompts (Ledger, Payables close, bank reconciliation) and an SOP template |
| `build_workbook.py` | Rebuilds the workbooks (needs openpyxl) |

Run:

```bash
python3 oracle_ai_units_estimator.py --self-test
python3 oracle_ai_units_estimator.py workloads.example.csv config.example.json --out estimate.csv
```

Exit code 1 means review needed (an n/a model choice, or the estimate exceeds the allocation).

Sources (checked 20 November 2026): Oracle Fusion Cloud Service Descriptions v110526 (Fusion AI Units Actions
Table, effective 1 October 2026), Oracle Fusion Cloud Service Global Price List (5 November 2026), Oracle
"Enterprise Resource Planning features with AI" and Financials 26D What's New. Oracle may change the factor
table with 30 days' notice: re-check it before you rely on the numbers.
