# Joseph Regito David

I study how to time feedback from neural recordings. In my neuromodulation work, one difficulty comes up repeatedly: a calcium signal can stay bright after the activity that produced it has changed. I use simulations with known states to find out how much that lag costs a controller.

[Email](mailto:joseph.reggy23@gmail.com) · [LinkedIn](https://www.linkedin.com/in/joseph-david-85063635a/)

## Calcium signals and feedback

In **CADENCE**, I tested a state estimator on 20 held-out synthetic calcium traces. With access to the whole trace it identified the simulated state in 89.0% of frames. Using only the signal available up to each frame, accuracy fell to 83.4%. The second number is the one I care about for feedback. [Benchmark and code](https://github.com/josephreggy23-coder/cadence)

I also reanalyzed Taylor et al.’s public mouse cortical astrocyte recordings. The plot below compares the norepinephrine response in wild-type and H1R-knockout cells from the same slice. Each line connects one pair of slice averages.

![Paired slice responses in two mouse astrocyte cohorts. Knockout exceeds wild type in five of five norepinephrine-only slices and six of seven slices after low histamine.](assets/cadence-slices.png)

*Figure 1.* The vertical axis measures the change in area under the fluorescence curve after norepinephrine exposure. The knockout response was larger in 5 of 5 paired slices in A and 6 of 7 in B. The public tables lack animal identifiers, so the comparison stops at the slice level. [Methods](https://github.com/josephreggy23-coder/cadence/blob/1a8b237ba1a4798faae0fa72f77b98f7c3233eb1/docs/real_data.md) · [Source table](https://github.com/josephreggy23-coder/cadence/blob/1a8b237ba1a4798faae0fa72f77b98f7c3233eb1/results/h1r_slice_delta_auc.csv)

### A timing experiment you can run

[Delayed feedback in an oscillator](experiments/delayed-feedback) isolates one assumption: how old is the controller’s measurement? At gain 0.04, immediate feedback reduced mean power to 0.23× the uncontrolled run. Delaying the same measurement by 15 model steps raised it to 8.52×. [Python script](experiments/delayed-feedback/sweep.py) · [Full parameter sweep](experiments/delayed-feedback/sweep.csv)

## Neural recordings

<img align="right" width="145" src="assets/csiro-larval-zebrafish.jpg" alt="Reference photograph of a larval zebrafish, by CSIRO">

**Brain injury in larval zebrafish.** I fit a hidden Markov model to local field potentials from 240 fish, withholding injury dose during fitting. The mean inferred state index increased from sham through high injury. [Per-fish results](assets/tbi_dose_ordering_state_index.csv) · [Study and controls](https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling)

<sub>Reference photograph by <a href="https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_7598_larval_zebra.jpg">CSIRO</a>, displayed at reduced size under <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>.</sub>

<br clear="right">

**Choice decoding in Neuropixels recordings.** I trained a choice decoder at one point in a trial and tested it at other times. The resulting map shows when the population readout generalizes across the trial. [Decision Geometry · International Brain Laboratory data](https://github.com/josephreggy23-coder/IBL-Brain-Wide-Map)

<details>
<summary>More work in neuroscience and mathematics</summary>

I also work on [seizure latency](https://github.com/josephreggy23-coder/PTE-prediction-Via-Cox-modeling), [visual habituation after injury](https://github.com/josephreggy23-coder/Behavioral-PTE), [motor recovery](https://github.com/josephreggy23-coder/CoRe-TBI), and [heading discrimination in area 7a](https://github.com/josephreggy23-coder/area7a-heading).

On the mathematics side, I used Lean 4 to verify a [counterexample about Gonchar polynomial zeros](https://github.com/josephreggy23-coder/gonchar-counterexample). My [conjecture notebooks](https://github.com/josephreggy23-coder/leanconjectures) collect the other proofs and computations.

</details>
