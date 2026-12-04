# E125 Negative Results

These are the E125 failures, reported as failures. They are not footnotes.

## 1. Continual learning did not improve

- Full: **0.6905** (290/420 sealed instances) vs no-memory **0.6857** (288/420),
  **+0.5 points**; task-level paired 57 vs 55, p = 0.774.
- Retention: full **0.500** vs no-memory **0.567**; forgetting 0.176.
- Per-domain gains (science +11.4, mathematics +10.0) were offset elsewhere.
- Verdict: memory and prior updating did not produce an aggregate continual-learning gain in this
  constructed six-domain loop.

## 2. New primitives did not generalize

- Category D: **0.567 (34/60)**. The score comes from piecewise interpolation inside the observed
  support. Out-of-support values fail (odd-indexed families: 1/5, 1/5, 0/5, 5/5, 1/5, 0/5).
- Verdict: this is **memorised interpolation**, not acquisition of a new primitive.

## 3. Unfamiliar environments did not generalize

- Category E: **0.000 (0/60)**. Grid planning and graph search. The engine abstains.
- Verdict: no evidence of unfamiliar-environment generalization.

## 4. Transfer did not beat from-scratch learning

- Positive pathways: 18/24 reach ≥0.75 final accuracy; **0.907** accuracy when applied (17).
- Paired against a from-scratch learner at the same destination-label budget: **−1.96 points**
  (185 vs 189 of 204), p = 0.54.
- Verdict: the precondition gate and calibration work, but the destination accuracy is **parity**,
  not an improvement.

## 5. Active causal selection tied random

- Active 0.750 vs passive 0.625 (+12.5 points, p = 0.0018).
- Active 0.750 vs random 0.750 (**0.0**, p = 1.0).
- Verdict: intervention beats observation in this design; the active policy is not better than
  random. Counterfactuals were **NOT_IMPLEMENTED**.

## 6. Byzantine resistance is imperfect

- Dynamic collective: **0.700** vs best single 0.483 (+21.7 points).
- Byzantine agents were selected in **60/300** tasks, agreed with the final answer 74.2% of the
  time, and **flipped 13/300** answers.
- False consensus: **19/300**.
- Verdict: the collective beats the best individual but is **not Byzantine-proof**.

## 7. Adaptation forgot the control task

- Target held-out: frozen 0.250 → LoRA **0.667** → full fine-tune **0.771**.
- Six-prompt factual control: **0.333 → 0.000** for both methods.
- The preregistered limit was a ≤10-point drop. The drop is 33.3 points.
- Verdict: real parameter update and real held-out gain, but **unacceptable catastrophic
  forgetting**. The full CAIN arm abstains because its dev check (0.771) is below 0.8.

## 8. The mission was minutes, not hours

- **301.77 s**, 2,347 tasks, 3 restarts, 0 repeated work.
- Verdict: a real restart-recoverable mission, not 24-hour autonomy.

## 9. External benchmarks and external review are blocked

- ARC-AGI-2/3, AMA-Bench, Continual Learning Exam, METR, HCAST/Re-Bench: **BLOCKED_UNAVAILABLE**.
- SWE-bench Verified: **not re-run**; E124 counts are reconciled, not re-evaluated.
- External human reviewer: **BLOCKED_EXTERNAL_REVIEW**.
- Verdict: no external benchmark claim and no external certification.

## 10. The challenge is constructed by the same team

- The engine, generator, evaluator and verifier were written by the same three-person team.
- The SHA-256 commitment proves the answer key did not change after freezing. It does **not**
  prove independent witnessing.
- Verdict: the compositional result is internally reproducible, not externally validated.
