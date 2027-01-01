"""Rebuild the feedback ablation table from the two saved result files.

    python3 analysis/sre_feedback_table.py
"""
import json
from math import sqrt
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "external/sre/feedback_ablation"
for name in ("full_pass_at_k_glm-5p2.json", "ablation_pass_at_k_deepseek-v4-pro.json"):
    data = json.loads((D / name).read_text())
    print(f"\n{data['model']}: {data['n_jobs']} episodes, pass means reward >= {data['threshold']}")
    for cond, v in data["by_condition"].items():
        o = v["overall"]
        n, k, z = o["n"], o["passes"], 1.96
        p = k / n
        mid = (p + z * z / (2 * n)) / (1 + z * z / n)
        half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
        assert abs(p - o["pass@1"]) < 1e-3
        print(f"  {cond:16s} {k:3d}/{n}  {p:.3f}  [{mid - half:.2f}, {mid + half:.2f}]")
