"""Render the profile figure from the same trajectories used in the gain sweep."""
import matplotlib.pyplot as plt
from sweep import HERE, START, simulate


def main():
    paper, ink, muted = "#f4f1e9", "#1f302e", "#515e57"
    fig = plt.figure(figsize=(11.2, 4.2), facecolor=paper)
    fig.text(.05, .84, "FEEDBACK  /  SIMULATION", color=muted,
             family="monospace", size=12)
    fig.text(.048, .60, "A rhythm\nin feedback", color=ink, family="serif",
             size=33, linespacing=1.04, va="center")
    fig.text(.05, .28, "Same oscillator. Same gain.\nThree cycles after feedback begins.",
             color=ink, size=12, linespacing=1.55)
    fig.text(.05, .09, "Gain  0.040     Period  40 steps", family="monospace",
             color=muted, size=10)
    for left, delay, color in ((.42, 0, "#0b7468"), (.70, 15, "#a14125")):
        ax = fig.add_axes((left, .23, .25, .61), facecolor=paper, aspect="equal")
        states, power, _ = simulate(.04, delay)
        _, baseline, _ = simulate(0, delay)
        path = states[START:]
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.axhline(0, color="#cecbbf", lw=.8)
        ax.axvline(0, color="#cecbbf", lw=.8)
        ax.plot([z.real for z in path], [z.imag for z in path], lw=2, color=color)
        ax.scatter(path[-1].real, path[-1].imag, s=32, color=color, zorder=3)
        ax.set(xlim=(-4.5, 4.5), ylim=(-4.5, 4.5), xticks=[], yticks=[])
        center = left + .125
        fig.text(center, .87, f"{delay}-step delay", ha="center", color=ink, size=15)
        fig.text(center, .105, f"{power/baseline:.2f}× power", ha="center",
                 family="monospace", color=color, size=15, weight="bold")
    fig.savefig(HERE / "phase-portrait.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
