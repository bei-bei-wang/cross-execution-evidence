"""Does a second run of the same incident expose a wrong diagnosis?

Exploratory, run after the rollouts were collected. Standard library only.
    python3 analysis/sre_second_execution.py
"""
import json
import re
from collections import defaultdict
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "external/sre/diagnosis_runs/hud_trajectories.jsonl"
CATEGORIES = ["resource_exhaustion", "bad_deploy", "dependency_failure", "network_fault",
              "config_error", "data_quality", "saturation", "node_failure", "healthy", "unknown"]


def stated(row):
    """Category the agent reported, parsed the same way as the original grader."""
    text = row["answer"].lower()
    m = re.search(r"root[_ ]cause[_ ]category[\s:*\-]+([a-z_]+)", text)
    if m:
        for c in CATEGORIES:
            if c in m.group(1):
                return c
    found = [c for c in CATEGORIES if c in text]
    return found[-1] if found else None


rows = [json.loads(line) for line in PATH.read_text().splitlines()]
for r in rows:
    r["cat"] = stated(r)
    r["ok"] = r["cat"] == r["true_category"]
    assert r["ok"] == (r["subscores"]["root_cause_category"] == 1), r["trace_id"]


def report(name, rs):
    groups = defaultdict(list)
    for r in rs:
        groups[r["model"], r["scenario_id"]].append(r)
    pairs = [g for g in groups.values() if len(g) == 2]
    right = [sum(r["ok"] for r in p) for p in pairs]
    ordered = [(a, b) for p in pairs for a, b in (p, p[::-1])]
    wrong_runs = [x for x in ordered if not x[0]["ok"]]
    right_runs = [x for x in ordered if x[0]["ok"]]
    differ = lambda xs: sum(a["cat"] != b["cat"] for a, b in xs)
    same_wrong = sum(n == 0 and p[0]["cat"] == p[1]["cat"] for n, p in zip(right, pairs))
    print(f"\n{name}: {len(rs)} runs, {sum(r['ok'] for r in rs)} correct categories")
    print(f"  pairs: {len(pairs)} | both right {right.count(2)}, one right {right.count(1)}, "
          f"both wrong {right.count(0)} (same wrong answer {same_wrong})")
    print(f"  wrong runs flagged by disagreement: {differ(wrong_runs)}/{len(wrong_runs)}")
    print(f"  right runs flagged by mistake:      {differ(right_runs)}/{len(right_runs)}")
    for cut in (1.0, 0.75):
        hi = [r for r in rs if r["subscores"]["evidence_keywords"] >= cut]
        print(f"  keyword score >= {cut}: {len(hi)} runs, {sum(not r['ok'] for r in hi)} wrong category")


report("all", rows)
report("real", [r for r in rows if r["source"] == "real"])
report("synthetic", [r for r in rows if r["source"] == "synthetic"])
print("\nruns with any remediation credit:", sum(r["subscores"]["remediation_tool"] > 0 for r in rows), "of", len(rows))
