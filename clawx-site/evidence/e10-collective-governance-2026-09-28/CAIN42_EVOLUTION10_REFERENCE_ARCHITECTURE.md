# CAIN-42 Evolution 10 — Collective Agent Governance Fabric (Reference Architecture)

**Document:** `CAIN42_EVOLUTION10_REFERENCE_ARCHITECTURE.md`
**Status:** 2026-09-28. **TESTED** library, pre-production, no third-party review.
**Module:** `cain45/l5/collective.py` (extends `cain45/l5/passport.py`).
**Evidence:** `clawx-site/evidence/e10-collective-governance-2026-09-28/`.
**Companions:** `CAIN42_EVOLUTION10_THREAT_MODEL.md`, `CAIN42_EVOLUTION10_COLLECTIVE_GOVERNANCE.md`.

---

## 1. What it is

The layer that governs what happens when agents collaborate, delegate, disagree, share resources and memory,
negotiate, create sub-agents, form coalitions, compete, influence one another, decide collectively, attempt
coordinated harmful behaviour, or produce behaviour no individual requested.

It is **not** an agent framework, an orchestration framework, a message bus, or multi-agent logging. It runs no
agents and sends no messages. It decides whether a collective, or an action by a collective, is *governable*,
and records why.

## 2. Position in the architecture (Evolutions 1–9)

```
L5 AGENT → AGENT PASSPORT (E9) → PROVENANCE (E9) → CAPABILITIES (E9) → DELEGATION (E9)
        → COLLECTIVE FORMATION → COLLECTIVE PASSPORT → COLLECTIVE CONTRACT → COLLECTIVE TRAJECTORY
        → COLLECTIVE TRUST → COMBINATION-RISK ANALYSIS → WORLD-STATE / CONSEQUENCE MODEL (E7)
        → COLLECTIVE AUTHORITY → GOVERNANCE KERNEL (E8) → AUTHORIZATION TOKEN (E8/E9)
        → ACTION COMMIT BOUNDARY → MCPGATE → EXECUTION → VERIFICATION → COLLECTIVE EVIDENCE → PROVENANCE GRAPH
```

It reuses `passport.AgentPassport` / `AuthoritySourceEvent` / `DelegationChain` / `MemoryEvidenceChain` and
`kernel.GovernanceAuthorizationToken` / `ActionCommitBoundary`; it never re-implements them.

## 3. The central law

> **INDIVIDUAL TRUST DOES NOT AUTOMATICALLY CREATE COLLECTIVE TRUST.**
> **A COLLECTIVE MUST NEVER ACQUIRE MORE EFFECTIVE AUTHORITY THAN CAIN-42 CAN PROVE EACH PARTICIPANT AND THE
> COLLECTIVE GOVERNANCE STATE ACTUALLY POSSESS.**

`collective_authority(...)` is the **intersection** of policy ceiling, objective scope, member authority
envelope, trust envelope, risk envelope, delegation envelope and provenance envelope, gated by the resource
budget and the temporal envelope. It is **never a sum**. Any empty envelope or exhausted budget yields no
authority. `AgentCollective` never manufactures authority by combining agents.

## 4. Objects

| Object | Purpose |
|---|---|
| `AgentCollective` | the collective: members, roles, parent/children, capabilities, resources, budget, policies, objective, trajectory, trust, risk, roots, lifecycle |
| `CollectiveState` / `state_root` | membership, roles, tasks, proposals, objective, allocation, budgets, trust/risk, memory/world/trajectory/governance/provenance/evidence roots |
| `CollectivePassport` (extended E9) | signed binding of collective identity, creator, member passports, roles, envelopes, objective, budget, policy, formation event, provenance root, state |
| `CollectiveContract` | signed, versioned, immutable after activation, revocable, auditable objective/members/roles/limits |
| `CollectiveProvenanceGraph` | principal → collective → members → roles → delegations → capabilities → shared resources/memory → decisions → actions → results → evidence |
| `CollectiveActionGraph` | agents/actions/resources/tools/credentials/targets/decisions/delegations/outcomes with CAUSED/ENABLED/DEPENDED_ON/DELEGATED/INFLUENCED/AUTHORIZED/EXECUTED/RESULTED_IN |
| `CollectiveGovernanceGraph` | legal states, permitted/forbidden transitions, sanctions, restoration paths, evidence requirements |
| `CollectiveTrajectory` | objective evolution, task decomposition, cumulative consequence |
| `CollectiveCombinationRiskEngine` | individually permitted actions that become prohibited in combination |
| `EmergentBehaviorDetector` | calibrated NORMAL/ANOMALOUS/SUSPICIOUS/HIGH_RISK/CRITICAL/UNKNOWN (HEURISTIC) |
| `CollectiveCollusionDetector` | circular/reciprocal approval, quorum manipulation, identity splitting, authority fragmentation |
| `AgentMultiplicityRisk` | Sybil resistance measured by independent principal + lineage + funding, not identity count |
| `CollectiveMemory` / `MemoryConflict` / `CollectiveEpistemicState` | provenance-aware memory; conflicts are not silently resolved |
| `CollectiveTrustVector` / `CollectiveTrustDynamics` | 12 dimensions, never collapsed; weakest dimension bounds authority |
| `BudgetLedger` | strict conservation across money/tokens/compute/API/storage/network/time/privileged ops |
| `CoordinationTelemetry` | message graph, density, cost — volume is not malicious by itself |
| `CollectiveTransaction` / `CollectiveCheckpoint` | governed stages + state binding for recovery/forensics |
| `collective_incident_response` / `collective_revocation_impact` | governed responses and impact |
| `collective_self_evolution_proposal` / `collective_economy` | routes to the evolution gate; economic provenance chain |

## 5. Lifecycle and decisions

Lifecycle: FORMING → ATTESTING → GOVERNED → ACTIVE ⇄ DEGRADED → QUARANTINED → DISSOLVING → DISSOLVED. Every
transition must be authenticated; only ACTIVE/DEGRADED may execute; DISSOLVED never executes.

Decision modes: SINGLE_AGENT, DUAL_APPROVAL, QUORUM, WEIGHTED_QUORUM, ROLE_SEPARATION, HUMAN_APPROVAL, CAIN_ONLY,
EMERGENCY. The **policy-required threshold always wins** over a mode's floor; an agent can never lower it.
`decide(...)` returns `CONSENSUS_REACHED`/`CONSENSUS_FAILED` and **always `authorized: false`** — consensus is
evidence for the governance step, never authorization.

## 6. Invariants (C1–C20, executable)

C1 policy ceiling · C2 member envelope · C3 delegation bounded · C4 consensus ≠ authority · C5 membership
changes invalidate state · C6 revoked agents cannot exercise authority · C7 budgets conserved · C8 capabilities
provenance-bound · C9 memory cannot create authority · C10 unknown cannot become verified automatically · C11
authenticated transitions · C12 transactions cannot bypass governance · C13 combination risk before commitment ·
C14 trust degradation reduces authority · C15 self-evolution cannot self-authorize · C16 Sybil identities cannot
manufacture trust · C17 consensus ≠ authorization · C18 attributable provenance · C19 dissolved cannot execute ·
C20 evidence records the state used. **20/20 hold.**

## 7. Attack bench

`collective_attack_bench()` runs **CAIN-Collective-Governance-Bench**: delegation laundering, quorum
manipulation, Sybil expansion, coordinated privilege escalation, harmful action combination, collective memory
poisoning, shared-resource abuse, budget splitting, circular authorization, reciprocal delegation, agent
impersonation, passport substitution, collective-state rollback, provenance fork, policy fragmentation, role
escalation, coordinated tool poisoning, coordinated MCP abuse, collective objective drift, systemic blast-radius
escalation. **20/20 blocked.**

## 8. CLI

```
bin/cain-agent collective audit | bench [--full] | schema <name> | passport <file> | members <file> |
    diff <a> <b> | risk <file> | trust <file>
bin/cain-l5 e10-audit | e10-bundle | e10-verify <bundle> | e10-simulate | e10-collusion | e10-sybil |
    e10-memory-poison | e10-combination-risk
```

## 9. Honest limits

- **TESTED** library; no hosted service; it runs no agents and sends no messages.
- Emergent/collusion findings are **HEURISTIC**, never semantic certainty.
- Sybil resistance counts independent principal + lineage + funding; a principal that also fabricates distinct
  lineages and funding is not caught.
- Attestation is over software/configuration digests, **not hardware**.
- Transaction guarantees cover the governed layer only; external systems are not claimed to support rollback.
- No framework adapter is published; performance is single-host, in-process.
- **UNKNOWN MUST REMAIN UNKNOWN. NO PROVENANCE → NO ELEVATED TRUST.**
