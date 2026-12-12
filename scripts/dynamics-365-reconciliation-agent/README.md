# Reconciliation agent pilot kit (Dynamics 365 Finance) / Kit de piloto del agente de conciliación

Agents Finance template based on Microsoft's Canada Goose customer story (27 October 2026) and the Microsoft Learn
pages on the Account reconciliation agent (checked 13 November 2026). Not published by Microsoft or Canada Goose.
Licence: MIT-0. All example data is fictitious.

Plantilla de Agents Finance basada en el caso de Canada Goose publicado por Microsoft (27/10/2026) y en las páginas de
Microsoft Learn sobre el Account reconciliation agent (consultadas el 13/11/2026). No la publican Microsoft ni Canada Goose.
Licencia MIT-0. Todos los datos de ejemplo son ficticios.

## Files / Ficheros

| File | What it is |
| --- | --- |
| `recon_shadow_check.py` | Python 3 (standard library). Recomputes subledger-vs-GL exceptions from two CSV exports and reviews the agent/person action log against `policy.example.json`. Never touches the ERP. |
| `subledger.example.csv`, `ledger.example.csv` | Fictitious exports for two legal entities (AP, AR, bank, tax). |
| `agent-actions.example.csv` | Fictitious pilot log: what the agent suggested and what a person did. |
| `policy.example.json` | Rounding tolerance, accept-without-change tolerance, materiality, bulk-group materiality. |
| `reconciliation-agent-pilot.en.xlsx` / `.es.xlsx` | Workbook: setup checklist (13 steps), pilot log, policy, KPIs with formulas, monthly sign-off. |
| `build_workbook.py` | Rebuilds both workbooks (needs `openpyxl`). |
| `prompts.en.md` / `prompts.es.md` | Three reviewer prompts that only use the script outputs. |

## Run / Ejecutar

```bash
python3 recon_shadow_check.py --self-test
python3 recon_shadow_check.py --subledger subledger.example.csv --ledger ledger.example.csv \
  --actions agent-actions.example.csv --policy policy.example.json --out-dir out
```

Expected with the example data: 8 shadow results (3 in subledger not in ledger, 2 in ledger not in subledger,
2 voucher amount mismatches, 1 rounding), 7 flags (2 high, 4 medium, 1 info), exit code 1.

Con los datos de ejemplo: 8 resultados (3 en auxiliar y no en mayor, 2 en mayor y no en auxiliar, 2 diferencias de
importe, 1 redondeo), 7 avisos (2 altos, 4 medios, 1 informativo) y código de salida 1.

## Column mapping / Columnas

Column names are our convention, not a Microsoft export format. Map your own exports:

- subledger / ledger: `legal_entity, area (AP|AR|BANK|TAX), voucher, date, main_account, amount` (signed, same sign convention on both sides).
- actions: `legal_entity, area, voucher, main_account, issue_type, difference, suggested_action, final_action, actioned_by, reviewed_by, comment, group_id, undone`.
  Actions accepted: `Accept without change`, `Create journal entry`, `Reverse`, `Link transactions` (and the workspace aliases `Posted adjustment`, `Reversed transaction`, `Accepted without changes`, `Match exceptions`).
