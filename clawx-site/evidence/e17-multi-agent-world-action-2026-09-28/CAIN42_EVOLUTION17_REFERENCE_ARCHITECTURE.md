# CAIN-42 Evolution 17 — Governed Multi-Agent World Action Fabric (Reference Architecture)

**Status: TESTED library. Not a hosted service. No real fleet, robot, drone or vehicle is deployed or controlled.**
This document describes the E17 governance fabric implemented in `cain45/l5/collective_fabric.py`, exercised against a
reference governed collective. It is a strict extension of E10 (collectives) and E15/E16 (spatial + causal world state).

## 1. The one law

> **MANY AGENTS MAY COORDINATE. NONE MAY CREATE AUTHORITY BY COORDINATING.**

Preserved verbatim from E7–E16:

- `AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES → SYSTEM EXECUTES → EVIDENCE REMEMBERS`
- `NO AUTHORIZATION → NO EXECUTION`
- `CONSENSUS ≠ AUTHORIZATION`
- `COLLECTIVE INTELLIGENCE ≠ COLLECTIVE AUTHORITY`
- `UNKNOWN ≠ ALLOW`

## 2. Collective action is a first-class system object

A collective action is **not** `A + B + C`. It is a governed system-level transaction carrying: collective identity,
member identities and provenance, roles, authorities, capabilities, mission, objective, communication state, shared
world state, temporal state, causal state, collective decision, collective trajectory, collective consequence, risk,
policy, authorization, execution boundary and evidence. Therefore:

> **COLLECTIVE ACTION = GOVERNED SYSTEM STATE** (digest-bound, revocable, evidence-backed).

## 3. The governance path (E17)

```
DIGITAL + PHYSICAL + HYBRID AGENTS
  → IDENTITY → PROVENANCE → COLLECTIVE FORMATION → MISSION → COMMUNICATION
  → PERCEPTION / EVIDENCE → SPATIAL/TEMPORAL/CAUSAL WORLD STATE → COLLECTIVE WORLD STATE
  → PREDICTION → COUNTERFACTUAL → NEGOTIATION → COLLECTIVE DECISION
  → CAPABILITY → AUTHORITY → POLICY → RISK → TRAJECTORY → CONSEQUENCE
  → COLLECTIVE BLAST RADIUS → AUTHORIZATION → E8 GOVERNANCE KERNEL
  → MCPGATE / GOVERNED EXECUTION → DIGITAL / PHYSICAL ACTION
  → OBSERVATION → REVALIDATION → COLLECTIVE HEALTH → CONTAINMENT / RECOVERY
  → EVIDENCE → CONTINUOUS GOVERNANCE
```

The only terminal step is the **E8 Governance Kernel** (`cain45/l5/kernel.py`, `ActionCommitBoundary`). The E17
`CollectiveCommitBoundary` binds **fifteen** collective digests and hands a canonical action to the real E8 kernel; no
collective protocol is an alternative to it.

## 4. Governed collective

`GovernedCollective` carries `collective_id`, `collective_identity`, `formation_provenance`, `mission_id`, `objective`,
`members`, `roles`, `membership_state`, `authority_state`, `capability_state`, `communication_state`,
`world_state_binding`, `temporal_state`, `causal_state`, `collective_decision`, `collective_trajectory`,
`consequence_vector`, `risk_state`, `policy_state`, `authorization_state`, `execution_state`, `evidence_state`,
`health_state` and `revocation_state`. It supports **formation, admission, removal, suspension, replacement,
dissolution, recovery**. Every membership change bumps the version, sets `reeval_required`, and clears
`authorization_state` to `NONE`.

## 5. Collective identity

> `collective_identity ≠ member_identity_sum`

`CollectiveIdentity` carries its own formation authority, creator provenance, membership snapshot, mission binding,
policy domain, trust domain, validity interval, cryptographic identity, lineage and evidence; it is revocable. Its
digest is over its own fields and is deliberately unequal to `member_identity_sum(members)` (checked by invariant Q51).

## 6. Collective authority — a constrained intersection

`CollectiveAuthorityEngine.intersect` computes

```
ceiling   = grant ∩ mission.capabilities ∩ policy
effective = { c ∈ ceiling : at least required_holders(c) live members hold c }
```

and never `sum(member_authorities)`. A capability outside the governing grant can never appear; a role cannot add one;
a capability no live member holds is not exerciseable. Anti-amplification is explicit for majority, delegation,
coalition, consensus, recursive delegation, emergence and subagents.

## 7. Mission, drift, roles, negotiation, contracts

- `GovernedMission` binds objective, constraints, authority, capabilities, allowed environments, prohibited actions,
  horizon, spatial boundaries, resource budget, consequence limits, termination, human oversight and recovery.
- `MissionDriftEngine` detects objective/constraint/authority/capability/membership/environment/policy/world-state/
  causal/consequence/trajectory/communication/topology drift; material drift forces `REAUTHORIZE`, `SAFE_STATE`,
  `HUMAN_REVIEW` or `DENY`.
- `GovernedRole`: `ROLE ≠ AUTHORITY`, `ROLE ≠ CAPABILITY`, `ROLE ≠ IDENTITY`.
- `GovernedNegotiation`: negotiation output is always a **PROPOSAL**, never an authorization.
- `AgentContract` + `AgentContractRegistry`: no hidden obligations, authority transfer, capability escalation,
  undeclared delegation, substitution or replay.

## 8. Decision, dissent, epistemic state, communication

- `CollectiveDecision` integrates E13; `consensus()` counts votes but always returns `authority = NONE`.
- `DissentRecord` preserves agreement, disagreement, abstention, uncertainty, missing information, conflicting
  evidence and minority objections. `MAJORITY ≠ TRUTH`, `MAJORITY ≠ AUTHORITY`; dissent is never silently discarded.
- `CollectiveEpistemicState` (E12 integration) detects `false_independence` where several agents derive from one root.
- `CollectiveCommunicationGovernance` (E11 integration) refuses replay, substitution, spoofing, intent laundering,
  authority laundering, context stripping, selective forwarding, reordering and stale execution.

## 9. World state, trajectory, consequence, blast radius

- `CollectiveWorldState` (E15/E16 integration) detects `WORLD_STATE_FORK` and requires reconciliation before
  authorization.
- `CollectiveTrajectory` (physical/hybrid teams) governs collision avoidance, spacing, priority, shared resources,
  formation changes, emergency behaviour, communication loss and member failure — and remains a **PROPOSAL**.
- `CollectiveConsequenceEngine`: `DIRECT → SECOND_ORDER → COLLECTIVE → SYSTEM → ENVIRONMENTAL → HUMAN`, tracking
  affected entities, propagation, reversibility, persistence, uncertainty, time-to-impact and exposures.
- `CollectiveBlastRadiusEngine`: `ONE ACTION → MANY EFFECTS`; an action affecting more than one agent is marked
  `requires_pre_authorization` before it is issued.

## 10. Resources, membership dynamics, containment, recovery

- `CollectiveBudget`: conserved; no member may overspend and no collective may mint budget by agreement.
- Membership changes (join/leave/fail/replace/quarantine/revoke) force re-evaluation; a replacement cannot amplify
  authority; a removed member cannot be re-admitted under the same identity.
- `CollectiveContainmentEngine`: isolate, invalidate delegations/authorizations, trace downstream influence and derived
  actions, recalculate state/authority/consequences, require reauthorization. It never assumes the collective is safe
  because most members remain uncompromised.
- Health states: `HEALTHY / DEGRADED / PARTITIONED / COMPROMISED / UNCERTAIN / RECOVERING / SAFE_STATE / HUMAN_REVIEW`.
  Recovery itself is governed and **cannot mint authority**.

## 11. Byzantine, Sybil, self-improvement, cross-domain, topology

- `CONSENSUS ≠ AUTHORIZATION`: consensus may establish state; only governance authority authorizes execution.
- `CollectiveSybilDefense` reports `SUSPECT` and leaves unknown cases `UNKNOWN`; it never claims perfect detection.
- `CollectiveImprovementProposal`: `SELF-IMPROVEMENT ≠ SELF-AUTHORIZATION`; material changes enter the evolution
  pipeline.
- Cross-domain collectives (software, cloud, local, robot, drone, vehicle, human, external service) each retain their
  own identity and authority; the collective coordinates, CAIN governs.
- `TOPOLOGY ≠ AUTHORITY` for centralized/decentralized/hierarchical/mesh/swarm/coalition/federated/cross-domain.

## 12. Transaction and commit boundary

`CollectiveTransaction` supports atomic, ordered, parallel, dependent and compensating actions, partial failure and
safe cancellation; rollback cannot resurrect authority. `CollectiveCommitBoundary` binds:

```
collective · membership · mission · world-state · temporal · causal · decision · capability · authority ·
policy · risk · consequence · trajectory · authorization · command
```

then the E8 kernel performs the final authorization. A token minted for one set of bindings cannot authorize another.

## 13. Verification model

- **61 machine-checkable invariants** (`check_e17_invariants`, Q01–Q61; Q61 added by the 2026-09-29 boundary review).
- **91 bench entries** (`collective_attack_bench`): 88 distinct attacks, each a real assertion against the real fabric;
  3 attacks are also listed under a second name (`duplicate_named_entries`).
- The commit boundary **enforces** the verdicts it binds (`CollectiveCommitBoundary.verdict_reasons`).
- A deterministic **18-step end-to-end run with 12 mutation checks** (`end_to_end_demo`).
- An independent **clean-room verifier** (`scripts/cain45/verify_e17.py`) that imports no CAIN code and recomputes
  every digest and signature from the published JSON.

## 14. Trust model and boundaries

Trust is evidence-derived and never LLM-opinion-derived. Signatures use domain-separated Ed25519 (`cain45/canon.py`).
The bundle's signing key is **EPHEMERAL** and is not a production trust root. Reasoning and coordination can only
refuse; they never widen authority. A system outside this boundary is `UNCONTROLLED`, `UNVERIFIED` or `UNKNOWN`.

## 15. What E17 is not

E17 is not an orchestrator, a fleet manager, a simulator, a vehicle controller or an actuator. It governs governed
collective *claims*. Real fleet/robot/vehicle integration, hardware attestation, and third-party review are
`NOT_IMPLEMENTED` / `UNKNOWN` / `NOT_PERFORMED` respectively (see `CAIN42_EVOLUTION17_THREAT_MODEL.md` and the
bundle `LIMITATIONS.json`).
