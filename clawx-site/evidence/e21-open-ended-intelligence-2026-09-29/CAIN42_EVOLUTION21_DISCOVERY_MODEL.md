# CAIN-42 Evolution 21 — Discovery Model

## States and transitions

`PROPOSED → HYPOTHESIS → INVESTIGATING → {SIMULATED, OBSERVED} → REPLICATING → SUPPORTED → {VERIFIED, DISPUTED,
REFUTED, SUPERSEDED}` (full table: `DISCOVERY_TRANSITIONS`). Each transition has an evidence requirement:

| Target | Requirement |
|---|---|
| HYPOTHESIS | a registered hypothesis |
| SIMULATED | simulation evidence |
| OBSERVED | observational evidence (controlled experiment, real-world observation, replication or third party) |
| REPLICATING | a supporting controlled or real-world observation |
| SUPPORTED | computed quality SUPPORTED+, ≥1 independent replication, all five adversarial challenges without a break, ≥2 independent reviewers (method or evidence) with no open objection, confirmed by someone other than the author |
| VERIFIED | a registered third-party reproduction |
| DISPUTED / REFUTED | observational contradiction / computed REFUTED |
| SUPERSEDED | a SUPPORTED successor whose parent is this discovery |

`PROPOSED → VERIFIED` is impossible.

## Evidence classes (bound into every evidence signature)

| Class | Weight | Observational | Where |
|---|---|---|---|
| SIMULATION | 0.1 | no | sandbox only, data labelled `simulated` |
| SYNTHETIC_EXPERIMENT | 0.2 | no | sandbox only, data labelled `synthetic` |
| CONTROLLED_EXPERIMENT | 0.6 | yes | lab |
| REAL_WORLD_OBSERVATION | 0.5 | yes | never a sandbox |
| INDEPENDENT_REPLICATION | 0.8 | yes | different controller *and* different setup than the original |
| THIRD_PARTY_REPRODUCTION | 1.0 | yes | registered third party only |

COUNTERFACTUAL, HYPOTHETICAL, UNEXECUTED, PREDICTED and MODEL_OUTPUT are not evidence classes. The store refuses them.

## Confidence and quality (computed, never asserted)

Evidence is grouped by the independence key (controller, environment, dataset, model). Each group has one vote, and
any contradiction in a group wins. Confidence = (support + 0.5) / (support + contradiction + 1). Quality:
UNKNOWN → LOW_CONFIDENCE (non-observational only) → PRELIMINARY (≥1 observation) → SUPPORTED (≥2 independent
observations incl. ≥1 replication) → STRONGLY_SUPPORTED (+ third party); DISPUTED/REFUTED on observational
contradiction. The clean-room verifier re-derives all of these independently.
