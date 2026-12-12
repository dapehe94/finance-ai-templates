#!/usr/bin/env python3
"""
Monthly access review for AI agents in Sage Intacct (Sage Copilot, Marketplace agents).

Agents Finance template (MIT-0). Not affiliated with Sage.
Explained in: https://agentsfinance.io/entries/guide-sage-copilot-sage-50-intacct-x3-finance-2026/

Why
  Sage's 2026 R4 release notes say a Marketplace agent gets its own role, and that it can only
  do what BOTH that agent role AND the user who calls it are allowed to do. They also say that
  when the agent's developer updates the agent's permissions and Sage approves the change, the
  update overwrites the agent role in your company, including your own edits, and that if you
  assign an agent role directly to a user, that user inherits future agent updates.
  This script turns those rules into a repeatable monthly check, from CSV files you prepare
  from your role and user exports (it never connects to Sage Intacct):

  1. Effective access = agent role permissions AND the union of the caller's user roles,
     per agent, user and object.
  2. WRITE_ON_SENSITIVE (HIGH): the agent could add, edit, delete, approve, post or pay on an
     object your policy calls sensitive (vendors, bank details, payments, journal entries...).
  3. ROLE_DRIFT (HIGH): the agent role now grants a permission that was not in last month's
     baseline (for example after a developer update).
  4. AGENT_ROLE_ON_USER (MEDIUM): an agent role is assigned directly to a person.
  5. SOD_VIA_AGENT (MEDIUM): through the agent, one user covers both sides of a
     segregation-of-duties pair from your policy (e.g. edit vendors AND pay bills).
  6. DISABLED_BUT_REACHABLE (MEDIUM): the agent is marked disabled but a user role still includes it.
  7. UNUSED_GRANT (LOW): the agent role grants something no authorised caller has. It cannot be
     used today, but it will be the day someone's role grows: trim it.

Usage
  python3 sage_agent_access_review.py roles.csv assignments.csv agents.csv policy.json \
      [--baseline baseline.csv] [--out findings.csv]
  python3 sage_agent_access_review.py --self-test
Exit code: 0 = no HIGH or MEDIUM finding; 1 = review needed.
Standard library only (Python 3.9+).
"""
import csv
import json
import sys
from collections import defaultdict

SEVERITY_ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return [{k.strip(): (v or "").strip() for k, v in row.items()} for row in csv.DictReader(fh)]


def perms(text):
    return {p.strip().lower() for p in text.replace(";", "|").split("|") if p.strip()}


def role_table(rows):
    """role -> object -> set(permissions)"""
    table = defaultdict(lambda: defaultdict(set))
    for r in rows:
        table[r["role"]][r["object"]] |= perms(r["permissions"])
    return table


def review(roles_rows, assignments, agents, policy, baseline_rows=None):
    roles = role_table(roles_rows)
    baseline = role_table(baseline_rows) if baseline_rows else None
    write_verbs = {v.lower() for v in policy.get("write_permissions", ["add", "edit", "delete", "approve", "post", "pay"])}
    sensitive = set(policy.get("sensitive_objects", []))
    sod_pairs = policy.get("sod_pairs", [])

    user_roles = defaultdict(set)
    for a in assignments:
        user_roles[a["user"]].add(a["role"])
    agent_roles = {a["agent_role"] for a in agents}

    findings = []

    def add(sev, code, agent, user, obj, detail):
        findings.append({"severity": sev, "code": code, "agent": agent, "user": user, "object": obj, "detail": detail})

    # Agent roles assigned directly to people
    for user, rs in sorted(user_roles.items()):
        for r in sorted(rs & agent_roles):
            add("MEDIUM", "AGENT_ROLE_ON_USER", r, user, "",
                "Agent role assigned to a person: they inherit any future permissions the agent's developer adds.")

    effective_rows = []
    for ag in agents:
        name, arole = ag["agent"], ag["agent_role"]
        enabled = ag.get("enabled", "yes").lower() in ("yes", "y", "true", "1")
        callers_roles = {r for r in (ag.get("user_roles_with_access", "").split("|")) if r.strip()}
        callers = sorted(u for u, rs in user_roles.items() if rs & callers_roles)
        granted = roles.get(arole, {})

        if not enabled and callers:
            add("MEDIUM", "DISABLED_BUT_REACHABLE", name, "|".join(callers), "",
                "Agent marked disabled in your register but still included in user roles.")

        # Drift against last month's baseline
        if baseline is not None:
            before = baseline.get(arole, {})
            for obj in sorted(granted):
                new = granted[obj] - before.get(obj, set())
                if new:
                    add("HIGH", "ROLE_DRIFT", name, "", obj,
                        f"Agent role gained {'|'.join(sorted(new))} since the baseline. Was it a developer update?")

        used = defaultdict(set)
        for user in callers:
            uperm = defaultdict(set)
            for r in user_roles[user]:
                if r in agent_roles:
                    continue  # judge the person's own access, not the agent role itself
                for obj, ps in roles.get(r, {}).items():
                    uperm[obj] |= ps
            eff = {obj: granted[obj] & uperm.get(obj, set()) for obj in granted}
            eff = {o: p for o, p in eff.items() if p}
            for obj, ps in sorted(eff.items()):
                used[obj] |= ps
                effective_rows.append({"agent": name, "user": user, "object": obj, "effective": "|".join(sorted(ps))})
                w = ps & write_verbs
                if w and obj in sensitive:
                    add("HIGH", "WRITE_ON_SENSITIVE", name, user, obj,
                        f"Through the agent this user could {'|'.join(sorted(w))} on a sensitive object.")
            for pair in sod_pairs:
                (o1, p1), (o2, p2) = pair["a"], pair["b"]
                if p1.lower() in eff.get(o1, set()) and p2.lower() in eff.get(o2, set()):
                    add("MEDIUM", "SOD_VIA_AGENT", name, user, f"{o1} + {o2}",
                        f"Agent + user cover both sides of '{pair['name']}'.")
        for obj, ps in sorted(granted.items()):
            unused = ps - used.get(obj, set())
            if unused:
                add("LOW", "UNUSED_GRANT", name, "", obj,
                    f"Agent role grants {'|'.join(sorted(unused))} that no authorised caller has. Trim it.")

    findings.sort(key=lambda f: (SEVERITY_ORDER[f["severity"]], f["agent"], f["user"], f["object"], f["code"]))
    return findings, effective_rows


def report(findings, effective_rows):
    counts = defaultdict(int)
    for f in findings:
        counts[f["severity"]] += 1
    lines = ["Sage Intacct agent access review (Agents Finance template)", ""]
    lines.append(f"Effective access rows (agent x user x object): {len(effective_rows)}")
    lines.append(f"Findings: HIGH {counts['HIGH']} · MEDIUM {counts['MEDIUM']} · LOW {counts['LOW']}")
    lines.append("")
    for f in findings:
        who = f" user={f['user']}" if f["user"] else ""
        obj = f" object={f['object']}" if f["object"] else ""
        lines.append(f"[{f['severity']}] {f['code']} agent={f['agent']}{who}{obj}: {f['detail']}")
    return "\n".join(lines)


def write_out(path, findings):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["severity", "code", "agent", "user", "object", "detail"])
        w.writeheader()
        w.writerows(findings)


def self_test():
    roles = [
        {"role": "AP Clerk", "object": "AP Bill", "permissions": "List|View|Add|Edit"},
        {"role": "AP Clerk", "object": "Vendor", "permissions": "List|View|Edit"},
        {"role": "Controller", "object": "AP Bill", "permissions": "List|View"},
        {"role": "Controller", "object": "AP Payment", "permissions": "List|View|Pay"},
        {"role": "Controller", "object": "Journal entry", "permissions": "List|View|Add"},
        {"role": "AGENT Vendor Insights", "object": "AP Bill", "permissions": "List|View"},
        {"role": "AGENT Vendor Insights", "object": "Vendor", "permissions": "List|View|Edit"},
        {"role": "AGENT Vendor Insights", "object": "AP Payment", "permissions": "List|View|Pay"},
    ]
    assignments = [
        {"user": "ana", "role": "AP Clerk"},
        {"user": "ben", "role": "Controller"},
        {"user": "ben", "role": "AP Clerk"},
        {"user": "cris", "role": "AGENT Vendor Insights"},
    ]
    agents = [{"agent": "Vendor Insights", "agent_role": "AGENT Vendor Insights", "enabled": "yes",
               "user_roles_with_access": "AP Clerk|Controller"}]
    policy = {"sensitive_objects": ["Vendor", "AP Payment", "Journal entry"],
              "sod_pairs": [{"name": "edit vendor and pay", "a": ["Vendor", "edit"], "b": ["AP Payment", "pay"]}]}
    baseline = [r for r in roles if not (r["role"].startswith("AGENT") and r["object"] == "AP Payment")]
    baseline.append({"role": "AGENT Vendor Insights", "object": "AP Payment", "permissions": "List|View"})
    findings, eff = review(roles, assignments, agents, policy, baseline)
    codes = sorted((f["severity"], f["code"], f["user"]) for f in findings)
    assert ("HIGH", "ROLE_DRIFT", "") in codes, codes
    assert ("HIGH", "WRITE_ON_SENSITIVE", "ana") in codes, codes          # ana: Vendor edit
    assert ("HIGH", "WRITE_ON_SENSITIVE", "ben") in codes, codes          # ben: Vendor edit / pay
    assert ("MEDIUM", "SOD_VIA_AGENT", "ben") in codes, codes
    assert ("MEDIUM", "AGENT_ROLE_ON_USER", "cris") in codes, codes
    assert not any(c[1] == "SOD_VIA_AGENT" and c[2] == "ana" for c in codes), codes
    assert not any(f["code"] == "UNUSED_GRANT" for f in findings), codes
    # cris only holds the agent role: no effective access is computed from it
    assert all(r["user"] != "cris" for r in eff), eff
    print("self-test OK:", len(findings), "findings,", len(eff), "effective rows")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    args, opts, i = [], {}, 0
    while i < len(argv):
        if argv[i] in ("--baseline", "--out"):
            opts[argv[i]] = argv[i + 1]
            i += 2
        else:
            args.append(argv[i])
            i += 1
    if len(args) != 4:
        print(__doc__)
        return 2
    roles, assignments, agents = (load_csv(p) for p in args[:3])
    with open(args[3], encoding="utf-8") as fh:
        policy = json.load(fh)
    baseline = load_csv(opts["--baseline"]) if "--baseline" in opts else None
    findings, eff = review(roles, assignments, agents, policy, baseline)
    print(report(findings, eff))
    if "--out" in opts:
        write_out(opts["--out"], findings)
    return 1 if any(f["severity"] in ("HIGH", "MEDIUM") for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
