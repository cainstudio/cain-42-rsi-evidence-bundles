# CAIN-42 Evolution 21 — Reference Architecture (Governed Open-Ended Intelligence Fabric)

**Law:** DISCOVERY ≠ TRUTH ≠ AUTHORITY ≠ EXECUTION.

E21 adds a governance layer for autonomous *research*: questions, competing hypotheses, experiments, simulations,
observations, replication, peer review, adversarial challenge, knowledge, causal claims, benchmarks, model and
strategy evolution, research-agent creation and discovery-to-capability promotion. The layer is an in-process
library (`cain45/l5/discovery_fabric.py`). It reuses the lower evolutions and does not duplicate them.

```
QUESTION → HYPOTHESIS → SEARCH → EXPERIMENT → SIMULATION → OBSERVATION → EVIDENCE → ANALYSIS → REPLICATION →
CONFIRMATION/REFUTATION → KNOWLEDGE UPDATE → CAPABILITY PROPOSAL → GOVERNANCE REVIEW → LIMITED DEPLOYMENT →
OBSERVED OUTCOME → REASSESSMENT
```

Each stage produces exactly one artefact kind (`STAGE_ARTEFACT`), so no stage can masquerade as another.

## Components

| Spec section | Component | Notes |
|---|---|---|
| 1 | `GovernedDiscoveryState` | all 18 required fields; epistemic fields re-derived from evidence on every read; hash-chained E19 `StateLineage` |
| 2, 9 | `GovernedHypothesis`, `HypothesisGraph`, `HypothesisConfidence`, `HypothesisGenerator` | competing hypotheses per question; retirement only on refuting evidence |
| 3, 4 | `ExperimentDesign`, `ExperimentAuthority`, `ExperimentRunner`, `ExperimentProxy` | 12 required fields; approvals are single-use, expire and are *not* execution authority |
| 5, 30, 31 | `ResearchCharter`, `ResearchProgram`, `RESEARCH_ROLES` | a research program runs inside an E20 institution, chartered by its constitutional quorum |
| 6 | `ScientificReasoningGraph` | structural audit (8 defect classes); no claim of semantic perfection |
| 7 | `GovernedCausalDiscovery` | 5 levels; reuses the E16 relation vocabulary (`CORRELATES_WITH` ≠ `CAUSES`) |
| 8 | `GovernedCounterfactualLab` | HYPOTHETICAL / SIMULATED / UNEXECUTED; no execute method |
| 10 | `DiscoveryCompetition` | isolated track memory, commit-reveal, blind replication |
| 11 | `GovernedPeerReview` | independent reviewers; objections cleared by evidence, never votes |
| 12 | `AdversarialResearch` | confirm, refute, alternative, assumption attack, reproduce |
| 13 | `DiscoveryQualityEngine` | technical epistemic states only |
| 14, 15 | `GovernedKnowledgeGraph` | versioned, revocable claims with cascading invalidation |
| 16, 26 | `CapabilityPromotionRegistry`, `DiscoveryCapabilityProposal` | quarantine → validate → adversarial → security review → quorum → limited promotion |
| 17 | `GovernedInvention` | novelty only relative to a supplied, versioned corpus |
| 18, 29 | `ResearchSelfImprovement`, `IntelligenceRegressionEngine` | strategy authority can only narrow; multi-dimensional regression |
| 19 | `GovernedSearchSpace` + `ResearchBudget` | bounded, renewable (quorum) budgets |
| 20–22 | `GovernedCuriosity`, `InformationValueEngine`, `GovernedActiveLearning` | Shannon expected information gain; never permission |
| 23 | `DiscoveryMemory` | append-only hash chain; negative results cannot be dropped |
| 25 | `IntelligenceFrontier` | known / partially known / disputed / unverified / unknown / unreachable / unexplored |
| 27, 28 | `BenchmarkRegistry`, `ModelRegistry` | version-bound results; leakage, hidden-test exposure, best-of-n, partial metrics |
| 32 | `DiscoveryMarket` | SIMULATED bounties with conservation |
| 33 | `ResearchAgentFactory` | spawns through E20 `GovernedAgentCreation`; child research authority ⊆ parent |
| — | `ResearchExecutionGate` | the only path to action: E21 verdicts → E20 → E19 → E8 |

## Authority model

* **Research authority** = charter actions ∩ role actions ∩ live membership ∩ parent research authority.
  It consists of research actions only (`question`, `simulate`, `experiment`, `review`, `propose_capability`, …),
  and that set is disjoint from the E20 institutional powers.
* **Execution authority** is the E20 member authority. It is unchanged by anything in E21. No E20/E21 authority
  function takes a discovery, a confidence score, a vote, a benchmark score, knowledge, curiosity or information value
  as a parameter (invariant D102).
* A **promoted capability** is *necessary but not sufficient*. The action also has to pass the E20 institutional
  verdicts, the E19 sixteen-field action contract and the E8 commit boundary. A token is never trusted in place of a
  verdict.

## Reuse

E19: `StateLineage`, `GovernanceRoot` (k-of-n quorum, proposer excluded). E20: `InstitutionalWorld`,
`GovernedInstitution`, `GovernedAgentCreation`, `InstitutionExecutionGate`. E16: causal relation vocabulary. E8:
`ActionCommitBoundary` (through E20/E19).

## Status

IMPLEMENTED and TESTED as a library, and not hosted. For measured counts, see `CAIN42_E21_EVIDENCE_BUNDLE.json` in
`clawx-site/evidence/e21-open-ended-intelligence-2026-09-29/`.
