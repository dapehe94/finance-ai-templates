#!/usr/bin/env python3
"""
Shadow check for AI cash-positioning transfer proposals (SAP Joule Cash and Treasury pilots).

Agents Finance template (MIT-0). Not affiliated with SAP.
Explained in: https://agentsfinance.io/entries/guide-sap-joule-treasury-cash-management-agents-2026/

What it does
  SAP describes its Cash Positioning Agent as reading bank statement status and opening balances,
  adding expected cash flows, finding deficit and surplus accounts and proposing bank transfers
  "based on the uploaded treasury policies" for a cash manager to review. This script lets the
  treasury team re-check those proposals independently, outside the agent, during a pilot:

  1. Recomputes each account's projected closing balance from YOUR export
     (opening + expected inflows - expected outflows).
  2. Applies the proposed transfers in order and checks them against YOUR policy file:
     stale bank statements, unknown or blocked accounts, currency mismatches, intercompany
     routes not allowed, hard caps, second-approver limits, self-approval, duplicates,
     past value dates and sources pushed below their minimum balance.
  3. Reports accounts still in deficit, idle cash above the maximum and bank concentration.
  4. Optionally counts the AI Units a month of runs would draw, using SAP's published rates
     (Standard agent 0.02 and Advanced agent 0.05 AI Units per agent action). SAP does not
     publish the agent tier or the number of actions per run: both are YOUR assumptions.

It never connects to SAP and never moves money. Feed it CSV exports and the agent's proposals.

Usage
  python3 joule_cash_transfer_check.py positions.csv proposals.csv policy.json [--out result.csv]
  python3 joule_cash_transfer_check.py --self-test
Exit code: 0 = every proposal READY and no account left in deficit; 1 = review needed.
Standard library only (Python 3.9+).
"""
import csv
import json
import sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

AI_UNITS_PER_ACTION = {"standard": Decimal("0.02"), "advanced": Decimal("0.05")}
SEVERITY = {"READY": 0, "NEEDS_APPROVAL": 1, "BLOCK": 2}


def d(value):
    value = (value or "").strip().replace(",", "")
    return Decimal(value) if value else Decimal("0")


def money(x):
    return f"{x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):,.2f}"


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def check(positions, proposals, policy):
    as_of = date.fromisoformat(policy["as_of"])
    max_age = int(policy.get("max_statement_age_days", 1))
    blocked = set(policy.get("blocked_accounts", []))
    routes = {tuple(r) for r in policy.get("allowed_intercompany_routes", [])}
    hard_cap = {k: Decimal(str(v)) for k, v in policy.get("hard_cap_per_transfer", {}).items()}
    dual = {k: Decimal(str(v)) for k, v in policy.get("second_approver_above", {}).items()}
    conc_max = Decimal(str(policy.get("max_share_per_bank_pct", 100)))

    accounts = {}
    for p in positions:
        acc = p["bank_account_id"].strip()
        stmt = date.fromisoformat(p["statement_date"].strip())
        closing = d(p["opening_balance"]) + d(p["expected_inflows"]) - d(p["expected_outflows"])
        accounts[acc] = {
            "company": p["company_code"].strip(), "bank": p["bank"].strip(), "currency": p["currency"].strip(),
            "statement_date": stmt, "stale": (as_of - stmt).days > max_age,
            "closing": closing, "before": closing,
            "min": d(p["min_balance"]), "max": d(p["max_balance"]) if p.get("max_balance", "").strip() else None,
        }

    results, seen = [], set()
    for pr in proposals:
        pid = pr["proposal_id"].strip()
        src, dst = pr["from_account"].strip(), pr["to_account"].strip()
        cur, amt = pr["currency"].strip(), d(pr["amount"])
        vdate = date.fromisoformat(pr["value_date"].strip())
        proposer, approver = pr.get("proposed_by", "").strip(), pr.get("approved_by", "").strip()
        issues, verdict = [], "READY"

        def flag(code, level):
            nonlocal verdict
            issues.append(code)
            if SEVERITY[level] > SEVERITY[verdict]:
                verdict = level

        a, b = accounts.get(src), accounts.get(dst)
        if a is None or b is None:
            flag("UNKNOWN_ACCOUNT", "BLOCK")
        else:
            if src in blocked or dst in blocked:
                flag("BLOCKED_ACCOUNT", "BLOCK")
            if a["stale"] or b["stale"]:
                flag("STALE_BANK_STATEMENT", "BLOCK")
            if not (a["currency"] == b["currency"] == cur):
                flag("CURRENCY_MISMATCH", "BLOCK")
            if a["company"] != b["company"] and (a["company"], b["company"]) not in routes:
                flag("ROUTE_NOT_ALLOWED", "BLOCK")
        if amt <= 0:
            flag("NON_POSITIVE_AMOUNT", "BLOCK")
        if cur in hard_cap and amt > hard_cap[cur]:
            flag("OVER_HARD_CAP", "BLOCK")
        if vdate < as_of:
            flag("VALUE_DATE_IN_PAST", "BLOCK")
        key = (src, dst, cur, str(amt), str(vdate))
        if key in seen:
            flag("DUPLICATE", "BLOCK")
        seen.add(key)
        if not approver:
            flag("NOT_APPROVED", "NEEDS_APPROVAL")
        elif approver == proposer:
            flag("SELF_APPROVAL", "NEEDS_APPROVAL")
        if cur in dual and amt > dual[cur]:
            flag("SECOND_APPROVER_REQUIRED", "NEEDS_APPROVAL")
        if verdict != "BLOCK" and a is not None and a["closing"] - amt < a["min"]:
            flag("SOURCE_BELOW_MINIMUM", "BLOCK")
        if verdict != "BLOCK":
            a["closing"] -= amt
            b["closing"] += amt
        results.append({"proposal_id": pid, "from_account": src, "to_account": dst, "currency": cur,
                        "amount": money(amt), "verdict": verdict, "issues": ";".join(issues)})

    acc_rows = []
    for acc, x in accounts.items():
        notes = []
        if x["stale"]:
            notes.append("STALE_BANK_STATEMENT")
        if x["closing"] < x["min"]:
            notes.append("STILL_BELOW_MINIMUM")
        if x["max"] is not None and x["closing"] > x["max"]:
            notes.append("IDLE_CASH_ABOVE_MAXIMUM")
        acc_rows.append({"bank_account_id": acc, "company_code": x["company"], "bank": x["bank"],
                         "currency": x["currency"], "projected_before": money(x["before"]),
                         "projected_after_ready_and_pending": money(x["closing"]), "min_balance": money(x["min"]),
                         "notes": ";".join(notes)})

    conc = []
    totals = {}
    for x in accounts.values():
        totals.setdefault(x["currency"], {}).setdefault(x["bank"], Decimal("0"))
        totals[x["currency"]][x["bank"]] += max(x["closing"], Decimal("0"))
    for cur, banks in totals.items():
        total = sum(banks.values())
        for bank, amount in banks.items():
            share = (amount / total * 100) if total else Decimal("0")
            if share > conc_max:
                conc.append(f"{cur}: {bank} holds {share.quantize(Decimal('0.1'))}% (> {conc_max}%)")
    return results, acc_rows, conc


def ai_units(policy):
    est = policy.get("ai_units_estimate")
    if not est:
        return None
    tier = est.get("agent_tier", "standard").lower()
    if tier not in AI_UNITS_PER_ACTION:
        raise ValueError("agent_tier must be 'standard' or 'advanced'")
    monthly_actions = int(est["runs_per_day"]) * int(est["actions_per_run"]) * int(est["working_days_per_month"])
    units = AI_UNITS_PER_ACTION[tier] * monthly_actions
    line = f"AI Units: {monthly_actions:,} agent actions/month x {AI_UNITS_PER_ACTION[tier]} ({tier}) = {units} AI Units/month"
    price = est.get("contract_price_per_ai_unit")
    if price not in (None, ""):
        line += f" -> {money(units * Decimal(str(price)))} at your contract price"
    else:
        line += " (SAP does not publish a price per AI Unit: add your contract price to convert)"
    return line


def report(results, acc_rows, conc, units_line):
    out = ["PROPOSALS"]
    for r in results:
        out.append(f"  {r['proposal_id']}: {r['from_account']} -> {r['to_account']} {r['currency']} {r['amount']} "
                   f"=> {r['verdict']}" + (f" [{r['issues']}]" if r["issues"] else ""))
    out.append("ACCOUNTS (after READY and NEEDS_APPROVAL proposals)")
    for a in acc_rows:
        out.append(f"  {a['bank_account_id']} ({a['company_code']}, {a['bank']}, {a['currency']}): "
                   f"{a['projected_before']} -> {a['projected_after_ready_and_pending']} (min {a['min_balance']})"
                   + (f" [{a['notes']}]" if a["notes"] else ""))
    out.append("BANK CONCENTRATION")
    out.extend(f"  {c}" for c in conc) if conc else out.append("  within policy")
    counts = {k: sum(1 for r in results if r["verdict"] == k) for k in SEVERITY}
    still = sum(1 for a in acc_rows if "STILL_BELOW_MINIMUM" in a["notes"])
    out.append(f"SUMMARY: {counts['READY']} READY, {counts['NEEDS_APPROVAL']} NEEDS_APPROVAL, "
               f"{counts['BLOCK']} BLOCK; {still} account(s) still below minimum; {len(conc)} concentration warning(s)")
    if units_line:
        out.append(units_line)
    return "\n".join(out), counts, still


def run(pos_path, prop_path, pol_path, out_path=None):
    with open(pol_path, encoding="utf-8") as fh:
        policy = json.load(fh)
    results, acc_rows, conc = check(load_csv(pos_path), load_csv(prop_path), policy)
    text, counts, still = report(results, acc_rows, conc, ai_units(policy))
    print(text)
    if out_path:
        with open(out_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(results[0].keys()))
            w.writeheader()
            w.writerows(results)
    return 0 if counts["READY"] == len(results) and still == 0 else 1


def self_test():
    import os
    import tempfile
    positions = """company_code,bank_account_id,bank,currency,statement_date,opening_balance,expected_inflows,expected_outflows,min_balance,max_balance
C1,A1,Bank N,EUR,2026-11-23,500000,0,100000,100000,300000
C1,A2,Bank S,EUR,2026-11-23,20000,5000,60000,50000,
C2,A3,Bank N,EUR,2026-11-20,90000,0,0,50000,
C2,A4,Bank S,USD,2026-11-23,10000,0,0,5000,
"""
    proposals = """proposal_id,from_account,to_account,currency,amount,value_date,proposed_by,approved_by
P1,A1,A2,EUR,90000,2026-11-24,agent,cm1
P2,A1,A2,EUR,90000,2026-11-24,agent,cm1
P3,A3,A2,EUR,10000,2026-11-24,agent,cm1
P4,A1,A4,EUR,5000,2026-11-24,agent,cm1
P5,A1,A2,EUR,260000,2026-11-24,agent,
"""
    policy = {"as_of": "2026-11-24", "max_statement_age_days": 1, "hard_cap_per_transfer": {"EUR": 500000},
              "second_approver_above": {"EUR": 250000}, "allowed_intercompany_routes": [],
              "max_share_per_bank_pct": 100,
              "ai_units_estimate": {"agent_tier": "advanced", "runs_per_day": 2, "actions_per_run": 10,
                                    "working_days_per_month": 21}}
    with tempfile.TemporaryDirectory() as t:
        p1, p2, p3 = (os.path.join(t, n) for n in ("pos.csv", "prop.csv", "pol.json"))
        open(p1, "w").write(positions)
        open(p2, "w").write(proposals)
        json.dump(policy, open(p3, "w"))
        with open(p3) as fh:
            pol = json.load(fh)
        results, acc_rows, conc = check(load_csv(p1), load_csv(p2), pol)
    v = {r["proposal_id"]: (r["verdict"], r["issues"]) for r in results}
    assert v["P1"] == ("READY", ""), v["P1"]
    assert v["P2"] == ("BLOCK", "DUPLICATE"), v["P2"]
    assert v["P3"][0] == "BLOCK" and "STALE_BANK_STATEMENT" in v["P3"][1] and "ROUTE_NOT_ALLOWED" in v["P3"][1], v["P3"]
    assert v["P4"][0] == "BLOCK" and "CURRENCY_MISMATCH" in v["P4"][1], v["P4"]
    assert v["P5"][0] == "BLOCK" and "SOURCE_BELOW_MINIMUM" in v["P5"][1] and "NOT_APPROVED" in v["P5"][1], v["P5"]
    a = {r["bank_account_id"]: r for r in acc_rows}
    assert a["A1"]["projected_after_ready_and_pending"] == "310,000.00", a["A1"]
    assert a["A2"]["projected_after_ready_and_pending"] == "55,000.00", a["A2"]
    assert "IDLE_CASH_ABOVE_MAXIMUM" in a["A1"]["notes"]
    assert ai_units(pol).startswith("AI Units: 420 agent actions/month x 0.05 (advanced) = 21.00 AI Units/month")
    print("self-test OK")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        sys.exit(self_test())
    out = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        args = args[:i] + args[i + 2:]
    if len(args) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(run(*args, out_path=out))
