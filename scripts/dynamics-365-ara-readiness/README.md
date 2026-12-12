# Dynamics 365 Finance account reconciliation agent: readiness check and UAT kit

Agents Finance template based on Microsoft Learn: *Account Reconciliation Agent (production ready preview)* (last updated 10 Nov 2026), *Set up and configure the Account reconciliation agent*, *Agent management* and *Account reconciliation* (read on 30 Nov 2026). Not published or endorsed by Microsoft. Licence: MIT-0. All data is fictitious.

Guide: https://agentsfinance.io/entries/dynamics-365-finance-account-reconciliation-agent-2026/
Guía en español: https://agentsfinance.io/es/entradas/dynamics-365-finance-agente-conciliacion-cuentas-2026/

## Files

| File | What it is |
| --- | --- |
| `ara_readiness_check.py` | Go/no-go check (Python 3.9+, standard library). Reads the two files below and prints GO, GO WITH CONDITIONS or NO-GO. Exit code 0/1/2, 3 on input error. |
| `environment.example.json` | Facts an admin collects by hand: versions, packages, features, Copilot Studio publishing, data residency, credits, agent identity and roles, agent settings, batch status, retention. Fictitious, with deliberate gaps. |
| `uat-test-cases.en.csv` / `uat-test-cases.es.csv` | 14 user acceptance tests (9 must-pass), each with the expected result per Microsoft's documentation and what to record. |
| `uat-results.example.csv` | Fictitious results for the 14 tests. |
| `readiness-report.example.md`, `findings.example.csv` | What the script printed on the example files (NO-GO: 3 HIGH, 4 MEDIUM, 4 INFO). |

## Run it

```bash
python3 ara_readiness_check.py --self-test
python3 ara_readiness_check.py --env environment.example.json --uat uat-results.example.csv --out-dir out
```

Copy `environment.example.json`, replace every value with what you see in your own environment, run the tests in a sandbox, fill in the results and run the script again. It does not connect to Dynamics 365, Dataverse or Power Platform.

## Limits

- The minimum versions, features and roles are the ones Microsoft Learn listed on 30 Nov 2026. The agent is a production ready preview: re-check the pages before you rely on them.
- The credits-per-exception rate is an input. Microsoft's Learn pages we read do not publish it; a Microsoft partner (proMX, 11 Nov 2026) states 2 Copilot credits per exception. Confirm it in Microsoft's agent usage estimator and in your Power Platform admin center.
- T07 asks you to record what happens to a posted journal when you undo an exception: the documentation we read does not say.
