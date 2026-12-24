# Delayed feedback in a synthetic oscillator

How does the age of a measurement affect a controller tuned to damp an oscillation? This dimensionless model isolates one feature of closed-loop neuromodulation, the delay between observing a rhythm and acting on it.

![Model traces and gain sweep](feedback.png)

Each step rotates the two-dimensional state by 1/40 of a turn and scales its radius by 0.998. Writing the state as a complex number z, the update is

    z[0] = 1
    z[t+1] = 0.998 exp(2πi/40) z[t] + u[t]
    u[t] = -gain × real(z[t-delay])

The controller is off for the first 40 steps. It then observes and acts along the real axis for 120 steps. The sweep pairs 41 gains from 0 through 0.040 with delays of 0, 5, 10 and 15 steps. The left panel fixes gain at 0.040. The right panel compares mean squared state magnitude across steps 41–160 with the same statistic at zero gain. The CSV also reports mean squared command over the active window as a measure of control effort. Its columns are `delay_steps`, `gain`, `relative_power` (relative to zero gain) and `mean_squared_command`.

At a 15-step delay the measurement is three eighths of a cycle old in the uncontrolled oscillator. A command opposing that old measurement can reinforce the current motion. This example assumes a fixed rhythm, noiseless sensing and an uncapped actuator. It describes a finite simulation window and has no calibration to tissue, electrodes or patient stimulation settings.

## Reproduce the figure

From this directory, run the following commands with Python 3. The same two packages are all `profile_figure.py` needs.

```sh
python -m pip install matplotlib numpy
python sweep.py
```

The script writes [the figure](feedback.png) and [the sweep table](sweep.csv) beside itself. The run is deterministic. To investigate sensitivity to the assumed rhythm, change `PERIOD` in `sweep.py` and rerun with the same delays.

Run `python profile_figure.py` to render the archived four-panel figure (written to `../../assets/research-figure.png`) from the specimen photograph, per-fish table, simulated traces and sweep results. The specimen photograph is by [CSIRO](https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_7598_larval_zebra.jpg), used under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
