# Treasury policy for AI cash positioning (template)

Agents Finance template (MIT-0), not an SAP document. SAP says the Cash Positioning Agent generates transfer
proposals "based on the uploaded treasury policies". SAP does not publish the format it expects: adapt this
text to the format your release accepts and keep this version as the controlled master.

Version: {{VERSION}} · Owner: {{TREASURER_ROLE}} · Approved on: {{DATE}} · Next review: {{DATE + 3 MONTHS}}

## 1. Scope
- Company codes in scope: {{COMPANY_CODES}}
- Bank accounts in scope: listed in Annex A (account ID, bank, currency, purpose).
- Out of scope, never used as source or destination: tax accounts, payroll accounts, escrow, pledged or
  restricted cash, accounts of entities in liquidation. {{OTHER_EXCLUSIONS}}

## 2. Balances per account
- Minimum operating balance: Annex A, column "minimum". No proposal may take a source account below it.
- Target balance: Annex A, column "target". Surplus above "maximum" is idle cash to concentrate.
- Data freshness: do not propose transfers involving an account whose last bank statement is older than
  {{N}} business day(s). Report the account instead.

## 3. Allowed transfers
- Same currency only. No FX conversion is proposed by the agent.
- Within one company code: allowed between in-scope accounts.
- Between company codes: only these directions, covered by an intercompany loan or cash pooling agreement:
  {{FROM}} -> {{TO}} (agreement {{REF}}), ...
- Value date: today or later, respecting the bank cut-off times in Annex B.

## 4. Limits and approvals
- Hard cap per transfer: {{CURRENCY}} {{AMOUNT}}. Above it, no proposal: escalate to {{ROLE}}.
- Second approver required above: {{CURRENCY}} {{AMOUNT}}.
- The person who accepts a proposal cannot release the resulting payment. Payment release follows the
  existing bank transfer approval workflow and bank signatory rules, unchanged.

## 5. Priorities when cash is short
1. Cover payroll and tax payments due within {{N}} days.
2. Cover supplier payment runs already approved.
3. Restore minimum balances, largest shortfall first.
4. Only then, concentrate idle cash to the header account {{ACCOUNT}} or reduce drawn credit lines.

## 6. Bank concentration
- No bank should hold more than {{PCT}}% of the group's cash in one currency at end of day. Report breaches;
  do not fix them by transfer without treasurer approval.

## 7. Explanations and records
- Every proposal states: source and destination accounts, amount, value date, the rule it applies
  (section number) and the projected closing balance of both accounts after the transfer.
- Rejected or edited proposals are recorded with the reason in the shadow log.

Annex A: account list with minimum, target and maximum balances.
Annex B: bank cut-off times by bank and payment type.
