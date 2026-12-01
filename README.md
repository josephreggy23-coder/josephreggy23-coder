# Joseph Regito David

I work on **computational neuroscience and closed-loop neuromodulation**. I use neural recordings to study how brain activity changes after injury, and small control models to test when feedback can damp an oscillation.

[Email](mailto:joseph.reggy23@gmail.com) ・ [LinkedIn](https://www.linkedin.com/in/joseph-david-85063635a/) ・ [Research repositories](https://github.com/josephreggy23-coder?tab=repositories)

![Four research panels showing a reference photograph of larval zebrafish, per-fish state indices across injury groups, simulated oscillator traces, and relative oscillation power across feedback gains and delays.](assets/research-figure.png)

**A–B · Electrophysiology.** Reference photograph of larval zebrafish (A). Each point in B represents one fish’s mean inferred state across recorded sessions. Horizontal bars show group means (60 fish per group). [Per-fish data](assets/tbi_dose_ordering_state_index.csv) · [Specimen photograph by CSIRO, resized](https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_7598_larval_zebra.jpg) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

**C–D · In silico feedback.** In a separate oscillator model, feedback begins at step 40 (C). The heatmap shows mean power relative to the uncontrolled run (D). Blue indicates damping and red indicates amplification. [Model and code](experiments/delayed-feedback) · [Sweep data](experiments/delayed-feedback/sweep.csv)

## Selected research

**[CADENCE](https://github.com/josephreggy23-coder/cadence) · Closed-loop control**

A calcium indicator can keep glowing after the underlying activity has changed. I model that lag in astrocyte recordings and test intervention timing in silico.

**[The latent period after brain injury](https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling) · Electrophysiology**

I fit a hidden Markov model to local field potentials from 240 larval zebrafish. With injury dose withheld during fitting, I tested whether the inferred states still tracked injury severity. [Negative controls](https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling/blob/main/results/NEGATIVE_CONTROLS.md)

**[Decision Geometry](https://github.com/josephreggy23-coder/IBL-Brain-Wide-Map) · Population decoding**

I trained a decoder to read choice from International Brain Laboratory Neuropixels recordings, then moved the test window across the trial to see how long the signal persisted.

<details>
<summary>More work in neuroscience and mathematics</summary>

I also work on [seizure latency](https://github.com/josephreggy23-coder/PTE-prediction-Via-Cox-modeling), [visual habituation after injury](https://github.com/josephreggy23-coder/Behavioral-PTE), [motor recovery](https://github.com/josephreggy23-coder/CoRe-TBI), and [heading discrimination in area 7a](https://github.com/josephreggy23-coder/area7a-heading).

On the mathematics side, I used Lean 4 to verify a [counterexample about Gonchar polynomial zeros](https://github.com/josephreggy23-coder/gonchar-counterexample). My [conjecture notebooks](https://github.com/josephreggy23-coder/leanconjectures) collect the other proofs and computations.

</details>
