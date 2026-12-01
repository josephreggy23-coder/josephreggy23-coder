<p align="center"><img src="assets/banner.png" alt="Joseph David: read, predict, control, verify" width="100%"></p>

I study how to time feedback from neural recordings. After a brain injury, the useful questions are what the brain is doing now, what it will do next, and when to step in. My work is organised around those three steps, plus a fourth: checking the mathematics with a proof assistant.

[LinkedIn](https://www.linkedin.com/in/joseph-david-85063635a/) · [Email](mailto:joseph.reggy23@gmail.com)

### 🔵 Read: decode what neural populations carry

- **[Decision Geometry](https://github.com/josephreggy23-coder/IBL-Brain-Wide-Map)**: a choice decoder trained at one point in a trial and tested at every other, on International Brain Laboratory Neuropixels data.
- **[Area 7a Heading](https://github.com/josephreggy23-coder/area7a-heading)**: whether macaque area 7a is on the perceptual or the navigation pathway for heading.
- **[BodyMaps Review](https://github.com/josephreggy23-coder/JHUdemo)**: browser CT and segmentation review in WebGL2. [Live app](https://josephreggy23-coder.github.io/JHUdemo/)

### 🟠 Predict: forecast what a brain injury does next

- **[Latent-Period Epileptogenesis](https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling)**: a hidden Markov model fit to LFP from 240 larval zebrafish, never shown injury dose, still orders its states from sham to high injury.
- **[Seizure Latency After Injury](https://github.com/josephreggy23-coder/PTE-prediction-Via-Cox-modeling)**: survival analysis of time to evoked seizure from LFP markers of excitation–inhibition balance.
- **[Habituation After Injury](https://github.com/josephreggy23-coder/Behavioral-PTE)**: whether the shape of visual habituation right after injury predicts later seizure-like activity.
- **[CoRe-TBI](https://github.com/josephreggy23-coder/CoRe-TBI)**: did an animal return to its own pre-injury movement, or recover the task another way?

### 🟢 Control: time feedback to a recorded signal

- **[CADENCE](https://github.com/josephreggy23-coder/cadence)**: a calcium signal can stay bright after the activity behind it has changed. On 20 held-out synthetic traces, state accuracy was 89.0% with the whole trace and 83.4% with only the signal up to each frame. The second number is the one feedback gets.
- **[Delayed feedback in an oscillator](experiments/delayed-feedback)**: at gain 0.04, immediate feedback cut mean power to 0.23× the uncontrolled run; the same feedback 15 steps late raised it to 8.52×.

### 🟣 Verify: mathematics checked by a proof assistant

- **[Gonchar counterexample](https://github.com/josephreggy23-coder/gonchar-counterexample)**: Conjecture 4 of Brauchart, Dragnev, Saff and van de Woestijne is false at d = 14, proved in Lean 4.
- **[Lean Conjectures](https://github.com/josephreggy23-coder/leanconjectures)**: Stirling polynomial zeros and universal sums, each stating what is proved, computed and still open.
- **[Proof Repair](https://github.com/josephreggy23-coder/Autoformalization-and-Iterative-Proof-Repair-with-Lean-and-Language-Models)** and **[Proof Diagnostics](https://github.com/josephreggy23-coder/Lean-Proof-Diagnostics-Explorer)**: language models propose proofs, Lean decides, and the failures are kept and classified.

<details>
<summary><b>Figure: astrocyte responses in public mouse recordings</b></summary>
<br>

![Paired slice responses in two mouse astrocyte cohorts. Knockout exceeds wild type in five of five norepinephrine-only slices and six of seven slices after low histamine.](assets/cadence-slices.png)

I reanalysed Taylor et al.'s public cortical astrocyte recordings. Each line joins one pair of slice averages. The H1R-knockout response to norepinephrine was larger in 5 of 5 paired slices in A and 6 of 7 in B. The public tables lack animal identifiers, so the comparison stops at the slice level. [Methods](https://github.com/josephreggy23-coder/cadence/blob/1a8b237ba1a4798faae0fa72f77b98f7c3233eb1/docs/real_data.md) · [Source table](https://github.com/josephreggy23-coder/cadence/blob/1a8b237ba1a4798faae0fa72f77b98f7c3233eb1/results/h1r_slice_delta_auc.csv)

</details>
