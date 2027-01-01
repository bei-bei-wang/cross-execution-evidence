"""Draw the figure for this study from the CSV files in tables/.

    pip install matplotlib
    python3 studies/005-second-run-check/make_figure.py
"""
import csv
import random
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
FOCUS, MUTED = "#B5470F", "#5F6B7A"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 13, "axes.labelsize": 13, "axes.titlesize": 14,
    "xtick.labelsize": 12, "ytick.labelsize": 13, "legend.fontsize": 12,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left",
    "legend.frameon": False, "savefig.dpi": 200, "savefig.bbox": "tight",
})


def read(path):
    with open(ROOT / path, newline="") as f:
        return list(csv.DictReader(f))


def cluster_ci(groups, stat, n=5000, seed=0):
    """95% interval from resampling whole incidents."""
    rng, keys = random.Random(seed), sorted(groups)
    vals = []
    for _ in range(n):
        v = stat([x for k in rng.choices(keys, k=len(keys)) for x in groups[k]])
        if v is not None:
            vals.append(v)
    vals.sort()
    return vals[int(.025 * len(vals))], vals[int(.975 * len(vals)) - 1]


def fig_second_run():
    groups = defaultdict(list)
    for r in read("tables/diagnosis_runs.csv"):
        groups[r["model"], r["incident_id"]].append(r)
    pairs = defaultdict(list)
    for (_, inc), g in groups.items():
        if len(g) == 2:
            for a, b in (g, g[::-1]):
                pairs[inc].append((a["category_correct"] == "1", a["stated_category"] != b["stated_category"]))

    def rate(right):
        def f(xs):
            s = [d for ok, d in xs if ok == right]
            return 100 * sum(s) / len(s) if s else None
        return f
    fig, ax = plt.subplots(figsize=(9, 2.9), layout="constrained")
    everything = [x for xs in pairs.values() for x in xs]
    for y, right, name, c in ((2, False, "Wrong runs caught", FOCUS), (1, True, "Right runs flagged by mistake", MUTED)):
        v, (lo, hi) = rate(right)(everything), cluster_ci(pairs, rate(right))
        print(f"second run {name}: {v:.1f} [{lo:.1f}, {hi:.1f}]")
        ax.errorbar(v, y, xerr=[[v - lo], [hi - v]], fmt="o", color=c, ms=10, capsize=5)
        ax.text(hi + 2, y, f"{v:.0f}%", va="center", color=c)
    ax.set_yticks([2, 1], ["Wrong runs caught (of 81)", "Right runs flagged\nby mistake (of 115)"])
    ax.set(xlim=(0, 100), ylim=(.5, 2.5), xlabel="Flagged because the second run disagrees, %\n(bars: 95% interval over incidents)")
    ax.grid(axis="x", color="#E3E3E3")
    ax.set_axisbelow(True)
    fig.savefig(ROOT / "figures/sre_second_run.png")
    return fig


if __name__ == "__main__":
    fig_second_run()
