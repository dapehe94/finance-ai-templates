# Sage Copilot for finance: product table, test battery and agent access review

Agents Finance template (MIT-0). Not affiliated with Sage. Explained in:
- EN https://agentsfinance.io/entries/guide-sage-copilot-sage-50-intacct-x3-finance-2026/
- ES https://agentsfinance.io/es/entradas/guia-sage-copilot-sage-50-intacct-x3-finanzas-2026/

| File | What it is |
| --- | --- |
| `sage-copilot-pilot.en.xlsx` / `.es.xlsx` | Workbook: what Sage Copilot does in Sage Accounting, Sage 50 (UK and Spain), Sage Active, Sage Intacct and Sage X3, how you get it and the official price (checked 27 Nov 2026, with sources); 12-question test battery with formulas; 14-step pilot checklist; monthly agent review log with formulas |
| `sage_agent_access_review.py` | Python 3.9+ (standard library). Monthly review of Sage Intacct agent roles: effective access (agent role AND user), write access on sensitive objects, drift against last month, agent roles on people, segregation of duties through an agent, unused grants |
| `roles.example.csv` / `assignments.example.csv` / `agents.example.csv` / `baseline.example.csv` / `policy.example.json` | Fictitious company: 6 roles, 6 users, 2 example partner agents, last month's baseline and policy |
| `check.example.txt` / `check.example.csv` | Output of the script on the example (4 HIGH, 1 MEDIUM) |
| `prompts.en.md` / `prompts.es.md` | Prompts for the Finance Intelligence Agent, close and variance work, Sage 50 reminders and the review |
| `build_workbook.py` | Rebuilds the workbooks (needs openpyxl) |

Run:

```bash
python3 sage_agent_access_review.py --self-test
python3 sage_agent_access_review.py roles.example.csv assignments.example.csv agents.example.csv policy.example.json \
  --baseline baseline.example.csv --out check.csv
```

Exit code 1 means review needed (a HIGH or MEDIUM finding).

The CSV files are prepared by you from Sage Intacct role and user exports; the script never connects to Sage.
Rules come from the Sage Intacct 2026 R4 release note "Customize Marketplace agent permissions" (an agent acts
only when both the agent role and the user have the permission; developer updates approved by Sage overwrite the
agent role; agent roles assigned to users pass future updates on to those users).

Sources (checked 27 November 2026): Sage UK pricing, Sage Accounting pricing, Sage 50 Accounts page, Sage UK
knowledge base article 250603141756020, Sage Spain Sage 50 pricing and Sage Active pages, Sage Intacct release
notes 2026 R1 (Close Automation) and 2026 R4 (Finance Intelligence Agent GA, Marketplace agent permissions), Sage
press release of 5 November 2026 (AI Workspaces), Sage X3 support blog (6 January 2026) and Sage press release of
3 February 2026 (Sage X3).
