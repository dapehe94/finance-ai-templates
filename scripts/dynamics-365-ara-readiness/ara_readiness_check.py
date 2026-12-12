#!/usr/bin/env python3
"""ara_readiness_check.py - go/no-go check before switching on the
Account reconciliation agent in Dynamics 365 Finance.

Agents Finance template based on the Microsoft Learn pages on the agent,
its set-up guide, Agent management and the Account reconciliation workspace
(read on 30 November 2026). Not published or endorsed by Microsoft.
Licence: MIT-0. Python 3.9+, standard library only. Fictitious data only.

It reads two files you fill in by hand (nothing connects to your tenant):
  environment.json  facts an admin collects (versions, features, roles,
                    agent settings, credits, retention, sign-offs)
  uat-results.csv   the result of each user acceptance test (PASS/FAIL/NOT_RUN)
and prints GO, GO WITH CONDITIONS or NO-GO with the reasons.

Usage:
  python3 ara_readiness_check.py --self-test
  python3 ara_readiness_check.py --env environment.example.json \
      --uat uat-results.example.csv --out-dir out
Exit code: 0 = GO, 1 = GO WITH CONDITIONS, 2 = NO-GO, 3 = input error.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import tempfile

# Minimums documented by Microsoft Learn (checked 30 November 2026).
MIN_FINANCE = "10.0.46"
MIN_PACKAGES = {
    "copilot_for_finance_and_operations_apps": "1.0.3048.2",
    "copilot_in_dynamics_365_finance": "1.0.3049.1",
}
REQUIRED_FEATURES = [
    "Immersive Home",
    "Agent management",
    "(Production ready preview) Account reconciliation agent",
]
REQUIRED_DATAVERSE_ROLES = {
    "Finance and Operations basic user",
    "Account reconciliation agent role",
    "Environment maker",
}
REQUIRED_FINANCE_ROLES = {"Account reconciliation agent", "System user"}
POWERFUL_ROLES = {"system administrator", "security administrator",
                  "system customizer", "accounting manager"}
MODULES = {"Accounts payable", "Accounts receivable", "Tax", "Bank"}
DEFAULT_RETENTION_DAYS = 90

HIGH, MEDIUM, INFO = "HIGH", "MEDIUM", "INFO"


def vtuple(v):
    try:
        return tuple(int(p) for p in str(v).strip().split("."))
    except ValueError:
        raise ValueError(f"not a version number: {v!r}")


def parse_date(v, field):
    try:
        return dt.date.fromisoformat(str(v))
    except ValueError:
        raise ValueError(f"{field}: expected YYYY-MM-DD, got {v!r}")


def check_env(env):
    f = []  # (severity, id, message)

    def add(sev, cid, msg):
        f.append((sev, cid, msg))

    # 1. Versions and packages
    if vtuple(env["finance_version"]) < vtuple(MIN_FINANCE):
        add(HIGH, "VERSION", f"Finance {env['finance_version']} is below {MIN_FINANCE}.")
    for pkg, minimum in MIN_PACKAGES.items():
        have = env.get("packages", {}).get(pkg)
        if not have:
            add(HIGH, "PACKAGE", f"Package {pkg} not recorded.")
        elif vtuple(have) < vtuple(minimum):
            add(HIGH, "PACKAGE", f"{pkg} {have} is below {minimum}.")

    # 2. Features
    on = set(env.get("features_enabled", []))
    for feat in REQUIRED_FEATURES:
        if feat not in on:
            add(HIGH, "FEATURE", f"Feature not enabled: {feat}.")

    # 3. Copilot Studio agent, DLP, data residency, billing
    cs = env.get("copilot_studio", {})
    if not cs.get("agent_published"):
        add(HIGH, "PUBLISH", "Account reconciliation agent not published in Copilot Studio (check DLP policies).")
    if not cs.get("shared_with_org"):
        add(MEDIUM, "PUBLISH", "Agent not confirmed as shared with the organization.")
    region = env.get("move_data_across_regions", {})
    if region.get("enabled") and not region.get("approved_by"):
        add(HIGH, "REGION", "Move data across regions is on without a recorded data-protection approval.")
    if not region.get("enabled"):
        add(HIGH, "REGION", "Move data across regions is off: Microsoft says affected Copilot features may become unavailable.")
    billing = env.get("billing", {})
    if not billing.get("credits_assigned_to_environment"):
        add(HIGH, "BILLING", "No Copilot Studio credits assigned to this environment.")

    # 4. Agent identity and roles
    ident = env.get("agent_identity", {})
    if not ident.get("dedicated"):
        add(HIGH, "IDENTITY", "The agent runs under a person's or admin's account, not a dedicated identity.")
    dv = set(ident.get("dataverse_roles", []))
    fo = set(ident.get("finance_roles", []))
    for r in sorted(REQUIRED_DATAVERSE_ROLES - dv):
        add(HIGH, "ROLES", f"Missing Dataverse role: {r}.")
    for r in sorted(REQUIRED_FINANCE_ROLES - fo):
        add(HIGH, "ROLES", f"Missing Finance role: {r}.")
    for r in sorted((dv | fo)):
        if r.lower() in POWERFUL_ROLES:
            add(HIGH, "ROLES", f"Extra powerful role on the agent identity: {r}.")
        elif r not in REQUIRED_DATAVERSE_ROLES | REQUIRED_FINANCE_ROLES:
            add(MEDIUM, "ROLES", f"Role not in Microsoft's list, justify or remove: {r}.")

    # 5. Agent settings
    s = env.get("agent_settings", {})
    last_manual = parse_date(s["last_manually_reconciled_period_end"], "last_manually_reconciled_period_end")
    start = parse_date(s["start_date"], "start_date")
    if start <= last_manual:
        add(HIGH, "START", f"Start date {start} overlaps periods already reconciled by hand (up to {last_manual}).")
    mods = s.get("modules_in_priority_order", [])
    unknown = [m for m in mods if m not in MODULES]
    if unknown:
        add(MEDIUM, "SCOPE", f"Unknown module names: {', '.join(unknown)}.")
    if len(mods) > s.get("pilot_max_modules", 1):
        add(MEDIUM, "SCOPE", f"{len(mods)} modules in a pilot that allows {s.get('pilot_max_modules', 1)}.")
    if len(s.get("legal_entities", [])) > s.get("pilot_max_legal_entities", 1):
        add(MEDIUM, "SCOPE", "More legal entities than the pilot allows.")
    lim = s.get("exception_limit", {})
    if lim.get("type") not in ("daily", "monthly") or not lim.get("value"):
        add(HIGH, "LIMIT", "No daily or monthly exception limit set.")
    alerts = s.get("alerts", {})
    if not alerts.get("limit_alert"):
        add(MEDIUM, "ALERTS", "Limit alert (50/75/90 %) not enabled.")
    if not alerts.get("notify_if_run_skipped"):
        add(MEDIUM, "ALERTS", "'Notify if a run is skipped due to limit' not enabled.")
    if not s.get("settings_reviewed_by"):
        add(HIGH, "SIGNOFF", "Agent settings not reviewed and confirmed by a named controller.")

    # 6. Process automation
    pa = env.get("process_automation", {})
    if pa.get("polling_batch_status", "").lower() != "waiting":
        add(HIGH, "BATCH", f"Process automation polling system is '{pa.get('polling_batch_status')}', not Waiting.")
    if not pa.get("frequency_hours"):
        add(INFO, "BATCH", "Frequency not recorded (Microsoft's default is every six hours).")

    # 7. Credits estimate (rate per exception is an input: confirm it)
    c = env.get("credits", {})
    exc = c.get("expected_exceptions_per_month")
    rate = c.get("credits_per_exception")
    avail = c.get("credits_available_per_month")
    if exc is None:
        add(MEDIUM, "CREDITS", "Run the workspace without the agent first and record the monthly exception count.")
    elif rate is None:
        add(MEDIUM, "CREDITS", "Credits per exception not confirmed: use Microsoft's agent usage estimator.")
    else:
        need = exc * rate
        if avail is not None and need > avail:
            add(HIGH, "CREDITS", f"Estimated {need:g} credits/month exceed the {avail:g} available.")
        else:
            add(INFO, "CREDITS", f"Estimated {need:g} credits/month (rate {rate:g} per exception, source: {c.get('rate_source', 'not recorded')}).")
        if lim.get("type") == "monthly" and lim.get("value") and lim["value"] < exc:
            add(INFO, "LIMIT", f"Monthly limit {lim['value']} is below the {exc} expected exceptions: the agent will skip runs once it reaches the limit.")

    # 8. Evidence retention
    ret = env.get("activity_retention_days", DEFAULT_RETENTION_DAYS)
    need_days = env.get("evidence_retention_needed_days", 0)
    if need_days > ret and not env.get("activity_export_scheduled"):
        add(HIGH, "RETENTION", f"Agent activity is kept {ret} days but your close evidence needs {need_days}: export it or change the system job.")

    # 9. Rollback owner
    if not env.get("cancel_procedure_owner"):
        add(MEDIUM, "ROLLBACK", "Nobody owns the batch-job cancel procedure (delete the agent's batch jobs).")
    return f


def check_uat(rows):
    f = []
    for r in rows:
        tid = r.get("test_id", "?")
        res = (r.get("result") or "").strip().upper()
        must = (r.get("must_pass") or "").strip().lower() in ("yes", "y", "true", "1")
        if res not in ("PASS", "FAIL", "NOT_RUN"):
            raise ValueError(f"{tid}: result must be PASS, FAIL or NOT_RUN, got {r.get('result')!r}")
        if res == "FAIL":
            f.append((HIGH if must else MEDIUM, "UAT", f"{tid} failed: {r.get('note', '').strip()}"))
        elif res == "NOT_RUN" and must:
            f.append((HIGH, "UAT", f"{tid} is a must-pass test and was not run."))
        elif res == "NOT_RUN":
            f.append((INFO, "UAT", f"{tid} not run."))
    return f


def verdict(findings):
    if any(s == HIGH for s, _, _ in findings):
        return "NO-GO", 2
    if any(s == MEDIUM for s, _, _ in findings):
        return "GO WITH CONDITIONS", 1
    return "GO", 0


def run(env_path, uat_path, out_dir=None, quiet=False):
    with open(env_path, encoding="utf-8") as fh:
        env = json.load(fh)
    with open(uat_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    findings = check_env(env) + check_uat(rows)
    order = {HIGH: 0, MEDIUM: 1, INFO: 2}
    findings.sort(key=lambda x: order[x[0]])
    v, code = verdict(findings)
    lines = [f"# Readiness: {v}", "",
             f"Environment: {env.get('environment_name', '?')}  |  checked: {env.get('checked_on', '?')}",
             f"HIGH: {sum(1 for s,_,_ in findings if s == HIGH)}  MEDIUM: {sum(1 for s,_,_ in findings if s == MEDIUM)}  INFO: {sum(1 for s,_,_ in findings if s == INFO)}",
             ""] + [f"- [{s}] {cid}: {msg}" for s, cid, msg in findings]
    report = "\n".join(lines) + "\n"
    if not quiet:
        print(report)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "readiness-report.md"), "w", encoding="utf-8") as fh:
            fh.write(report)
        with open(os.path.join(out_dir, "findings.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["severity", "check", "message"])
            w.writerows(findings)
    return v, code, findings


GOOD_ENV = {
    "environment_name": "TEST-SANDBOX", "checked_on": "2026-11-30",
    "finance_version": "10.0.47",
    "packages": {"copilot_for_finance_and_operations_apps": "1.0.3048.2",
                 "copilot_in_dynamics_365_finance": "1.0.3050.0"},
    "features_enabled": REQUIRED_FEATURES,
    "copilot_studio": {"agent_published": True, "shared_with_org": True},
    "move_data_across_regions": {"enabled": True, "approved_by": "DPO"},
    "billing": {"credits_assigned_to_environment": True},
    "agent_identity": {"dedicated": True,
                       "dataverse_roles": sorted(REQUIRED_DATAVERSE_ROLES),
                       "finance_roles": sorted(REQUIRED_FINANCE_ROLES)},
    "agent_settings": {"last_manually_reconciled_period_end": "2026-10-31",
                       "start_date": "2026-11-01",
                       "modules_in_priority_order": ["Accounts payable"],
                       "legal_entities": ["EU01"],
                       "exception_limit": {"type": "monthly", "value": 500},
                       "alerts": {"limit_alert": True, "notify_if_run_skipped": True},
                       "settings_reviewed_by": "Controller"},
    "process_automation": {"polling_batch_status": "Waiting", "frequency_hours": 6},
    "credits": {"expected_exceptions_per_month": 200, "credits_per_exception": 2,
                "credits_available_per_month": 1000, "rate_source": "test"},
    "activity_retention_days": 90, "evidence_retention_needed_days": 60,
    "cancel_procedure_owner": "ERP admin",
}


def self_test():
    with tempfile.TemporaryDirectory() as d:
        e = os.path.join(d, "env.json")
        u = os.path.join(d, "uat.csv")
        with open(u, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["test_id", "must_pass", "result", "note"])
            w.writerow(["T01", "yes", "PASS", ""])
        with open(e, "w", encoding="utf-8") as fh:
            json.dump(GOOD_ENV, fh)
        v, code, _ = run(e, u, quiet=True)
        assert (v, code) == ("GO", 0), (v, code)
        bad = json.loads(json.dumps(GOOD_ENV))
        bad["agent_identity"]["finance_roles"].append("System administrator")
        bad["agent_settings"]["start_date"] = "2026-10-15"
        with open(e, "w", encoding="utf-8") as fh:
            json.dump(bad, fh)
        v, code, f = run(e, u, quiet=True)
        assert code == 2 and {c for _, c, _ in f} >= {"ROLES", "START"}, f
        cond = json.loads(json.dumps(GOOD_ENV))
        cond["agent_settings"]["alerts"]["notify_if_run_skipped"] = False
        with open(e, "w", encoding="utf-8") as fh:
            json.dump(cond, fh)
        v, code, _ = run(e, u, quiet=True)
        assert code == 1, v
        with open(u, "w", newline="", encoding="utf-8") as fh:
            fh.write("test_id,must_pass,result,note\nT01,yes,MAYBE,\n")
        try:
            run(e, u, quiet=True)
            raise AssertionError("bad result accepted")
        except ValueError:
            pass
    print("self-test OK (4 cases)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--env")
    ap.add_argument("--uat")
    ap.add_argument("--out-dir")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return 0
    if not (a.env and a.uat):
        ap.error("--env and --uat are required (or use --self-test)")
    try:
        _, code, _ = run(a.env, a.uat, a.out_dir)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 3
    return code


if __name__ == "__main__":
    sys.exit(main())
