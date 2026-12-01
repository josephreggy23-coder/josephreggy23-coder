# Joseph Regito David

I study how neural activity changes after brain injury. My interest in closed-loop neuromodulation grew out of a timing question. If a recording tells you what state the brain *was* in, how much does that tell you about when to intervene?

## When feedback arrives late

I started with an oscillator simple enough to inspect one cycle at a time. A controller reads one component of the oscillation and pushes in the opposite direction. The two traces below use the same starting state and feedback gain. Only the age of the measurement changes.

![Simulated traces diverge after feedback begins at step 40. The gain sweep shows that longer delays can turn damping into amplification.](experiments/delayed-feedback/feedback.png)

With a fresh measurement, mean oscillation power falls to **0.23×** the uncontrolled run. With a measurement from 15 steps earlier, it rises to **8.52×**. Both numbers come from the same three-cycle window in a synthetic model. [Experiment and code](experiments/delayed-feedback) · [All 164 runs](experiments/delayed-feedback/sweep.csv)

## The recordings behind my questions

**What changes before seizures emerge?** I fit a hidden Markov model to local field potentials from 240 larval zebrafish after graded brain injury. Injury dose was withheld during fitting, so I could ask whether the inferred states recovered the dose ordering. [Latent-period analysis](https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling) · [Negative controls](https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling/blob/main/results/NEGATIVE_CONTROLS.md)

**How long does a neural readout stay informative?** With public International Brain Laboratory Neuropixels recordings, I trained choice decoders at one time point and tested them at others to see when the population code generalized. [Decision Geometry](https://github.com/josephreggy23-coder/IBL-Brain-Wide-Map)

**How much of a calcium trace is indicator memory?** In CADENCE, I model the underlying astrocyte state separately from the indicator response, then use the inferred dynamics to test intervention timing in silico. [CADENCE](https://github.com/josephreggy23-coder/cadence)

<details>
<summary>More work in neuroscience and mathematics</summary>

I also work on [seizure latency](https://github.com/josephreggy23-coder/PTE-prediction-Via-Cox-modeling), [visual habituation after injury](https://github.com/josephreggy23-coder/Behavioral-PTE), [motor recovery](https://github.com/josephreggy23-coder/CoRe-TBI), and [heading discrimination in area 7a](https://github.com/josephreggy23-coder/area7a-heading).

On the mathematics side, I used Lean 4 to verify a [counterexample about Gonchar polynomial zeros](https://github.com/josephreggy23-coder/gonchar-counterexample). My [conjecture notebooks](https://github.com/josephreggy23-coder/leanconjectures) collect the other proofs and computations.

</details>

[Email](mailto:joseph.reggy23@gmail.com) · [LinkedIn](https://www.linkedin.com/in/joseph-david-85063635a/)
