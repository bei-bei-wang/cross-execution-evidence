"""Draw the figure for this study from the CSV files in tables/.

    pip install matplotlib
    python3 studies/004-retry-feedback/make_figure.py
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


def fig_feedback():
    rows = read("tables/feedback_ablation_episodes.csv")
    conds = ["one attempt", "best of several", "realistic retry", "REx, answer hidden", "REx, answer shown"]
    fig, ax = plt.subplots(figsize=(9, 4.4), layout="constrained")
    for m, mark, off in (("glm-5p2", "o", .14), ("deepseek-v4-pro", "s", -.14)):
        for i, c in enumerate(conds):
            g = defaultdict(list)
            for r in rows:
                if r["model"] == m and r["condition"] == c:
                    g[r["incident"]].append(int(r["passed"]))
            mean = lambda xs: 100 * sum(xs) / len(xs)
            v, (lo, hi) = mean([x for xs in g.values() for x in xs]), cluster_ci(g, mean)
            print(f"feedback {m:16s} {c:20s} {v:5.1f} [{lo:.1f}, {hi:.1f}]")
            col = FOCUS if c == "REx, answer shown" else MUTED
            ax.errorbar(v, 5 - i + off, xerr=[[v - lo], [hi - v]], fmt=mark, color=col, ms=9, capsize=4,
                        mfc=col if mark == "o" else "white", mew=2)
    for m, mark, mfc in (("glm-5p2, 42 incidents", "o", MUTED), ("deepseek-v4-pro, 30 incidents", "s", "white")):
        ax.plot([], [], mark, color=MUTED, mfc=mfc, mew=2, ms=9, label=m)
    ax.set_yticks(range(5, 0, -1), ["One attempt", "Best of several", "Realistic retry",
                                   "REx search, answer hidden", "REx search, answer shown"])
    ax.set(xlim=(0, 102), ylim=(.5, 5.5), xlabel="Episodes that pass, % (bars: 95% interval over incidents)")
    ax.grid(axis="x", color="#E3E3E3")
    ax.set_axisbelow(True)
    fig.legend(loc="outside lower center", ncols=2)
    fig.savefig(ROOT / "figures/sre_feedback_ablation.png")
    return fig


if __name__ == "__main__":
    fig_feedback()
