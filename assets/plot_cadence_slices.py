"""Plot within-slice responses from CADENCE's published H1R summary table.

Reads h1r_slice_delta_auc.csv and writes cadence-slices.png, both beside this script.
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
pairs = defaultdict(dict)
with (HERE / "h1r_slice_delta_auc.csv").open() as table:
    for row in csv.DictReader(table):
        pairs[row["cohort"], row["slice_id"]][row["genotype"]] = float(row["mean_delta_auc"])

fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
fig.subplots_adjust(left=.13, right=.97, bottom=.18, top=.82, wspace=.22)
for ax, cohort, title, letter in zip(
        axes, ("ne_only_2023", "post_low_histamine_2025"),
        ("Norepinephrine", "After low histamine"), "AB"):
    paired = [v for (c, _), v in pairs.items() if c == cohort and v.keys() >= {"WT", "KO"}]
    for values in paired:
        ax.plot([0, 1], [values["WT"], values["KO"]], color=".45", lw=1, zorder=2)
        ax.scatter([0, 1], [values["WT"], values["KO"]], facecolors=["white", ".18"],
                   edgecolors=".18", linewidths=.8, s=22, zorder=3)
    ax.axhline(0, color=".8", lw=.8, zorder=1)
    ax.set(xlim=(-.32, 1.32), xticks=[0, 1], xticklabels=["Wild type", "H1R knockout"])
    ax.set_title(f"{title}  (n = {len(paired)})", fontsize=11, loc="left", pad=10)
    ax.text(-.14, 1.08, letter, transform=ax.transAxes, weight="bold", fontsize=12)
    ax.spines[["right", "top"]].set_visible(False)
    ax.tick_params(length=3, labelsize=9)
    print(cohort, len(paired), sum(v["KO"] > v["WT"] for v in paired))
axes[0].set_ylabel("Response ΔAUC", fontsize=10)
fig.savefig(HERE / "cadence-slices.png", dpi=200, facecolor="white")
