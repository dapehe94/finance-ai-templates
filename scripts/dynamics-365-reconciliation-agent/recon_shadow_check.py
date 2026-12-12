#!/usr/bin/env python3
"""recon_shadow_check.py - Agents Finance template (MIT-0).

Shadow check for a subledger-to-general-ledger reconciliation agent pilot
(for example the Account reconciliation agent in Dynamics 365 Finance).
It does two independent things with plain CSV exports:

1. Recomputes the exceptions itself from a subledger export and a general
   ledger export, using the same three issue types the D365 workspace shows:
   in_subledger_not_in_ledger, in_ledger_not_in_subledger and
   voucher_amount_mismatch (differences within the rounding tolerance are
   reported as rounding, not as exceptions).
2. Reviews the log of what the agent suggested and what a person finally did
   (accept without change, create journal entry, reverse, link transactions)
   against a small JSON policy: tolerance for "accept without change",
   second reviewer above materiality, comments, bulk groups, undone actions,
   and exceptions that nobody addressed.

It never connects to the ERP and never posts anything. Standard library only.

Usage:
  python3 recon_shadow_check.py --self-test
  python3 recon_shadow_check.py --subledger subledger.example.csv \
      --ledger ledger.example.csv --actions agent-actions.example.csv \
      --policy policy.example.json --out-dir out
Exit code: 0 = no high flags, 1 = at least one high flag, 2 = input error.

Column names are an Agents Finance convention, not a Microsoft export format:
map your own export to them (see README.md).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation

SUB_COLS = ["legal_entity", "area", "voucher", "main_account", "amount"]
GL_COLS = ["legal_entity", "area", "voucher", "main_account", "amount"]
ACT_COLS = ["legal_entity", "area", "voucher", "main_account", "issue_type",
            "difference", "suggested_action", "final_action", "actioned_by",
            "reviewed_by", "comment", "group_id", "undone"]

DEFAULT_POLICY = {
    "rounding_tolerance": "1.00",
    "accept_tolerance": "5.00",
    "materiality": "10000.00",
    "bulk_group_materiality": "25000.00",
}

ACTION_ALIASES = {
    "accept without change": "accept_without_change",
    "accepted without changes": "accept_without_change",
    "accept_without_change": "accept_without_change",
    "create journal entry": "create_journal_entry",
    "create adjusting journal entry": "create_journal_entry",
    "posted adjustment": "create_journal_entry",
    "create_journal_entry": "create_journal_entry",
    "reverse": "reverse",
    "reverse general ledger voucher": "reverse",
    "reversed transaction": "reverse",
    "link transactions": "link_transactions",
    "match exceptions": "link_transactions",
    "link_transactions": "link_transactions",
    "": "",
}
ISSUE_TYPES = ("in_subledger_not_in_ledger", "in_ledger_not_in_subledger",
               "voucher_amount_mismatch")


def dec(value: str, where: str) -> Decimal:
    try:
        return Decimal(str(value).strip().replace(",", "") or "0")
    except InvalidOperation:
        raise ValueError(f"not a number in {where}: {value!r}")


def norm_action(value: str) -> str:
    key = (value or "").strip().lower()
    if key not in ACTION_ALIASES:
        raise ValueError(f"unknown action: {value!r}")
    return ACTION_ALIASES[key]


def key_of(row: dict) -> tuple:
    return (row["legal_entity"].strip().upper(), row["area"].strip().upper(),
            row["voucher"].strip().upper(), row["main_account"].strip())


def read_csv(path: str, cols: list[str]) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    missing = [c for c in cols if rows and c not in rows[0]]
    if missing:
        raise ValueError(f"{path}: missing columns {missing}")
    return rows


def shadow_exceptions(sub_rows, gl_rows, policy):
    tol = Decimal(policy["rounding_tolerance"])
    sub, gl = defaultdict(Decimal), defaultdict(Decimal)
    for i, r in enumerate(sub_rows, 2):
        sub[key_of(r)] += dec(r["amount"], f"subledger line {i}")
    for i, r in enumerate(gl_rows, 2):
        gl[key_of(r)] += dec(r["amount"], f"ledger line {i}")
    out = []
    for k in sorted(set(sub) | set(gl)):
        s, g = sub.get(k), gl.get(k)
        if g is None:
            issue, diff = "in_subledger_not_in_ledger", s
        elif s is None:
            issue, diff = "in_ledger_not_in_subledger", -g
        else:
            diff = s - g
            if diff == 0:
                continue
            issue = "rounding" if abs(diff) <= tol else "voucher_amount_mismatch"
        out.append({"legal_entity": k[0], "area": k[1], "voucher": k[2],
                    "main_account": k[3],
                    "ledger_amount": "" if g is None else f"{g:.2f}",
                    "subledger_amount": "" if s is None else f"{s:.2f}",
                    "difference": f"{diff:.2f}", "issue_type": issue})
    return out


def review_actions(exceptions, act_rows, policy):
    acc_tol = Decimal(policy["accept_tolerance"])
    mat = Decimal(policy["materiality"])
    bulk_mat = Decimal(policy["bulk_group_materiality"])
    flags = []

    def flag(sev, code, row, msg):
        flags.append({"severity": sev, "code": code,
                      "legal_entity": row.get("legal_entity", ""),
                      "area": row.get("area", ""),
                      "voucher": row.get("voucher", ""),
                      "main_account": row.get("main_account", ""),
                      "message": msg})

    allk = {(e["legal_entity"], e["area"], e["voucher"], e["main_account"]): e
            for e in exceptions}
    real = {k: e for k, e in allk.items() if e["issue_type"] in ISSUE_TYPES}
    seen = set()
    groups = defaultdict(lambda: [Decimal(0), 0])
    agree = defaultdict(lambda: [0, 0])  # issue_type -> [agreed, total with suggestion]
    for i, r in enumerate(act_rows, 2):
        k = key_of(r)
        seen.add(k)
        diff = abs(dec(r["difference"], f"actions line {i}"))
        sug = norm_action(r["suggested_action"])
        fin = norm_action(r["final_action"])
        issue = r["issue_type"].strip().lower()
        undone = r["undone"].strip().lower() in ("yes", "y", "true", "1")
        if sug:
            agree[issue][1] += 1
            agree[issue][0] += int(sug == fin)
        if not fin:
            flag("medium", "open", r, "Exception still open in the log.")
            continue
        if fin == "accept_without_change" and diff > acc_tol:
            flag("high", "accept_over_tolerance", r,
                 f"Accepted without change with a difference of {diff:.2f} "
                 f"(policy allows {acc_tol:.2f}).")
        if fin in ("create_journal_entry", "reverse") and diff >= mat:
            rev = r["reviewed_by"].strip()
            if not rev or rev.lower() == r["actioned_by"].strip().lower():
                flag("high", "no_second_reviewer", r,
                     f"{fin} for {diff:.2f} without an independent reviewer "
                     f"(materiality {mat:.2f}).")
        if fin != "link_transactions" and not r["comment"].strip():
            flag("medium", "no_comment", r,
                 "No reason comment: the audit trail will not say why.")
        if sug and fin != sug:
            flag("info", "override", r,
                 f"Agent suggested {sug}, person chose {fin}.")
        if undone:
            flag("medium", "undone", r,
                 "Action was undone: check the reason and the final state.")
        if k not in allk:
            flag("info", "not_reproduced", r,
                 "Not in the shadow exceptions (timing, another account or "
                 "already fixed): confirm with the workspace.")
        gid = r["group_id"].strip()
        if gid:
            groups[gid][0] += diff
            groups[gid][1] += 1
    for gid, (total, n) in sorted(groups.items()):
        if total > bulk_mat:
            flag("medium", "bulk_group_over_materiality",
                 {"voucher": f"group {gid}"},
                 f"Bulk group of {n} exceptions totals {total:.2f} "
                 f"(policy {bulk_mat:.2f}): split it or get a second review.")
    for k, e in sorted(real.items()):
        if k not in seen:
            flag("medium", "unaddressed", e,
                 f"Shadow check finds {e['issue_type']} for {e['difference']} "
                 "but the action log has no row for it.")
    rates = {it: {"agreed": a, "with_suggestion": t,
                  "agreement_rate": round(a / t, 3) if t else None}
             for it, (a, t) in sorted(agree.items())}
    return flags, rates


def write_csv(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def run(sub_path, gl_path, act_path, policy_path, out_dir):
    policy = dict(DEFAULT_POLICY)
    if policy_path:
        with open(policy_path, encoding="utf-8") as fh:
            policy.update({k: str(v) for k, v in json.load(fh).items()
                           if k in DEFAULT_POLICY})
    exc = shadow_exceptions(read_csv(sub_path, SUB_COLS),
                            read_csv(gl_path, GL_COLS), policy)
    flags, rates = ([], {})
    if act_path:
        flags, rates = review_actions(exc, read_csv(act_path, ACT_COLS), policy)
    os.makedirs(out_dir, exist_ok=True)
    write_csv(os.path.join(out_dir, "shadow-exceptions.csv"), exc,
              ["legal_entity", "area", "voucher", "main_account",
               "ledger_amount", "subledger_amount", "difference", "issue_type"])
    write_csv(os.path.join(out_dir, "flags.csv"), flags,
              ["severity", "code", "legal_entity", "area", "voucher",
               "main_account", "message"])
    count = defaultdict(int)
    for e in exc:
        count[e["issue_type"]] += 1
    sev = defaultdict(int)
    for f in flags:
        sev[f["severity"]] += 1
    summary = {"policy": policy, "shadow_exceptions": dict(sorted(count.items())),
               "flags": dict(sorted(sev.items())), "agent_agreement": rates}
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps(summary, indent=2))
    for f in flags:
        if f["severity"] != "info":
            print(f"[{f['severity'].upper()}] {f['code']} {f['legal_entity']} "
                  f"{f['area']} {f['voucher']}: {f['message']}")
    return 1 if sev["high"] else 0


def self_test():
    pol = dict(DEFAULT_POLICY)
    sub = [
        {"legal_entity": "E1", "area": "AP", "voucher": "V1", "main_account": "200100", "amount": "-100.00"},
        {"legal_entity": "E1", "area": "AP", "voucher": "V2", "main_account": "200100", "amount": "-50.00"},
        {"legal_entity": "E1", "area": "AR", "voucher": "V3", "main_account": "130100", "amount": "20000.00"},
        {"legal_entity": "E1", "area": "AR", "voucher": "V4", "main_account": "130100", "amount": "10.40"},
    ]
    gl = [
        {"legal_entity": "E1", "area": "AP", "voucher": "V1", "main_account": "200100", "amount": "-100.00"},
        {"legal_entity": "E1", "area": "AR", "voucher": "V3", "main_account": "130100", "amount": "8000.00"},
        {"legal_entity": "E1", "area": "AR", "voucher": "V4", "main_account": "130100", "amount": "10.00"},
        {"legal_entity": "E1", "area": "BANK", "voucher": "V5", "main_account": "110100", "amount": "75.00"},
    ]
    exc = shadow_exceptions(sub, gl, pol)
    types = sorted(e["issue_type"] for e in exc)
    assert types == ["in_ledger_not_in_subledger", "in_subledger_not_in_ledger",
                     "rounding", "voucher_amount_mismatch"], types
    mism = [e for e in exc if e["issue_type"] == "voucher_amount_mismatch"][0]
    assert mism["difference"] == "12000.00", mism
    base = {"legal_entity": "E1", "main_account": "", "comment": "ok",
            "group_id": "", "undone": "no", "reviewed_by": ""}
    acts = [
        dict(base, area="AP", voucher="V2", main_account="200100", issue_type="in_subledger_not_in_ledger",
             difference="-50", suggested_action="Create journal entry", final_action="Accept without change",
             actioned_by="ana"),
        dict(base, area="AR", voucher="V3", main_account="130100", issue_type="voucher_amount_mismatch",
             difference="12000", suggested_action="Create journal entry", final_action="Create journal entry",
             actioned_by="ana", reviewed_by="ana"),
    ]
    flags, rates = review_actions(exc, acts, pol)
    codes = sorted(f["code"] for f in flags)
    assert codes == ["accept_over_tolerance", "no_second_reviewer", "override",
                     "unaddressed"], codes
    assert rates["voucher_amount_mismatch"]["agreement_rate"] == 1.0
    assert rates["in_subledger_not_in_ledger"]["agreement_rate"] == 0.0
    print("self-test OK: 4 shadow results, 4 flags (2 high)")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--subledger")
    p.add_argument("--ledger")
    p.add_argument("--actions")
    p.add_argument("--policy")
    p.add_argument("--out-dir", default="out")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args(argv)
    if a.self_test:
        return self_test()
    if not (a.subledger and a.ledger):
        p.error("--subledger and --ledger are required (or use --self-test)")
    try:
        return run(a.subledger, a.ledger, a.actions, a.policy, a.out_dir)
    except (ValueError, OSError) as exc:
        print(f"input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
