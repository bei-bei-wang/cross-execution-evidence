"""Draw the three result figures from the CSV files in results/.

    pip install matplotlib
    python3 analysis/make_figures.py
"""
import csv
import random
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1] / "results"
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


def fig_relay():
    rows = {r["rule"]: r for r in read("tables/relay/015_cross_execution.csv")}
    order = ["original agent, no change", "ticket closure", "clean labels", "second execution",
             "confirm if more than one call is left", "always confirm"]
    names = ["Agent unchanged", "Learned: ticket closure", "Learned: clean labels",
             "Learned: second execution", "Rule: confirm if calls remain", "Rule: always confirm"]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True, layout="constrained")
    for ax, key, title in zip(axes, ("fresh_correct", "eight_call_correct"),
                              ("Mixed time limits", "Eight calls for every task")):
        for i, (o, name) in enumerate(zip(order, names)):
            y, v = len(order) - i, rows[o][key]
            c = FOCUS if o == "second execution" else MUTED
            if not v:
                ax.text(655, y, "not reported", va="center", color="#6B6B6B", fontsize=12)
                continue
            v = float(v)
            ax.plot(v, y, "D" if name.startswith("Rule") else "o", color=c, ms=10)
            ax.text(v - 11, y, f"{v:.0f}", va="center", ha="right", color=c) if v > 700 else \
                ax.text(v + 11, y, f"{v:.0f}", va="center", color=c)
        ax.set(xlim=(640, 1030), ylim=(.5, 6.5), title=title,
               xlabel="Correct completions of 1,024")
        ax.grid(axis="x", color="#E3E3E3")
        ax.set_axisbelow(True)
    axes[0].set_yticks(range(6, 0, -1), names)
    fig.savefig(ROOT / "figures/relay_cross_execution.png")
    return fig


def fig_feedback():
    rows = read("tables/sre/feedback_ablation_episodes.csv")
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


def fig_second_run():
    groups = defaultdict(list)
    for r in read("tables/sre/diagnosis_runs.csv"):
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
    fig_relay()
    fig_feedback()
    fig_second_run()
