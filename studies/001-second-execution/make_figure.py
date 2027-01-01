"""Draw the figure for this study from the CSV files in tables/.

    pip install matplotlib
    python3 studies/001-second-execution/make_figure.py
"""
import csv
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


def fig_relay():
    rows = {r["rule"]: r for r in read("tables/015_cross_execution.csv")}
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


if __name__ == "__main__":
    fig_relay()
