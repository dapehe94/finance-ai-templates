#!/usr/bin/env python3
# SPDX-License-Identifier: MIT-0
# payment_batch_guard.py: Agents Finance template (MIT-0), November 2026.
# Pre-payment check for a batch that an AI agent (or a person) proposes to pay.
# It never pays anything: it reads CSV files, applies a JSON policy and tells you,
# row by row, whether a payment can go, needs N approvals, or must be blocked.
# Standard library only. Run:  python3 payment_batch_guard.py --selftest
#   python3 payment_batch_guard.py payments.csv vendors.csv paid_history.csv policy.json [--out flags.csv] [--today YYYY-MM-DD]
import csv, json, re, sys, uuid
from datetime import date, timedelta
from collections import defaultdict

# ---------- Format checks (no network, no bank lookups) ----------

def mod10(digits: str) -> int:
    total, weight = 0, 2
    for ch in reversed(digits):
        p = int(ch) * weight
        total += p // 10 + p % 10
        weight = 1 if weight == 2 else 2
    return (10 - total % 10) % 10

def mod11_boleto(digits: str) -> int:
    total, weight = 0, 2
    for ch in reversed(digits):
        total += int(ch) * weight
        weight = 2 if weight == 9 else weight + 1
    dv = 11 - total % 11
    return 1 if dv in (0, 10, 11) else dv

OLD_BASE = date(1997, 10, 7)     # factor 1000 = 2000-07-03 in the first cycle
NEW_BASE = date(2025, 2, 22)     # FEBRABAN reset: factor 1000 again from 22/02/2025

def factor_to_date(factor: int, near: date):
    if factor == 0:
        return None              # no due date encoded
    cands = [OLD_BASE + timedelta(days=factor)]
    if factor >= 1000:
        cands.append(NEW_BASE + timedelta(days=factor - 1000))
    return min(cands, key=lambda d: abs((d - near).days))

def parse_boleto(line: str, near: date):
    """Bank boleto 'linha digitavel' (47 digits). Returns dict or raises ValueError."""
    d = re.sub(r"\D", "", line or "")
    if len(d) == 48 and d.startswith("8"):
        raise ValueError("48-digit utility/tax slip: not validated by this script, check it by hand")
    if len(d) != 47:
        raise ValueError(f"expected 47 digits, got {len(d)}")
    f1, f2, f3, gdv, f5 = d[0:10], d[10:21], d[21:32], d[32], d[33:47]
    for name, field in (("field 1", f1), ("field 2", f2), ("field 3", f3)):
        if mod10(field[:-1]) != int(field[-1]):
            raise ValueError(f"check digit of {name} is wrong (typo or tampered line)")
    free = f1[4:9] + f2[:10] + f3[:10]
    barcode = f1[0:4] + gdv + f5 + free
    if mod11_boleto(barcode[:4] + barcode[5:]) != int(gdv):
        raise ValueError("general check digit is wrong (typo or tampered line)")
    factor, cents = int(f5[:4]), int(f5[4:])
    return {"bank": f1[0:3], "amount": cents / 100, "due": factor_to_date(factor, near), "barcode": barcode}

def make_boleto_line(bank: str, amount: float, due: date, free: str) -> str:
    """Builds a valid fictitious line, for tests only."""
    assert len(bank) == 3 and len(free) == 25
    factor = 1000 + (due - NEW_BASE).days
    f5 = f"{factor:04d}{round(amount * 100):010d}"
    core = bank + "9" + f5 + free
    gdv = str(mod11_boleto(core))
    f1 = bank + "9" + free[:5]; f2 = free[5:15]; f3 = free[15:25]
    return f"{f1}{mod10(f1)}{f2}{mod10(f2)}{f3}{mod10(f3)}{gdv}{f5}"

def _cnpj_dv(base: str) -> str:
    vals = [ord(c) - 48 for c in base]           # digits and, since July 2026, A-Z (alphanumeric CNPJ)
    out = ""
    for weights in ([5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2], [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]):
        s = sum(v * w for v, w in zip(vals, weights))
        dv = 11 - s % 11
        dv = 0 if dv >= 10 else dv
        out += str(dv); vals.append(dv)
    return out

def valid_cnpj(x: str) -> bool:
    x = re.sub(r"[.\-/\s]", "", x.upper())
    if not re.fullmatch(r"[0-9A-Z]{12}[0-9]{2}", x) or len(set(x)) == 1:
        return False
    return _cnpj_dv(x[:12]) == x[12:]

def valid_cpf(x: str) -> bool:
    d = re.sub(r"\D", "", x)
    if len(d) != 11 or len(set(d)) == 1:
        return False
    n = [int(c) for c in d]
    d1 = sum(n[i] * (10 - i) for i in range(9)) * 10 % 11 % 10
    d2 = sum(n[i] * (11 - i) for i in range(10)) * 10 % 11 % 10
    return n[9] == d1 and n[10] == d2

def pix_key_kind(key: str):
    k = (key or "").strip()
    if re.fullmatch(r"\+55\d{10,11}", k): return "phone"
    if re.fullmatch(r"[^@\s]{1,64}@[^@\s]+\.[^@\s]+", k) and len(k) <= 77: return "email"
    try:
        if str(uuid.UUID(k)) == k.lower(): return "random"
    except ValueError:
        pass
    if re.fullmatch(r"\d{11}", k): return "cpf" if valid_cpf(k) else None
    if re.fullmatch(r"[0-9A-Za-z]{12}\d{2}", k): return "cnpj" if valid_cnpj(k) else None
    return None

IBAN_LEN = {"ES": 24, "PT": 25, "DE": 22, "FR": 27, "IT": 27, "NL": 18, "BE": 16, "IE": 22, "GB": 22, "BR": 29}

def valid_iban(x: str) -> bool:
    s = re.sub(r"\s", "", (x or "").upper())
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{10,30}", s):
        return False
    if s[:2] in IBAN_LEN and len(s) != IBAN_LEN[s[:2]]:
        return False
    num = "".join(str(int(c, 36)) for c in s[4:] + s[:4])
    return int(num) % 97 == 1

def norm(x): return re.sub(r"[\s.\-/]", "", (x or "").strip().lower())

# ---------- Policy engine ----------

def required_approvals(amount, policy):
    for band in policy["approval_bands"]:
        if band["up_to"] is None or amount <= band["up_to"]:
            return band["approvals"]
    return policy["approval_bands"][-1]["approvals"]

def check_batch(payments, vendors, history, policy, today):
    flags, decisions = [], []
    vmap = {v["vendor_id"]: v for v in vendors}
    paid_keys = {(h["vendor_id"], h["invoice_no"].strip().lower()) for h in history}
    paid_lines = {re.sub(r"\D", "", h.get("boleto_line", "")) for h in history if h.get("boleto_line")}
    seen_inv, seen_lines = set(), set()
    per_vendor_auto = defaultdict(list)
    auto_total, auto_count = 0.0, 0
    tol = policy.get("amount_tolerance", 0.01)
    cooldown = policy.get("bank_change_cooldown_days", 15)
    auto = policy.get("auto_pay", {})
    phase = policy.get("phase", 1)

    for p in payments:
        pid, fl = p["payment_id"], []
        def add(sev, code, msg): fl.append((sev, code, msg))
        amount = float(p["pay_amount"]); inv_amount = float(p["invoice_amount"])
        v = vmap.get(p["vendor_id"])
        method = p["method"].strip().lower()
        if v is None:
            add("high", "UNKNOWN_VENDOR", "vendor not in the master file")
            v = {}
        if amount <= 0:
            add("high", "BAD_AMOUNT", "amount must be positive")
        if amount - inv_amount > tol:
            add("high", "PAY_MORE_THAN_INVOICE", f"pays {amount:.2f}, invoice is {inv_amount:.2f}")
        key = (p["vendor_id"], p["invoice_no"].strip().lower())
        if key in paid_keys:
            add("high", "ALREADY_PAID", f"invoice {p['invoice_no']} is in the paid history")
        if key in seen_inv:
            add("high", "DUPLICATE_IN_BATCH", f"invoice {p['invoice_no']} appears twice in this batch")
        seen_inv.add(key)

        if method == "boleto":
            try:
                b = parse_boleto(p.get("boleto_line", ""), today)
                digits = re.sub(r"\D", "", p["boleto_line"])
                if digits in paid_lines: add("high", "BOLETO_ALREADY_PAID", "same boleto line is in the paid history")
                if digits in seen_lines: add("high", "BOLETO_DUPLICATE_IN_BATCH", "same boleto line twice in this batch")
                seen_lines.add(digits)
                if b["amount"] and abs(b["amount"] - amount) > tol:
                    add("high", "BOLETO_AMOUNT_MISMATCH", f"line encodes {b['amount']:.2f}, batch pays {amount:.2f}")
                if b["due"] and b["due"] < today:
                    add("medium", "BOLETO_OVERDUE", f"due {b['due']} (interest/fine may apply; re-issue?)")
                if v.get("boleto_banks") and b["bank"] not in v["boleto_banks"].split(";"):
                    add("medium", "BOLETO_NEW_BANK", f"issuer bank {b['bank']} not seen before for this vendor")
            except ValueError as e:
                add("high", "BOLETO_INVALID", str(e))
        elif method == "pix":
            kind = pix_key_kind(p.get("pix_key", ""))
            if kind is None:
                add("high", "PIX_KEY_INVALID", "Pix key is not a valid CPF, CNPJ, email, +55 phone or random key")
            elif v and norm(p["pix_key"]) != norm(v.get("pix_key")):
                add("high", "PIX_KEY_NOT_IN_MASTER", "Pix key differs from the vendor master: call the vendor on a known number")
            if kind in ("cpf", "cnpj") and v.get("tax_id") and norm(p["pix_key"]) != norm(v["tax_id"]):
                add("medium", "PIX_TAX_ID_MISMATCH", "Pix key is a tax ID that is not the vendor's")
        elif method == "iban":
            if not valid_iban(p.get("iban", "")):
                add("high", "IBAN_INVALID", "IBAN fails length or mod-97 check")
            elif v and norm(p["iban"]) != norm(v.get("iban")):
                add("high", "IBAN_NOT_IN_MASTER", "IBAN differs from the vendor master: call the vendor on a known number")
        else:
            add("high", "METHOD_NOT_ALLOWED", f"method '{method}' is not handled by this policy")

        changed = v.get("bank_details_changed_on")
        if changed:
            days = (today - date.fromisoformat(changed)).days
            if days < cooldown:
                add("high", "RECENT_BANK_CHANGE", f"vendor bank details changed {days} days ago (cool-down {cooldown})")

        approvers = [a.strip() for a in p.get("approved_by", "").split(";") if a.strip()]
        if policy.get("sod", True) and p.get("requested_by", "").strip() in approvers:
            add("high", "SOD_SELF_APPROVAL", "requester also appears as approver")
            approvers = [a for a in approvers if a != p["requested_by"].strip()]
        need = required_approvals(amount, policy)

        highs = [f for f in fl if f[0] == "high"]
        if highs:
            decision = "BLOCK"
        else:
            can_auto = (
                phase >= 2 and not fl
                and amount <= auto.get("max_amount", 0)
                and method in auto.get("methods", [])
                and (not auto.get("vendor_allowlist_only", True) or v.get("allowlisted", "").lower() == "yes")
            )
            if can_auto and auto_total + amount <= auto.get("max_daily_total", 0) and auto_count < auto.get("max_items_per_day", 0):
                decision = "AUTO_OK"; auto_total += amount; auto_count += 1
                per_vendor_auto[p["vendor_id"]].append(amount)
            else:
                if can_auto:
                    add("medium", "DAILY_AUTO_CAP", "would exceed the agent's daily auto-pay cap")
                need = max(need, 1)
                decision = "READY" if len(set(approvers)) >= need else "NEEDS_APPROVAL"
        decisions.append({"payment_id": pid, "vendor_id": p["vendor_id"], "amount": f"{amount:.2f}", "method": method,
                          "approvals_needed": 0 if decision == "AUTO_OK" else need, "approvals_have": len(set(approvers)),
                          "decision": decision})
        flags += [{"payment_id": pid, "severity": s, "code": c, "detail": m} for s, c, m in fl]

    # possible split payments: several auto-paid items to one vendor that add up past the limit
    for vid, amounts in per_vendor_auto.items():
        if len(amounts) > 1 and sum(amounts) > auto.get("max_amount", 0):
            flags.append({"payment_id": "*", "severity": "medium", "code": "POSSIBLE_SPLIT",
                          "detail": f"vendor {vid}: {len(amounts)} auto payments totalling {sum(amounts):.2f} > single limit"})
    return decisions, flags

# ---------- I/O ----------

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))

def write_report(decisions, flags, out):
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["payment_id", "severity", "code", "detail"])
        w.writeheader(); w.writerows(flags)
    dec_out = out.replace(".csv", "") + ".decisions.csv"
    with open(dec_out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(decisions[0].keys()))
        w.writeheader(); w.writerows(decisions)
    return dec_out

def summary(decisions, flags):
    c = defaultdict(int)
    for d in decisions: c[d["decision"]] += 1
    highs = sum(1 for f in flags if f["severity"] == "high")
    return f"{len(decisions)} payments: " + ", ".join(f"{k} {c[k]}" for k in ("AUTO_OK", "READY", "NEEDS_APPROVAL", "BLOCK")) + \
           f" | {len(flags)} flags ({highs} high)"

# ---------- Self-test with fictitious data ----------

def selftest():
    today = date(2026, 11, 17)
    assert valid_cpf("52998224725") and not valid_cpf("52998224724")
    assert valid_cnpj("11222333000181") and not valid_cnpj("11222333000182")
    assert valid_cnpj("12ABC34501DE35")                        # SERPRO's published alphanumeric example
    assert valid_iban("ES9121000418450200051332") and not valid_iban("ES9121000418450200051333")
    line = make_boleto_line("341", 1530.75, date(2026, 11, 25), "1234567890123456789012345")
    b = parse_boleto(line, today)
    assert b["amount"] == 1530.75 and b["due"] == date(2026, 11, 25) and b["bank"] == "341"
    bad = line[:20] + str((int(line[20]) + 1) % 10) + line[21:]
    try: parse_boleto(bad, today); raise AssertionError("tampered line accepted")
    except ValueError: pass
    payments, vendors, history, policy = sample_data(today)
    decisions, flags = check_batch(payments, vendors, history, policy, today)
    got = {d["payment_id"]: d["decision"] for d in decisions}
    expected = {"P01": "AUTO_OK", "P02": "AUTO_OK", "P03": "READY", "P04": "NEEDS_APPROVAL", "P05": "BLOCK",
                "P06": "BLOCK", "P07": "BLOCK", "P08": "BLOCK", "P09": "BLOCK", "P10": "BLOCK"}
    assert got == expected, got
    print("selftest OK:", summary(decisions, flags))

def sample_data(today):
    l1 = make_boleto_line("341", 1530.75, today + timedelta(days=8), "1234567890123456789012345")
    l2 = make_boleto_line("237", 980.00, today + timedelta(days=3), "9876543210987654321098765")
    l_paid = make_boleto_line("001", 4200.00, today - timedelta(days=20), "5555500000111112222233333")
    vendors = [
        {"vendor_id": "V100", "name": "Papelaria Exemplo Ltda", "tax_id": "11222333000181", "pix_key": "11222333000181", "iban": "", "bank_details_changed_on": "2025-06-01", "allowlisted": "yes", "boleto_banks": "341"},
        {"vendor_id": "V200", "name": "Transportes Ficticios SA", "tax_id": "12ABC34501DE35", "pix_key": "financeiro@transportes-ficticios.example", "iban": "", "bank_details_changed_on": "2024-01-10", "allowlisted": "yes", "boleto_banks": "237"},
        {"vendor_id": "V300", "name": "Consultoria Modelo Ltda", "tax_id": "52998224725", "pix_key": "+5511987654321", "iban": "", "bank_details_changed_on": "2026-11-10", "allowlisted": "no", "boleto_banks": ""},
        {"vendor_id": "V400", "name": "Proveedor Ejemplo SL", "tax_id": "B00000000", "pix_key": "", "iban": "ES9121000418450200051332", "bank_details_changed_on": "2023-03-01", "allowlisted": "no", "boleto_banks": ""},
    ]
    history = [{"vendor_id": "V200", "invoice_no": "NF-881", "amount": "4200.00", "boleto_line": l_paid, "paid_on": str(today - timedelta(days=21))}]
    P = lambda **k: {"payment_id": "", "vendor_id": "", "invoice_no": "", "invoice_amount": "0", "pay_amount": "0", "method": "",
                     "pix_key": "", "boleto_line": "", "iban": "", "requested_by": "agent", "approved_by": "", "agent_note": "", **k}
    payments = [
        P(payment_id="P01", vendor_id="V100", invoice_no="NF-1001", invoice_amount="1530.75", pay_amount="1530.75", method="boleto", boleto_line=l1, agent_note="boleto: no card benefit"),
        P(payment_id="P02", vendor_id="V200", invoice_no="NF-2002", invoice_amount="980.00", pay_amount="980.00", method="boleto", boleto_line=l2),
        P(payment_id="P03", vendor_id="V400", invoice_no="F-2026-311", invoice_amount="7400.00", pay_amount="7400.00", method="iban", iban="ES91 2100 0418 4502 0005 1332", approved_by="controller;cfo"),
        P(payment_id="P04", vendor_id="V400", invoice_no="F-2026-340", invoice_amount="62000.00", pay_amount="62000.00", method="iban", iban="ES9121000418450200051332", approved_by="controller"),
        P(payment_id="P05", vendor_id="V300", invoice_no="NFS-77", invoice_amount="3500.00", pay_amount="3500.00", method="pix", pix_key="+5511987654321", approved_by="controller"),
        P(payment_id="P06", vendor_id="V200", invoice_no="NF-2010", invoice_amount="1200.00", pay_amount="1200.00", method="pix", pix_key="pagamentos@transportes-ficticios.example"),
        P(payment_id="P07", vendor_id="V200", invoice_no="NF-881", invoice_amount="4200.00", pay_amount="4200.00", method="boleto", boleto_line=l_paid, approved_by="controller"),
        P(payment_id="P08", vendor_id="V100", invoice_no="NF-1002", invoice_amount="1000.00", pay_amount="1100.00", method="pix", pix_key="11222333000181", approved_by="controller"),
        P(payment_id="P09", vendor_id="V100", invoice_no="NF-1003", invoice_amount="640.00", pay_amount="640.00", method="boleto", boleto_line=l1[:-1] + "9", approved_by="ap-clerk"),
        P(payment_id="P10", vendor_id="V400", invoice_no="F-2026-355", invoice_amount="900.00", pay_amount="900.00", method="iban", iban="ES9121000418450200051332", requested_by="ap-clerk", approved_by="ap-clerk"),
    ]
    policy = json.loads(POLICY_EXAMPLE)
    return payments, vendors, history, policy

POLICY_EXAMPLE = """{
  "phase": 2,
  "currency": "BRL",
  "amount_tolerance": 0.01,
  "bank_change_cooldown_days": 15,
  "sod": true,
  "approval_bands": [
    {"up_to": 5000, "approvals": 1},
    {"up_to": 50000, "approvals": 2},
    {"up_to": null, "approvals": 3}
  ],
  "auto_pay": {
    "max_amount": 2000,
    "methods": ["boleto", "pix"],
    "vendor_allowlist_only": true,
    "max_daily_total": 10000,
    "max_items_per_day": 20
  }
}"""

def write_examples(folder="."):
    today = date(2026, 11, 17)
    payments, vendors, history, policy = sample_data(today)
    for name, rows in (("payments.example.csv", payments), ("vendors.example.csv", vendors), ("paid_history.example.csv", history)):
        with open(f"{folder}/{name}", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(f"{folder}/policy.example.json", "w", encoding="utf-8") as fh:
        fh.write(POLICY_EXAMPLE + "\n")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        selftest(); sys.exit(0)
    if a[:1] == ["--write-examples"]:
        write_examples(a[1] if len(a) > 1 else "."); sys.exit(0)
    if len(a) < 4:
        print(__doc__ or "usage: payment_batch_guard.py payments.csv vendors.csv paid_history.csv policy.json [--out flags.csv] [--today YYYY-MM-DD]"); sys.exit(2)
    out = a[a.index("--out") + 1] if "--out" in a else "flags.csv"
    today = date.fromisoformat(a[a.index("--today") + 1]) if "--today" in a else date.today()
    with open(a[3], encoding="utf-8") as fh: policy = json.load(fh)
    decisions, flags = check_batch(read_csv(a[0]), read_csv(a[1]), read_csv(a[2]), policy, today)
    dec_out = write_report(decisions, flags, out)
    print(summary(decisions, flags)); print(f"wrote {out} and {dec_out}")
    sys.exit(1 if any(d["decision"] == "BLOCK" for d in decisions) else 0)
