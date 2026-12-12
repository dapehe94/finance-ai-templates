#!/usr/bin/env python3
"""
Oracle Fusion AI Units estimator for finance agent pilots.

Agents Finance template (MIT-0) based on the "Fusion AI Units Actions Table"
in Oracle's Fusion Cloud Service Descriptions (v110526, effective 5 November 2026;
table effective 1 October 2026):
  https://www.oracle.com/contracts/docs/oracle-fusion-cloud-service-desc-1843611.pdf

Rule applied per action (as published by Oracle):
  AI Units = ceil((input tokens + output tokens) / 10,000) x Action Value Factor
The factor depends on the action type and on the LLM type selected for the agent.

This is a PLANNING tool. Oracle does not publish tokens per agent run: the token
figures in your workloads CSV are your own assumptions, to be replaced with the
numbers you see in AI Agent Studio > Usage and Value once a pilot runs.
Not affiliated with Oracle. Re-check the table before relying on it: Oracle may
change it with 30 days' notice.

Usage:
  python3 oracle_ai_units_estimator.py workloads.csv config.json [--out estimate.csv]
  python3 oracle_ai_units_estimator.py --self-test
Exit code: 0 = within the monthly allocation and no blocking issue, 1 = review needed.
Standard library only (Python 3.9+).
"""
import csv
import json
import math
import sys

# Table 1: Action Value Factors per Action Type (None = "n/a" in Oracle's table).
FACTORS = {
    "general":        {"basic": 0,    "byo": 3,  "balanced": 5,    "frontier": 20},
    "document":       {"basic": 10,   "byo": 10, "balanced": 20,   "frontier": 20},
    "transcribe":     {"basic": None, "byo": 2,  "balanced": 3,    "frontier": None},
    "narration":      {"basic": None, "byo": 5,  "balanced": 10,   "frontier": None},
    "fusion_claw":    {"basic": None, "byo": 10, "balanced": None, "frontier": 20},
}
ACTION_HELP = {
    "general": "answer questions, summarise, approve transactions, reasoning steps",
    "document": "slides, Word documents, multi-page PDF reports",
    "transcribe": "audio transcription",
    "narration": "narration, podcasts",
    "fusion_claw": "deep research, autonomous execution, planning",
}
REQUIRED = ["agent", "process", "action_type", "llm_type", "environment",
            "actions_per_run", "tokens_per_action", "runs_per_month"]


def units_per_action(tokens, factor):
    """Oracle's rule: round tokens up to the next 10,000 block, times the factor."""
    if tokens <= 0:
        return 0
    return math.ceil(tokens / 10000) * factor


def estimate(rows, cfg):
    out, issues = [], []
    total = 0
    by_env = {}
    for n, r in enumerate(rows, start=2):
        missing = [k for k in REQUIRED if not str(r.get(k, "")).strip()]
        if missing:
            issues.append(("HIGH", f"line {n}: missing {', '.join(missing)}"))
            continue
        act = r["action_type"].strip().lower()
        llm = r["llm_type"].strip().lower()
        if act not in FACTORS:
            issues.append(("HIGH", f"line {n} {r['agent']}: unknown action_type '{act}'"))
            continue
        if llm not in FACTORS[act]:
            issues.append(("HIGH", f"line {n} {r['agent']}: unknown llm_type '{llm}'"))
            continue
        factor = FACTORS[act][llm]
        if factor is None:
            issues.append(("HIGH", f"line {n} {r['agent']}: '{act}' is n/a on a {llm} LLM in Oracle's table; pick another model tier"))
            continue
        try:
            apr = int(r["actions_per_run"]); tpa = int(r["tokens_per_action"]); rpm = int(r["runs_per_month"])
        except ValueError:
            issues.append(("HIGH", f"line {n} {r['agent']}: actions_per_run, tokens_per_action and runs_per_month must be integers"))
            continue
        per_action = units_per_action(tpa, factor)
        monthly = per_action * apr * rpm
        total += monthly
        env = r["environment"].strip().lower()
        by_env[env] = by_env.get(env, 0) + monthly
        note = ""
        if llm == "byo":
            note = "BYO LLM: AI Units still decrement, and you also pay your model provider"
        elif llm == "frontier" and act == "general":
            note = "Frontier on general actions costs 4x Balanced; justify it"
        elif llm == "basic" and act == "general":
            note = "0 AI Units; Oracle recommends non-Basic models for planning, tool calling and high volumes"
        out.append({
            "agent": r["agent"], "process": r["process"], "action_type": act, "llm_type": llm,
            "environment": env, "factor": factor, "tokens_per_action": tpa,
            "units_per_action": per_action, "actions_per_run": apr, "runs_per_month": rpm,
            "units_per_month": monthly, "note": note,
        })

    allocation = int(cfg.get("production_environments", 1)) * int(cfg.get("monthly_allocation_per_prod_env", 30000))
    pooled_monthly = int(cfg.get("pooled_units_per_month", 0))
    price = float(cfg.get("list_price_usd_per_100k_units", 1000.0))
    over = max(0, total - allocation - pooled_monthly)
    summary = {
        "total_units_per_month": total,
        "non_pooled_allocation": allocation,
        "pooled_units_per_month": pooled_monthly,
        "units_over_allocation": over,
        "list_cost_usd_of_overage": round(over / 100000 * price, 2),
        "packs_of_100k_needed_per_year": math.ceil(over * 12 / 100000) if over else 0,
        "by_environment": by_env,
    }
    if total > allocation + pooled_monthly:
        issues.append(("HIGH", f"estimate {total:,} AI Units/month exceeds allocation {allocation + pooled_monthly:,}: plan a budget, auto-stop and a purchase decision before go-live"))
    elif allocation and total > 0.8 * (allocation + pooled_monthly):
        issues.append(("MEDIUM", f"estimate uses {total / (allocation + pooled_monthly):.0%} of the monthly allocation: set soft warnings at 50/80/95%"))
    nonprod = sum(v for k, v in by_env.items() if k != "production")
    if nonprod:
        issues.append(("MEDIUM", f"{nonprod:,} AI Units/month planned outside production: Oracle counts development and test usage too"))
    if not cfg.get("budget_owner"):
        issues.append(("MEDIUM", "no budget_owner in config: name who approves AI Unit budget changes"))
    return out, summary, issues


def write_csv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


def report(summary, issues):
    print(f"Total estimate: {summary['total_units_per_month']:,} AI Units per month")
    print(f"Non-pooled allocation: {summary['non_pooled_allocation']:,} | pooled per month: {summary['pooled_units_per_month']:,}")
    print(f"Over allocation: {summary['units_over_allocation']:,} AI Units (list price US${summary['list_cost_usd_of_overage']:,.2f} per month)")
    for env, v in sorted(summary["by_environment"].items()):
        print(f"  {env}: {v:,}")
    for level, msg in issues:
        print(f"[{level}] {msg}")


def self_test():
    assert units_per_action(1, 5) == 5
    assert units_per_action(10000, 5) == 5
    assert units_per_action(10001, 5) == 10
    assert units_per_action(25000, 20) == 60
    assert units_per_action(0, 20) == 0
    rows = [
        {"agent": "A", "process": "p", "action_type": "general", "llm_type": "basic", "environment": "production", "actions_per_run": "10", "tokens_per_action": "8000", "runs_per_month": "100"},
        {"agent": "B", "process": "p", "action_type": "general", "llm_type": "balanced", "environment": "production", "actions_per_run": "2", "tokens_per_action": "12000", "runs_per_month": "100"},
        {"agent": "C", "process": "p", "action_type": "fusion_claw", "llm_type": "balanced", "environment": "production", "actions_per_run": "1", "tokens_per_action": "1000", "runs_per_month": "1"},
        {"agent": "D", "process": "p", "action_type": "fusion_claw", "llm_type": "frontier", "environment": "test", "actions_per_run": "1", "tokens_per_action": "95000", "runs_per_month": "10"},
    ]
    out, s, issues = estimate(rows, {"production_environments": 1, "monthly_allocation_per_prod_env": 30000, "budget_owner": "x"})
    assert [o["units_per_month"] for o in out] == [0, 2000, 2000], out
    assert s["total_units_per_month"] == 4000
    assert any("n/a" in m for _, m in issues)
    assert any("outside production" in m for _, m in issues)
    print("self-test OK")


def main(argv):
    if "--self-test" in argv:
        self_test(); return 0
    if len(argv) < 3:
        print(__doc__); return 2
    with open(argv[1], newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(argv[2], encoding="utf-8") as f:
        cfg = json.load(f)
    out, summary, issues = estimate(rows, cfg)
    if "--out" in argv:
        write_csv(argv[argv.index("--out") + 1], out)
    report(summary, issues)
    return 1 if any(l == "HIGH" for l, _ in issues) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
