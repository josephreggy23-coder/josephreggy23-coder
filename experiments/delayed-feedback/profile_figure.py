"""Reproduce the README plate from the credited specimen photo and project tables."""
import csv
from collections import Counter
from statistics import mean

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import TwoSlopeNorm
from sweep import HERE, START, simulate

ASSETS = HERE.parents[1] / "assets"


def main():
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.linewidth": .8})
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.1))
    fig.subplots_adjust(left=.10, right=.96, top=.93, bottom=.11,
                        hspace=.68, wspace=.36)
    photo, fish, trace, heat = axes.flat
    photo.imshow(plt.imread(ASSETS / "csiro-larval-zebrafish.jpg"))
    photo.axis("off")

    with (ASSETS / "tbi_dose_ordering_state_index.csv").open() as source:
        records = list(csv.DictReader(source))
    for i, group in enumerate(("sham", "tbi_low", "tbi_moderate", "tbi_high")):
        values = [float(r["mean_state_index"]) for r in records if r["group"] == group]
        for level, count in Counter(values).items():
            offsets = (np.arange(count) - (count - 1) / 2) * .016
            fish.scatter(i + offsets, [level] * count, s=8, c=".62", linewidths=0)
        fish.hlines(mean(values), i-.31, i+.31, color="black", lw=2)
    fish.set(xticks=range(4), xticklabels=["Sham", "Low", "Moderate", "High"],
             xlabel="Injury group", ylabel="Mean state index", yticks=[0, 1, 2],
             ylim=(-.13, 2.15))
    for delay, style in ((0, "-"), (15, "--")):
        states, _, _ = simulate(.04, delay)
        trace.plot([s.real for s in states], style, color="black", lw=1.4,
                   label=f"{delay}-step delay")
    trace.axvline(START, color=".55", lw=.8)
    trace.set(xlabel="Model step", ylabel="Oscillator state", xlim=(0, 160),
              xticks=[0, 40, 80, 120, 160])
    trace.legend(frameon=False, fontsize=9, loc="upper left")
    with (HERE / "sweep.csv").open() as source:
        rows = list(csv.DictReader(source))
    gains = sorted({float(r["gain"]) for r in rows})
    delays = sorted({int(r["delay_steps"]) for r in rows})
    power = {(int(r["delay_steps"]), float(r["gain"])): float(r["relative_power"]) for r in rows}
    matrix = np.log2([[power[d, g] for g in gains] for d in delays])
    img = heat.pcolormesh(gains, delays, matrix, shading="nearest",
                          norm=TwoSlopeNorm(0, -3.2, 3.2), cmap="RdBu_r")
    heat.set(xlabel="Feedback gain", ylabel="Delay (steps)", yticks=delays,
             xticks=[0, .01, .02, .03, .04])
    bar = fig.colorbar(img, ax=heat, pad=.04, ticks=[-3, 0, 3])
    bar.ax.set_yticklabels(["⅛×", "1×", "8×"])
    bar.set_label("Relative power")
    for ax, letter, title in zip(axes.flat, "ABCD", (
            "Larval zebrafish", "Latent state after injury",
            "Simulated feedback response", "Gain and measurement delay")):
        ax.set_title(title, fontsize=11, loc="left", pad=9)
        ax.text(-.16, 1.06, letter, transform=ax.transAxes, fontweight="bold", fontsize=15)
    fig.savefig(ASSETS / "research-figure.png", dpi=210, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
