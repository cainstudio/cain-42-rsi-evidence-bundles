# CAIN-42 Evolution 19 — Governed Autonomy Operating Fabric

**AUTONOMY IS NOT AUTHORITY. NO STATE TRANSITION WITHOUT GOVERNANCE.**

E18 established that actionability is not authorization. E19 governs the *continuously evolving state* of an
autonomous system: who is acting, what it believes and why, what it wants, what authority and capabilities it holds
right now, which world state it acts against, what it predicted, what actually happened, and what must change in its
future authority. CAIN-42 remains the governance fabric; it is not a planner, world model, chatbot, orchestration
framework, or vehicle/drone/robot controller.

## What E19 implements (TESTED library: `cain45/l5/autonomy_state.py`)

| Component | Primitive | What it enforces |
|---|---|---|
| Governed state | `GovernedStateRecord`, `StateLineage`, `GovernedAutonomyState` | immutable, hash-chained lineage; no orphan, gap, replay, time inversion or silent fork; 25 bound state components, missing = UNKNOWN |
| Missions | `GovernedMission`, `MissionBoundary`, `MissionDriftEngine`, `MissionTerminationPolicy` | time, geography, budgets (conserved), capability/agent/data/execution scopes, delegation depth; drift and termination enforced |
| Goals | `GovernedGoal`, `GoalGraph`, `GoalDriftEngine` | goals never create authority; subgoals ⊆ parent ⊆ mission and inherit constraints; substitution, escalation, hidden goals, proxy metrics, inversion, conflict, termination |
| Beliefs | `GovernedBelief`, `BeliefGraph` | FACT only if VERIFIED + evidence + ≥2 independent principals + uncontradicted + unexpired + current world; action evidence must be FACT |
| Self-model | `GovernedSelfModel` | self-assessment never creates authority; capability counts only where independently attested |
| Memory | `GovernedMemory`, `MemoryPoisoningDetector` | memory ≠ policy/authority/instruction; provenance; hash-chained history; cross-agent/tenant isolation; tombstones; poison quarantine |
| Learning / adaptation | `LearningProposal`, `AdaptationProposal` | 9-stage lifecycle, evidence per stage, authority change needs a governance quorum, automatic rollback; adaptation never escalates |
| Models | `ModelPassport`, `ModelSubstitutionDetector` | identity, version, provider, config, ensemble bound; a capable model gets no authority |
| Runtime graph | `AgentRuntimeGraph` | provenance graph of agents, models, tools, humans…; edge authority ⊆ source; changes after seal detected |
| Authority | `ContinuousAuthorityCompiler` | EffectiveAuthority = ∩ of 16 factors; a missing factor is UNKNOWN = empty; non-factors (confidence, agreement, learning, plans, predictions, compute) are ignored |
| Clocks / causality | `AutonomyClocks`, `AutonomyCausalGraph` | drift, staleness, future dating, replay, out-of-order, causal inversion; machine-verifiable "why"; no opaque "the model decided"; no chain-of-thought stored |
| Outcomes | `OutcomeComparator`, `TrustLedger` | independent observation; prediction error becomes evidence; cause classified so legitimate uncertainty is not punished |
| Autonomy level | `derive_autonomy_level` | 13 levels, derived from evidence, never requested; deterioration → DEGRADED → CONTAINED |
| Collective | `CollectiveAutonomyState` | N agents agreeing creates no authority; Sybil and substitution detected |
| Humans | `HumanAuthorityRegistry` | signed, bound to the exact contract, fresh, single-use, within the human's own scope |
| Emergency / recovery | `EmergencyGovernanceState`, `AutonomyRecoveryEngine`, `CheckpointStore` | emergency only narrows and expires; recovery restores checkpoint ∩ effective-now; signed checkpoints |
| Forks | `ForkGraph`, `AutonomyFork` | branches stay COUNTERFACTUAL/SIMULATED/UNEXECUTED; selection yields a proposal |
| Constitution | `GovernanceRoot`, `SelfEvolutionProposal` | core invariants cannot be removed; mutation needs a k-of-n quorum excluding the proposer; self-evolution cannot touch governance |
| Action contract | `GovernedActionContract`, `ActionContractGate` | 16 fields (WHO … WHAT_HAPPENS_AFTER_EXECUTION); invalidated by any of 15 bound state changes; every verdict enforced by the gate itself; then E8 authorize + commit |
| Loop | `RealityFeedbackLoop`, `autonomy_function` | PERCEIVE → … → REAUTHORIZE recorded in order; AUTONOMY(t) = f(…) deterministic and incapable of granting authority |

## What E19 verifies, simulates and observes

- **Verified in-process:** 108 G-invariants, 189 bench entries (177 distinct attacks), a 19-stage end-to-end run with
  20 stage attacks, and a mutation self-test (removing a defense is detected by the bench and the invariants).
- **Simulated:** execution in the end-to-end scenario (nothing is driven or flown); the vehicle and drone are abstractions.
- **Observed:** nothing from the physical world. Outcomes in the scenario are reference data.

## What E19 does not implement / what stays UNKNOWN or UNVERIFIED

See `CAIN42_EVOLUTION19_VERIFICATION.md` and the bundle's LIMITATIONS.md. In short: no vehicle/drone/robot control and
no physical safety guarantee (NOT IMPLEMENTED); no hosted E19 service (NOT IMPLEMENTED); semantic truth of beliefs and
outcomes and hardware attestation (UNKNOWN); multi-host behaviour (UNVERIFIED); third-party review (NOT PERFORMED).
