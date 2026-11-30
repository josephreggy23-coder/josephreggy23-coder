<h1 align="center">Joseph Regito David</h1>

<p align="center">
  I work on two things: disproving open conjectures with Lean&nbsp;4 checked counterexamples, and modeling how an injured brain drifts toward epilepsy.<br>
  The math lives in formal proofs and exact certificates; the neuroscience runs on larval zebrafish TBI models and public Neuropixels recordings.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/joseph-david-85063635a/"><img src="assets/social/linkedin.svg" width="30" height="30" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:joseph.reggy23@gmail.com"><img src="assets/social/email.svg" width="30" height="30" alt="Email"></a>&nbsp;
  <a href="https://github.com/josephreggy23-coder?tab=repositories"><img src="assets/social/github.svg" width="30" height="30" alt="Repositories"></a>
</p>

<p align="center">
  <a href="https://github.com/josephreggy23-coder/gonchar-counterexample"><img src="assets/tiles/gonchar.png" width="15%" alt="Zeros of the Gonchar polynomial G(14; z)"></a>
  <a href="https://github.com/josephreggy23-coder/leanconjectures"><img src="assets/tiles/lean-conjectures.png" width="15%" alt="Lean 4 statement of gonchar_conj4_false"></a>
  <a href="https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling"><img src="assets/tiles/tbi-latent-states.png" width="15%" alt="Latent LFP state trajectories after TBI"></a>
  <a href="https://github.com/josephreggy23-coder/Behavioral-PTE"><img src="assets/tiles/habituation-pte.png" width="15%" alt="Visual habituation curves after injury"></a>
  <a href="https://github.com/josephreggy23-coder/IBL-Brain-Wide-Map"><img src="assets/tiles/decision-geometry.png" width="15%" alt="Cross-temporal choice decoding in IBL Neuropixels data"></a>
  <a href="https://github.com/josephreggy23-coder/cadence"><img src="assets/tiles/cadence.png" width="15%" alt="Astrocyte calcium latent-state recovery"></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=josephreggy23-coder&style=flat-square&color=0f766e&label=profile+views" alt="Profile views">
</p>

---

<h2 align="center"><a href="https://github.com/josephreggy23-coder/gonchar-counterexample">Mathematics · Gonchar polynomials, Conjecture 4 is false</a></h2>

<p align="center">
  <a href="https://github.com/josephreggy23-coder/gonchar-counterexample">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/gonchar-dark.png">
      <img src="assets/gonchar-light.png" width="100%" alt="Zeros of G(14; z). One zero in the lens lies strictly inside the triangle formed by three others.">
    </picture>
  </a>
</p>

<p align="center">
  Brauchart, Dragnev, Saff and van de Woestijne conjectured (2012) that the zeros of <code>G(d; z)</code> in the lens <code>|z| &lt; 1, |z − 1| &lt; 1</code> lie on a curve convex from the left.<br>
  At <b>d = 14</b> one zero sits strictly inside a triangle of three others. Full Lean&nbsp;4 proof with no <code>sorry</code>, plus an exact rational certificate.<br>
  <a href="https://github.com/josephreggy23-coder/gonchar-counterexample/blob/main/paper.pdf">paper</a> · <a href="https://github.com/josephreggy23-coder/gonchar-counterexample/blob/main/Gonchar4.lean">Lean proof</a> · <a href="https://github.com/josephreggy23-coder/gonchar-counterexample/blob/main/exact14.py">certificate</a>
</p>

### Other math

- **[lean-conjectures](https://github.com/josephreggy23-coder/leanconjectures)** · Exact checkers and Lean 4 proofs for open problems on Stirling cycle polynomials and Sun's universal sums. Each result states what is proved, what is computed, and what is still open. [[papers](https://github.com/josephreggy23-coder/leanconjectures/tree/main/results)]
- **[lean-proof-repair](https://github.com/josephreggy23-coder/Autoformalization-and-Iterative-Proof-Repair-with-Lean-and-Language-Models)** · A language model formalizes, Lean judges, compiler diagnostics drive a bounded repair loop.
- **[lean-diagnostics](https://github.com/josephreggy23-coder/Lean-Proof-Diagnostics-Explorer)** · Turns failed proof attempts into an auditable failure taxonomy instead of a single success rate.

---

<h2 align="center"><a href="https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling">Neuroscience · The latent period after brain injury</a></h2>

<p align="center">
  <a href="https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/tbi-dark.png">
      <img src="assets/tbi-light.png" width="100%" alt="Per-fish latent state index rises with injury dose; state occupancy shifts toward the high-excitability state from 4 to 6 dpf.">
    </picture>
  </a>
</p>

<p align="center">
  Post-traumatic epilepsy appears after a silent latent period, the only window where intervention could help.<br>
  A hidden Markov model fit on zebrafish LFP alone, never shown injury dose, recovers the dose ordering across 240 fish. Preregistered, with three negative controls.<br>
  <a href="https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling/blob/main/docs/PREREGISTRATION.md">preregistration</a> · <a href="https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling/blob/main/results/NEGATIVE_CONTROLS.md">negative controls</a> · <a href="https://github.com/josephreggy23-coder/Latent-Period-Epileptogenesis-Assessment-Via-Markov-Modeling/blob/main/docs/METHODS.md">methods</a>
</p>

### Other neuroscience

- **[pte-survival](https://github.com/josephreggy23-coder/PTE-prediction-Via-Cox-modeling)** · Survival analysis of seizure latency after graded TBI, using LFP markers of excitation/inhibition balance and critical slowing. Leakage-tested leave-one-fish-out validation.
- **[habituation-pte](https://github.com/josephreggy23-coder/Behavioral-PTE)** · Visual habituation kinetics as an early behavioral predictor of later seizure-like activity, with orthogonal c-fos validation.
- **[core-tbi](https://github.com/josephreggy23-coder/CoRe-TBI)** · Did the animal recover its own movement strategy, or compensate? Within-animal counterfactual recovery modeling.
- **[decision-geometry](https://github.com/josephreggy23-coder/IBL-Brain-Wide-Map)** · When stimulus, prior and choice become decodable in real IBL Neuropixels populations, and how stable that code is. [[live explorer](https://decision-geometry-ibl.joseph-titus.chatgpt.site)]
- **[cadence](https://github.com/josephreggy23-coder/cadence)** · Separating astrocyte state dynamics from calcium-indicator memory, then testing in-silico control.
- **[area7a-heading](https://github.com/josephreggy23-coder/area7a-heading)** · Visuo-vestibular heading discrimination in macaque area 7a, analysis for the Noel Lab (University of Minnesota).

<details>
<summary><b>How I check my own work</b></summary>
<br>

- **Math:** a claim is either machine-checked in Lean (no <code>sorry</code>, no <code>native_decide</code>, axioms listed) or labeled as computation or heuristic. Nothing here is peer reviewed yet, and I do not assert priority.
- **Neuroscience:** the animal is the unit of inference. Splits are by subject and clutch, analysis plans are frozen before refitting, and negative results stay in the repo.

</details>

<p align="center"><sub>Open to research collaborations in formal mathematics and computational neuroscience. Email is the fastest way to reach me.</sub></p>
