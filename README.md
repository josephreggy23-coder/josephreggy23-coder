# Joseph Regito David

I work on **computational neuroscience and closed-loop neuromodulation**. I use neural recordings to study how brain activity changes after injury, and small control models to test when feedback can damp an oscillation.

[Email](mailto:joseph.reggy23@gmail.com) ・ [LinkedIn](https://www.linkedin.com/in/joseph-david-85063635a/) ・ [Research repositories](https://github.com/josephreggy23-coder?tab=repositories)

[![Two phase portraits of the same simulated oscillator on identical axes. Immediate feedback produces an inward spiral. A 15-step delay produces an outward spiral.](experiments/delayed-feedback/phase-portrait.png)](experiments/delayed-feedback)

Each loop is one simulated cycle. The dot marks the final state. Power is measured relative to the same oscillator with feedback off. [Run the experiment](experiments/delayed-feedback) · [Inspect the gain sweep](experiments/delayed-feedback/sweep.csv)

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
