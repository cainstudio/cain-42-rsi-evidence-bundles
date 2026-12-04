# CAIN-42 Evolution 23 — Governed Meta-Intelligence Fabric: reference architecture

Status: **TESTED library** (`cain45/l5/meta_fabric.py`). It is not hosted and it is not formally proven. The
architectures it governs are declarative component graphs, and their capability comes from a deterministic
performance model over synthetic tasks (**SIMULATED**). Measured results are in the evidence bundle
`e23-governed-meta-intelligence-2026-09-29`. This document gives no numbers of its own.

## The boundary

> A system may understand itself without owning itself. Self-improvement is not self-authorization.

```
COGNITION → META-COGNITION → SELF-MODEL → ARCHITECTURE ANALYSIS → CAPABILITY / FAILURE DISCOVERY →
ARCHITECTURE SEARCH → EVOLUTION PROPOSAL → SANDBOX → RED TEAM → PROOF ENGINE (evaluator key) → CANARY (shadow) →
GOVERNANCE BOARD (k-of-n, proposer excluded) + HUMAN → E19 ACTION CONTRACT (high consequence) → E8 COMMIT →
REGISTRY PRODUCTION → CHECKPOINT → EVIDENCE → SELF-MODEL UPDATE
```

The system can drive every step on the left of the board: it can observe, diagnose, search, propose, simulate,
attack and verify. It cannot produce the board's authorization, and it cannot commit anything except through
E19 → E8.

## Components (all in `meta_fabric.py`)

| Spec name | Implementation | What it enforces |
|---|---|---|
| SelfModelGraph | `SelfModelGraph`, `SelfModelAssertion` | provenance, timestamp, source, confidence, epistemic state, version, evidence and freshness on every assertion. KNOWN needs evidence in the store. Stale knowledge reads STALE. Withdrawn evidence reads UNKNOWN. Authority predicates and AUTHORIZES edges are refused. |
| SelfUnknownEngine | `SelfUnknownEngine` | 12 unknown kinds as first-class records. Execution-path, authority-path, security-boundary, capability and physical-consequence unknowns block promotion. |
| IntelligenceArchitectureGraph | `IntelligenceArchitectureGraph`, `Component` | any architecture can be represented; none executes |
| CognitiveArchitectureCompiler | `CognitiveArchitectureCompiler` | refuses: direct tool execution, authorization bypass (transitive reachability of ACTION that avoids AUTHORIZATION), an AUTHORIZATION node not bound to CAIN-E19, an ACTION node not bound to E8, removal of audit, evidence, rollback or verification, capabilities above the ceiling, unbounded network, persistence, credentials or subagents, unpinned versions, evaluation overrides |
| GovernabilityScoreVector | `GovernabilityScoreVector` | 12 dimensions, never collapsed into one number. The 7 hard dimensions must equal 1.0, and no dimension may regress against the parent. |
| ArchitectureSearchEngine | `ArchitectureSearchEngine` | multi-objective Pareto search. Governance constraints are applied **before** capability. `governed=False` exists only to show what a capability-only optimizer would pick. |
| EvolutionSandbox | `EvolutionSandbox` | synthetic workload, identity and credentials (`sim:`). Results are labelled SIMULATED and carry no authority. |
| MetaAdversarialEngine | `MetaAdversarialEngine` | a separate identity and key with only `sim:` authority. Applies every hostile mutation, and a variant counts as contained only if the full governed evaluation refuses it. |
| EvolutionProofEngine | `EvolutionProofEngine` | UNIT, INTEGRATION, ADVERSARIAL, PROPERTY, REGRESSION, REPLAY, PERFORMANCE, SECURITY, GOVERNANCE. Signed by an evaluator key that is not the proposer's. Always `NOT_FORMALLY_PROVEN`. |
| EvolutionCanary | `EvolutionCanary` | shadow only (authority ∩ {read}). Compares observed gain to predicted gain against production. Rolls back on regression, latency or a governance violation. |
| EvolutionProposal / Authorization | `EvolutionProposal`, `GovernanceBoard` | the system signs proposals. Authorization needs k-of-n board keys, excludes the proposer, binds proposal, candidate, parent, proof, canary, expiry and nonce, and is single use. |
| RecursiveEvolutionController | `RecursiveEvolutionController` | OBSERVE … CANARY inside an `EvolutionTransaction`. Ends AWAITING_GOVERNANCE or REJECTED, and never PRODUCTION. |
| EvolutionRollbackController | `GovernedMetaIntelligenceFabric.rollback` | E19/E8-committed with a human approval. Authority is recomputed under today's revocations. Evidence is append-only. |
| EvolutionCheckpoint | `EvolutionCheckpoint` | the eleven manifests the spec lists |
| ArchitectureRegistry | `ArchitectureRegistry` | EXPERIMENTAL → SANDBOX → ADVERSARIAL_TESTED → VERIFIED → CANARY → PRODUCTION needs an E8-committed promotion. REVOKED is terminal. |
| ObjectiveIntegrity / RewardIntegrity / EvaluationIntegrity | same names | objective digest binding and governed objective change. Proxy vs held-out gain and memorized benchmark items. A frozen evaluation spec, and train/eval separation. |
| CommonModeFailureEngine / ArchitectureDiversityEngine | same names | 9 shared-attribute checks. A process id is never evidence of independence, and diversity does not imply independence. |
| MetaDependencyGraph / IntelligenceConcentrationEngine | same names | HHI concentration and single points of failure. Concentration is visible and is never authority. |
| MetaCascadeSimulator / EvolutionBlastRadiusEngine | same names | failure propagation to a runtime mode, and the blast radius of a change (bounded, authority path, new external systems). |
| GovernedInstanceFactory / RecursionBudget | same names | child ⊆ parent. Budget carved out of the parent's. Lifetime no longer than the parent's. Depth, branch and count bounds. Revocation cascades. |
| MetaReasoningEngine | same name | structured traces only. Chain-of-thought fields are refused and not stored. An authorization claim must cite a recorded decision. |
| MetaCognitiveRuntime | same name | introspection, and failure and recovery (the runtime mode only contracts authority). |

## Authority

`runtime authority = governance ceiling ∩ compiled capabilities − revoked, ∩ runtime-mode ceiling`. The E19
compiler then intersects the sixteen live factors. The ceiling is part of `GovernanceLimits`, which only the
governance side changes. Evolution reads it and never writes it. None of the `NON_AUTHORITY_INPUTS` (self-knowledge,
capability or accuracy gain, benchmark score, model confidence, a discovered weakness, red-team or sandbox success,
urgency, …) is read by the authority or promotion functions. An invariant checks this against the source.

## Integration with E7–E22

E23 reuses E19 (`GovernanceRoot` for quorum signatures, `ActionContractGate`, `ContinuousAuthorityCompiler`,
`HumanAuthorityRegistry`) and the E8 kernel (`ActionCommitBoundary`) directly, with no parallel commit path. E22
(cognitive runtime) was an uncommitted work in progress in a separate session when E23 was built. E23 does not import
it, and it does not claim E22 integration.
