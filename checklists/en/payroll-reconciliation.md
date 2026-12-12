# Year-end payroll reconciliation: ten checks and four prompts for ChatGPT, Claude or Copilot

Agents Finance template, free to use and adapt. Replace every {{VARIABLE}}. Use totals per pay run only: no names, ID numbers or bank details. Review every answer before you use it.

Sample workbook: payroll-year-end-sample.en.xlsx (invented data).

Guide: https://agentsfinance.io/entries/guide-payroll-reconciliation-general-ledger-year-end-chatgpt-claude-copilot/

## The ten checks

| # | Check | Expected result | Where AI helps |
|---|---|---|---|
| 1 | Each run adds up: gross − withholding − employee contributions = net | No run off by a cent | Prompt 1 recalculates every run |
| 2 | Runs roll up to months, quarters and the year | Quarter totals match what payroll reports | Prompt 1 builds the totals |
| 3 | Every run in the register has a journal in the ledger, including off-cycle runs | One journal per run | Prompt 2 matches runs to journals |
| 4 | Gross pay for the year = wages expense account | Zero, or explained | Prompt 2 subtracts |
| 5 | Employer contributions = their expense account | Zero, or explained | Prompt 2 flags equal-and-opposite gaps |
| 6 | Withholding payable at year-end = withholding not yet paid over | Usually the last period's withholding | Prompt 2 works out what it should hold |
| 7 | Contributions payable = contributions not yet paid | Usually December's | Prompt 2 works it out |
| 8 | Every net pay transfer in the bank is matched to a run | No unmatched payroll lines | Prompt 2 lists the orphans |
| 9 | Each filed return = the register for that period | Zero, or a correction planned | Prompt 3 compares them |
| 10 | Payments outside payroll (expense claims, benefits paid by AP) reviewed | A list for payroll to decide | Ask, do not assume |

## Prompt 1 — Prove the payroll register adds up

```text
I attach our payroll register for {{YEAR}}, one row per pay run, with totals only.
1. For each run, recalculate: gross pay − income tax withheld − employee social security = net pay. List every run where the result differs from the net pay column, with the difference.
2. Give totals by month, by quarter and for the year for every column. Show the sums.
3. List the runs that are not regular monthly runs (off-cycle, bonus, corrections) separately.
Do not round, merge or drop any run. If a column is missing, stop and ask me.
```

## Prompt 2 — Register against the ledger and the bank

```text
I also attach the journal lines and the closing balances of our payroll accounts at {{YEAR_END}}, and the payroll lines of our bank statement.
Account mapping: gross pay = {{WAGES_ACCOUNT}}, employer social security = {{EMPLOYER_SS_ACCOUNT}}, withholding payable = {{WITHHOLDING_ACCOUNT}}, social security payable = {{SS_PAYABLE_ACCOUNT}}, net pay payable = {{NET_PAY_ACCOUNT}}.
Withholding is paid {{WITHHOLDING_PAYMENT_RULE}}; social security is paid {{SS_PAYMENT_RULE}}.
1. Match every register run to a payroll journal. List runs with no journal and journals with no run.
2. For each expense account, show register total, ledger total and difference.
3. Work out what each liability account should hold at {{YEAR_END}} from the register and the payment rules, and compare it with the ledger balance.
4. Match every bank line to a run or a payment journal and list anything unmatched.
5. Classify each difference as MISSING, MISCODED (same amount, opposite sign on two accounts), TIMING or UNEXPLAINED, and show the arithmetic. Do not propose journal entries.
```

## Prompt 3 — Register against the payroll tax returns

```text
Here are the totals of the payroll tax returns we filed for {{YEAR}}: {{RETURN_TOTALS}}.
1. For each filed period, compare the gross pay and the withholding reported with the register totals for the same period. Show each difference.
2. Tell me what the return for {{OPEN_PERIOD}} should report according to the register, including off-cycle runs.
3. Compare the sum of all periods with the annual totals I am about to report: {{ANNUAL_FORM_TOTALS}}.
Do not explain a difference you cannot see in the files; write UNEXPLAINED and the question I should ask payroll.
```

## Prompt 4 — The reconciliation note for the file

```text
Using only the results above, write a note of no more than 250 words for the year-end file and the auditor:
1. A table: each check, the figures compared, the difference and its status (agreed / explained / open).
2. For each difference: cause, evidence I still need, and who must act (payroll, accounting, tax).
3. The corrections to make, as a list for me to approve. No new facts; write [TO CONFIRM] where something is missing.
```
