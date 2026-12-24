"""Sweep delayed feedback in a synthetic two-state oscillator."""
import cmath
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
PERIOD = 40
DRIFT = cmath.rect(0.998, math.tau / PERIOD)
START = 40
STEPS = 160
DELAYS = (0, 5, 10, 15)


def simulate(gain, delay):
    """Return the states, mean squared state magnitude and mean squared command."""
    states = [1 + 0j]
    effort = 0.0
    for t in range(STEPS):
        command = -gain * states[t - delay].real if t >= START else 0.0
        states.append(DRIFT * states[-1] + command)
        effort += command ** 2
    power = sum(abs(state) ** 2 for state in states[START + 1:]) / (STEPS - START)
    return states, power, effort / (STEPS - START)


def main():
    _, baseline, _ = simulate(0, 0)
    fig, (trace, sweep) = plt.subplots(1, 2, figsize=(10, 3.9), layout="constrained")
    colors = ("#007466", "#497498", "#936510", "#a13c48")
    rows = []
    for delay, color in zip(DELAYS, colors):
        gains = [i / 1000 for i in range(41)]
        ratios = []
        for gain in gains:
            states, power, effort = simulate(gain, delay)
            ratios.append(power / baseline)
            rows.append((delay, gain, power / baseline, effort))
        sweep.plot(gains, ratios, color=color, label=f"{delay} steps", lw=2)
        if delay in (0, 15):
            states, _, _ = simulate(0.04, delay)
            trace.plot([s.real for s in states], color=color, lw=1.8, label=f"{delay}-step delay")
    trace.axvline(START, color="#555555", lw=1, ls=":")
    trace.set(title="Same gain, different delay", xlabel="Model step", ylabel="Observed state x", xlim=(0, STEPS))
    trace.legend(frameon=False, loc="upper left", fontsize=9)
    sweep.axhline(1, color="#555555", lw=1, ls=":")
    sweep.set(title="Feedback gain sweep", xlabel="Feedback gain", ylabel="Mean power / uncontrolled power", yscale="log")
    sweep.legend(frameon=False, fontsize=9, ncols=2)
    for ax in (trace, sweep):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.15)
        ax.title.set_ha("left")
        ax.title.set_x(0)
    fig.savefig(HERE / "feedback.png", dpi=160)
    plt.close(fig)
    with (HERE / "sweep.csv").open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(("delay_steps", "gain", "relative_power", "mean_squared_command"))
        writer.writerows(rows)


if __name__ == "__main__":
    main()
