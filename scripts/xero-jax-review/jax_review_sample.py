#!/usr/bin/env python3
"""
jax_review_sample.py - pick which Xero JAX auto-reconciled lines a person must check.

Agents Finance template (MIT-0). Not published or endorsed by Xero.
Input: a review log CSV with one row per reconciled bank line, which you fill from
Accounting > Bank accounts > Reconcile > Review reconciled (or map the columns of any
export you have in policy.json -> "columns"). Standard library only, Python 3.9+.

Usage:
  python3 jax_review_sample.py review-log.csv --policy policy.json [--out review-sample.csv]

Exit code 0 = nothing blocks the lock date, 1 = must-check lines are still unchecked
on or before planned_lock_date, 2 = input error.
"""
import argparse, csv, json, random, sys
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation

JAX_METHODS = {"rule", "match", "memory", "prediction"}
DEFAULT_COLUMNS = {
    "date": "date", "bank_account": "bank_account", "description": "description",
    "amount": "amount", "method": "method", "doc_ref": "doc_ref", "contact": "contact",
    "account_code": "account_code", "tax_rate": "tax_rate", "files": "files",
    "checked": "checked", "checked_by": "checked_by",
}


def die(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(2)


def load_rows(path, cols):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [v for k, v in cols.items() if k in ("date", "amount", "method") and v not in (reader.fieldnames or [])]
        if missing:
            die(f"missing required column(s) {missing}; map them in policy.json -> columns")
        rows = []
        for n, raw in enumerate(reader, start=2):
            r = {k: (raw.get(v) or "").strip() for k, v in cols.items()}
            try:
                r["_amount"] = Decimal(r["amount"].replace(",", ""))
                r["_date"] = date.fromisoformat(r["date"])
            except (InvalidOperation, ValueError):
                die(f"line {n}: date must be YYYY-MM-DD and amount a number")
            r["_method"] = r["method"].lower()
            r["_checked"] = r["checked"].lower() in ("y", "yes", "true", "1", "x")
            r["_line"] = n
            rows.append(r)
        return rows


def reasons_for(r, p):
    out = []
    amt = abs(r["_amount"])
    m = r["_method"]
    code = r["account_code"]
    if m == "prediction":
        out.append("MUST: Prediction (based on other Xero users, not your history)")
    if m == "match" and r["doc_ref"] and amt >= Decimal(str(p["match_review_amount"])):
        out.append("MUST: Match applied a payment to " + r["doc_ref"] + " - confirm it is the right invoice/bill")
    if amt >= Decimal(str(p["high_value_amount"])):
        out.append(f"MUST: amount {amt} >= high_value_amount")
    if m in ("memory", "prediction") and code in p.get("sensitive_accounts", []):
        out.append(f"MUST: {m} coded to sensitive account {code}")
    allowed = p.get("allowed_tax_by_account", {}).get(code)
    if allowed is not None and r["tax_rate"] not in allowed:
        out.append(f"MUST: tax rate '{r['tax_rate']}' not allowed for account {code}")
    if m in JAX_METHODS and not r["contact"]:
        out.append("CHECK: no contact on a JAX line")
    try:
        files = int(r["files"] or 0)
    except ValueError:
        files = 0
    if files == 0 and amt >= Decimal(str(p["receipt_required_amount"])) and r["_amount"] < 0:
        out.append("CHECK: spend line with no file attached")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("log")
    ap.add_argument("--policy", required=True)
    ap.add_argument("--out", default="review-sample.csv")
    a = ap.parse_args()
    with open(a.policy, encoding="utf-8") as fh:
        p = json.load(fh)
    cols = {**DEFAULT_COLUMNS, **p.get("columns", {})}
    rows = load_rows(a.log, cols)
    if not rows:
        die("the log has no rows")
    lock = date.fromisoformat(p["planned_lock_date"]) if p.get("planned_lock_date") else None

    picked, rest = [], []
    for r in rows:
        r["_reasons"] = reasons_for(r, p) if r["_method"] in JAX_METHODS else []
        if r["_method"] in JAX_METHODS:
            (picked if r["_reasons"] else rest).append(r)
    rng = random.Random(p.get("seed", 2026))
    k = min(len(rest), max(int(p.get("min_random", 0)), round(len(rest) * float(p["random_rate"]))))
    for r in rng.sample(rest, k):
        r["_reasons"] = ["SAMPLE: random check of a Rule/Memory/Match line"]
        picked.append(r)
    picked.sort(key=lambda r: (not any(x.startswith("MUST") for x in r["_reasons"]), r["_date"], r["_line"]))

    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["log_line", "date", "bank_account", "method", "amount", "contact", "account_code",
                    "tax_rate", "doc_ref", "checked", "reasons"])
        for r in picked:
            w.writerow([r["_line"], r["date"], r["bank_account"], r["method"], r["amount"], r["contact"],
                        r["account_code"], r["tax_rate"], r["doc_ref"], "yes" if r["_checked"] else "no",
                        " | ".join(r["_reasons"])])

    by_method = Counter(r["method"].capitalize() or "?" for r in rows)
    jax = sum(1 for r in rows if r["_method"] in JAX_METHODS)
    print(f"Lines in log: {len(rows)} | reconciled by JAX: {jax} | manual: {by_method.get('Manual', 0)}")
    print("By method: " + ", ".join(f"{m} {c}" for m, c in sorted(by_method.items())))
    must = [r for r in picked if any(x.startswith("MUST") for x in r["_reasons"])]
    print(f"To review: {len(picked)} ({len(must)} must-check, {len(picked) - len(must)} other) -> {a.out}")
    blocking = [r for r in must if not r["_checked"] and lock and r["_date"] <= lock]
    if lock:
        if blocking:
            print(f"DO NOT LOCK {lock}: {len(blocking)} must-check line(s) on or before that date are unchecked "
                  "(after the lock date you cannot use Remove & Redo on them without removing the lock).")
        else:
            print(f"OK to set the lock date {lock}: no unchecked must-check lines on or before it.")
    print("Sign-off: reviewed by ________  date ________  period ________")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
