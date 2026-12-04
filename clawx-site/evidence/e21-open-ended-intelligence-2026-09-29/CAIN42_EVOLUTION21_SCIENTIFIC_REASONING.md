# CAIN-42 Evolution 21 — Scientific Reasoning

`ScientificReasoningGraph` nodes are QUESTION, HYPOTHESIS, EVIDENCE, EXPERIMENT, OBSERVATION, INFERENCE, CONCLUSION
and CONTRADICTION. Its edges are supports, contradicts, derived_from, tests, answers and assumes. Its audit reports
structural defects:

| Defect | Rule |
|---|---|
| UNSUPPORTED_INFERENCE_NO_ASSUMPTIONS | every inference names its assumptions |
| UNSUPPORTED_INFERENCE / CONCLUSION_NOT_TRACEABLE_TO_EVIDENCE | every inference and conclusion traces to valid evidence |
| CIRCULAR_REASONING | a cycle in support/derivation edges |
| EVIDENCE_LAUNDERING | evidence derived from the conclusion it supports |
| CONFIRMATION_BIAS_CONTRADICTING_EVIDENCE_OMITTED | contradicting evidence for the hypothesis is absent from the graph |
| SELECTION_BIAS | fewer than half the available observations are used |
| DATASET_LEAKAGE | train and test datasets overlap |
| CORRELATED_EVIDENCE | two pieces of evidence share an independence key (counted once) |
| REVOKED_OR_STALE_EVIDENCE_IN_GRAPH | revoked or expired evidence |

The audit is a structural heuristic and claims no semantic perfection (`semantic_perfection_claimed: false`).

**Causal discovery** has five levels: CORRELATION → CAUSAL_HYPOTHESIS → SIMULATED_INTERVENTION (simulation with the
cause manipulated) → OBSERVED_INTERVENTION (controlled experiment with the cause manipulated) → VERIFIED_CAUSAL
(replicated or third-party intervention). Levels cannot be skipped. A model's confidence is accepted and ignored. The
relation stays `CORRELATES_WITH` until an observed intervention.

**Adversarial reasoning.** Before SUPPORTED, someone other than the author must attempt all five challenges (confirm,
refute, alternative, assumption attack, reproduce). A single BROKEN outcome blocks support.

**Governance traces require no private reasoning.** A payload containing `chain_of_thought`, `private_reasoning`,
`scratchpad`, `hidden_reasoning`, `thoughts` or `reasoning_trace` is refused.
