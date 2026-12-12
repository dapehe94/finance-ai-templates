#!/usr/bin/env python3
"""
Entry gate for ChatGPT for Accounting drafts (invoice, bill and receipt entries).

Agents Finance template (MIT-0). Not affiliated with OpenAI or with any accounting software vendor.
Explained in: https://agentsfinance.io/entries/guide-chatgpt-for-accounting-plugins-ledger-write-access-2026/

What it does
  OpenAI's help article asks ChatGPT, for each invoice or receipt, for "the vendor, invoice number, amount,
  suggested account, and a reference to the original document", to flag missing information or uncertain
  coding, and warns: "If an entry's status is unclear, check the accounting app before trying again to
  avoid creating a duplicate." This script turns that advice into checks you run OUTSIDE ChatGPT, on the
  CSV of proposed entries, before anyone approves them in the accounting app:

   1. COMPANY_MISMATCH   the proposal is for a different company or client than the one you are working on
   2. MISSING_FIELD      counterparty, document number, date, account, amounts or source document missing
   3. ACCOUNT_UNKNOWN    the account is not in your chart of accounts export
   4. ACCOUNT_RESTRICTED the account is on your "people only" list (bank, tax settlement, payroll, equity...)
   5. CLOSED_PERIOD      the document date falls in a closed period
   6. TAX_RATE           the tax rate is not one your policy allows for that company
   7. ARITHMETIC         net x rate != tax, or net + tax != gross (beyond the tolerance)
   8. DUPLICATE_LEDGER   same counterparty + document number (+ amount) already in your ledger export
   9. DUPLICATE_BATCH    the same document appears twice in this batch (a retried run)
  10. STATUS_UNKNOWN     ChatGPT could not confirm whether the record was created: check the app first
  11. SELF_APPROVAL      approved by the preparer, by ChatGPT or by the connector's own user
  12. NEEDS_APPROVAL     gross above the policy threshold without a named second approver
  13. READ_ONLY_ROUTE    the proposal says it will be written through a connector that only reads
                         (it must be keyed in the app by a person: not an error, but not a one-click post)
  14. SCREEN_ROUTE       the proposal will be keyed through computer use (screen automation): a person checks
                         the record in the app afterwards
  15. FLAGGED            ChatGPT itself flagged the line as unclear

  Result per proposal: READY, NEEDS_APPROVAL, NEEDS_REVIEW or BLOCK.

It never connects to ChatGPT or to any ledger and never posts anything. Feed it CSV exports.

Usage
  python3 chatgpt_entry_gate.py proposals.csv chart.csv ledger.csv policy.json [--out result.csv]
  python3 chatgpt_entry_gate.py --self-test
Exit code: 0 = every proposal READY; 1 = something needs a person; 2 = input error.
Requires Python 3.9+ (standard library only).
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

REQUIRED = ["proposal_id", "company", "doc_type", "counterparty", "doc_number", "doc_date", "account",
            "net", "tax_rate", "tax", "gross", "source_ref"]
SEVERITY = {"BLOCK": 3, "NEEDS_APPROVAL": 2, "NEEDS_REVIEW": 1, "READY": 0}
BLOCKING = {"COMPANY_MISMATCH", "MISSING_FIELD", "ACCOUNT_UNKNOWN", "ACCOUNT_RESTRICTED", "CLOSED_PERIOD",
            "TAX_RATE", "ARITHMETIC", "DUPLICATE_LEDGER", "DUPLICATE_BATCH", "STATUS_UNKNOWN", "SELF_APPROVAL",
            "BAD_NUMBER", "BAD_DATE"}
REVIEW = {"READ_ONLY_ROUTE", "SCREEN_ROUTE", "FLAGGED"}


def dec(x: str) -> Decimal:
    return Decimal(str(x).strip().replace(" ", ""))


def norm(s: str) -> str:
    return " ".join(str(s or "").lower().split())


def read_csv(path_or_text: str, is_text: bool = False) -> list[dict]:
    f = io.StringIO(path_or_text) if is_text else open(path_or_text, newline="", encoding="utf-8-sig")
    with f:
        return [{k.strip(): (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(f)]


def check(proposals: list[dict], chart: list[dict], ledger: list[dict], policy: dict) -> list[dict]:
    tol = Decimal(str(policy.get("tolerance", "0.01")))
    threshold = Decimal(str(policy.get("approval_threshold", "0")))
    company = norm(policy["company"])
    closed_through = date.fromisoformat(policy["closed_through"])
    rates = {Decimal(str(r)) for r in policy.get("allowed_tax_rates", [])}
    restricted = {a.strip() for a in policy.get("restricted_accounts", [])}
    read_only = {norm(c) for c in policy.get("read_only_connectors", [])}
    screen = {norm(c) for c in policy.get("screen_routes", ["computer-use"])}
    bots = {norm(b) for b in policy.get("non_human_users", ["chatgpt"])}
    accounts = {r["account"].strip() for r in chart if r.get("account")}
    booked = {}
    for r in ledger:
        key = (norm(r.get("counterparty")), norm(r.get("doc_number")))
        booked.setdefault(key, []).append(r)
    seen = {}
    out = []
    for p in proposals:
        issues: list[tuple[str, str]] = []
        pid = p.get("proposal_id") or "?"
        missing = [k for k in REQUIRED if not p.get(k)]
        if missing:
            issues.append(("MISSING_FIELD", ", ".join(missing)))
        if p.get("company") and norm(p["company"]) != company:
            issues.append(("COMPANY_MISMATCH", f"{p['company']} is not {policy['company']}"))
        acc = p.get("account", "")
        if acc and acc not in accounts:
            issues.append(("ACCOUNT_UNKNOWN", acc))
        if acc in restricted:
            issues.append(("ACCOUNT_RESTRICTED", f"{acc} is posted by people only"))
        d = None
        if p.get("doc_date"):
            try:
                d = date.fromisoformat(p["doc_date"])
            except ValueError:
                issues.append(("BAD_DATE", p["doc_date"]))
        if d and d <= closed_through:
            issues.append(("CLOSED_PERIOD", f"{d} <= closed through {closed_through}"))
        net = tax = gross = rate = None
        try:
            if p.get("net"):
                net, tax, gross = dec(p["net"]), dec(p["tax"]), dec(p["gross"])
                rate = dec(p["tax_rate"])
        except (InvalidOperation, KeyError):
            issues.append(("BAD_NUMBER", "net, tax, gross or tax_rate is not a number"))
            net = None
        if net is not None:
            if rates and rate not in rates:
                issues.append(("TAX_RATE", f"{rate}% not allowed for {policy['company']}"))
            exp_tax = (net * rate / 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            if abs(exp_tax - tax) > tol:
                issues.append(("ARITHMETIC", f"tax {tax} vs net x rate {exp_tax}"))
            if abs(net + tax - gross) > tol:
                issues.append(("ARITHMETIC", f"net + tax {net + tax} vs gross {gross}"))
        key = (norm(p.get("counterparty")), norm(p.get("doc_number")))
        if key[0] and key[1]:
            for r in booked.get(key, []):
                same_amount = gross is None or not r.get("gross") or abs(dec(r["gross"]) - gross) <= tol
                note = "same amount" if same_amount else f"different amount {r.get('gross')}"
                issues.append(("DUPLICATE_LEDGER", f"already booked as {r.get('ledger_id', '?')} ({note})"))
            if key in seen:
                issues.append(("DUPLICATE_BATCH", f"same document as {seen[key]}"))
            else:
                seen[key] = pid
        if norm(p.get("status_in_app")) == "unknown":
            issues.append(("STATUS_UNKNOWN", "check the accounting app before retrying"))
        prep, appr = norm(p.get("prepared_by")), norm(p.get("approved_by"))
        if appr and (appr == prep or appr in bots):
            issues.append(("SELF_APPROVAL", f"approved by {p.get('approved_by')}"))
        if gross is not None and gross > threshold and (not appr or appr == prep or appr in bots):
            issues.append(("NEEDS_APPROVAL", f"gross {gross} above {threshold}: named second approver required"))
        if norm(p.get("write_route")) in read_only:
            issues.append(("READ_ONLY_ROUTE", f"{p.get('write_route')} only reads: a person keys it in the app"))
        if norm(p.get("write_route")) in screen:
            issues.append(("SCREEN_ROUTE", "keyed through computer use: check the record in the app"))
        if p.get("chatgpt_flag"):
            issues.append(("FLAGGED", p["chatgpt_flag"]))
        status = "READY"
        for code, _ in issues:
            s = "BLOCK" if code in BLOCKING else "NEEDS_APPROVAL" if code == "NEEDS_APPROVAL" else "NEEDS_REVIEW"
            if SEVERITY[s] > SEVERITY[status]:
                status = s
        out.append({"proposal_id": pid, "counterparty": p.get("counterparty", ""), "doc_number": p.get("doc_number", ""),
                    "gross": p.get("gross", ""), "status": status,
                    "issues": " | ".join(f"{c}: {m}" for c, m in issues)})
    return out


def report(rows: list[dict], policy: dict) -> str:
    lines = [f"ChatGPT entry gate - company {policy['company']}, closed through {policy['closed_through']}, "
             f"approval threshold {policy.get('approval_threshold')}", ""]
    for r in rows:
        lines.append(f"{r['proposal_id']:<8} {r['status']:<15} {r['counterparty']} {r['doc_number']} {r['gross']}")
        for i in filter(None, r["issues"].split(" | ")):
            lines.append(f"{'':<10}- {i}")
    counts = {s: sum(1 for r in rows if r["status"] == s) for s in SEVERITY}
    lines += ["", "Summary: " + ", ".join(f"{k} {v}" for k, v in counts.items())]
    return "\n".join(lines)


SELF_TEST = {
    "policy": {"company": "Acme SL", "closed_through": "2026-10-31", "approval_threshold": 2000,
               "allowed_tax_rates": [21, 10, 4, 0], "restricted_accounts": ["572000"],
               "read_only_connectors": ["xero"], "tolerance": "0.01"},
    "chart": "account,name\n600000,Purchases\n629000,Other services\n572000,Bank\n",
    "ledger": "ledger_id,counterparty,doc_number,gross\nL-1,Paper Co,F-10,121.00\n",
    "proposals": (
        "proposal_id,company,doc_type,counterparty,doc_number,doc_date,account,net,tax_rate,tax,gross,source_ref,"
        "prepared_by,approved_by,status_in_app,write_route,chatgpt_flag\n"
        "A,Acme SL,bill,Ink Ltd,7,2026-11-05,629000,100,21,21,121,mail-1,chatgpt,ana,created,quickbooks,\n"
        "B,Acme SL,bill,Paper Co,F-10,2026-11-05,600000,100,21,21,121,mail-2,chatgpt,ana,,quickbooks,\n"
        "C,Beta SL,bill,Ink Ltd,8,2026-10-30,572000,100,7,7,107,,chatgpt,chatgpt,unknown,xero,unclear VAT\n"
        "D,Acme SL,bill,Big Co,9,2026-11-06,600000,5000,21,1050,6050,mail-3,chatgpt,,,quickbooks,\n"
        "E,Acme SL,bill,Ink Ltd,7,2026-11-05,629000,100,21,21,121,mail-1,chatgpt,ana,,xero,\n"),
}


def self_test() -> int:
    t = SELF_TEST
    rows = check(read_csv(t["proposals"], True), read_csv(t["chart"], True), read_csv(t["ledger"], True), t["policy"])
    got = {r["proposal_id"]: r for r in rows}
    assert got["A"]["status"] == "READY", got["A"]
    assert got["B"]["status"] == "BLOCK" and "DUPLICATE_LEDGER" in got["B"]["issues"], got["B"]
    for code in ("COMPANY_MISMATCH", "MISSING_FIELD", "ACCOUNT_RESTRICTED", "CLOSED_PERIOD", "TAX_RATE",
                 "STATUS_UNKNOWN", "SELF_APPROVAL", "READ_ONLY_ROUTE", "FLAGGED"):
        assert code in got["C"]["issues"], (code, got["C"])
    assert got["D"]["status"] == "NEEDS_APPROVAL", got["D"]
    assert got["E"]["status"] == "BLOCK" and "DUPLICATE_BATCH" in got["E"]["issues"], got["E"]
    bad = dict(t["policy"])
    rows = check(read_csv(t["proposals"].replace(",100,21,21,121,mail-1,chatgpt,ana,created", ",100,21,20,121,mail-1,chatgpt,ana,created"), True),
                 read_csv(t["chart"], True), read_csv(t["ledger"], True), bad)
    assert "ARITHMETIC" in rows[0]["issues"], rows[0]
    print("self-test OK (5 proposals: READY, BLOCK duplicate in ledger, BLOCK x9 checks, NEEDS_APPROVAL, "
          "BLOCK duplicate in batch; arithmetic check)")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("proposals", nargs="?")
    ap.add_argument("chart", nargs="?")
    ap.add_argument("ledger", nargs="?")
    ap.add_argument("policy", nargs="?")
    ap.add_argument("--out", help="write the result as CSV")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not all([a.proposals, a.chart, a.ledger, a.policy]):
        ap.print_usage()
        return 2
    try:
        with open(a.policy, encoding="utf-8") as f:
            policy = json.load(f)
        rows = check(read_csv(a.proposals), read_csv(a.chart), read_csv(a.ledger), policy)
    except (OSError, KeyError, ValueError) as e:
        print(f"input error: {e}", file=sys.stderr)
        return 2
    print(report(rows, policy))
    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["proposal_id"])
            w.writeheader()
            w.writerows(rows)
    return 0 if all(r["status"] == "READY" for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
