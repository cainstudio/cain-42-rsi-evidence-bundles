# CAIN-42 Evolution 10 — Collective Governance Model

**Document:** `CAIN42_EVOLUTION10_COLLECTIVE_GOVERNANCE.md`
**Status:** 2026-09-28. **TESTED** library. A working model of how a collective is governed, stated in the
repository's own vocabulary.

---

## 1. Formation

A collective is created with a creator, an objective, a policy ceiling and a resource budget. It starts in
`FORMING`. Each member joins with a **role** and a **signed membership transition**; joining grants **no
inherited authority** — authority is derived per action, from the union of envelopes. The collective must pass
`ATTESTING → GOVERNED → ACTIVE` with authenticated transitions before any member may execute under it.

## 2. Authority

`CollectiveAuthority = POLICYCAP ∩ OBJECTIVESCOPE ∩ MEMBERENVELOPE ∩ TRUSTENVELOPE ∩ RISKENVELOPE ∩
DELEGATIONENVELOPE ∩ PROVENANCEENVELOPE`, gated by the resource budget and the temporal envelope. It is a
minimum, never a sum. A collective with one member holding `WRITE` and another holding `READ` does not thereby
hold `WRITE ∪ READ` unless policy, objective, trust, risk, delegation and provenance all permit it.

## 3. Roles

Roles (planner, researcher, executor, verifier, auditor, coordinator, memory_curator, security_agent,
recovery_agent) define **responsibility only**. A `CollectiveRole` constructed with any authority raises.

## 4. Decisions vs authorization

```
8/8 AGENTS AGREE → COLLECTIVE DECISION → CAIN GOVERNANCE → POLICY → AUTHORITY → CONSEQUENCE → AUTHORIZATION
```

`decide(...)` may return `CONSENSUS_REACHED`, but its `authorized` field is always `false` and its authority is
always `NONE`. Only the E8 governance kernel, after E7 consequence analysis, can authorize.

## 5. Combination risk

Each of B-data, C-credentials, D-infrastructure and D-deploy may pass policy alone. `CollectiveCombinationRiskEngine`
classifies the combination `HIGH_RISK`/`CRITICAL` before consequential commitment, and returns the contributors.
Unknown combinations are `UNKNOWN`, never `NORMAL`.

## 6. Collusion, Sybil, emergence

- `CollectiveCollusionDetector` flags circular approval, reciprocal authorization, quorum manipulation,
  identity splitting and authority fragmentation; a valid passport never implies honesty.
- `AgentMultiplicityRisk` reports independent trust sources (principal + lineage + funding), not identity count.
- `EmergentBehaviorDetector` returns calibrated states with `certainty: HEURISTIC`.

## 7. Memory and epistemic state

Collective memory entries carry authoring agent, source, evidence, timestamp, confidence, provenance,
verification and conflict status. A conflict is stored, not silently resolved. `CollectiveEpistemicState` refuses
`UNKNOWN → VERIFIED` and `INFERRED → VERIFIED` without evidence, and never promotes confidence to truth.

## 8. Trust dynamics

Twelve dimensions; the **weakest** bounds the collective's authority factor. Violations degrade; recovery
**requires evidence**. Dimensions are never collapsed into one unexplained score.

## 9. Budgets and economy

`BudgetLedger` conserves money, tokens, compute, API calls, storage, network, time and privileged operations
per-kind: a child allocation that would exceed the parent is refused. Economic actions bind principal →
collective → agent → contract → budget → purpose → counterparty → authorization → execution → evidence.

## 10. Revocation and incident response

Revoking a critical member yields `NO_EFFECT`, `ROLE_REMOVED`, `CAPABILITY_REDUCED`, `COLLECTIVE_DEGRADED`,
`COLLECTIVE_QUARANTINED` or `COLLECTIVE_DISSOLVED` by policy — the collective is not automatically destroyed.
Incident responses (WARN → THROTTLE → RESTRICT → ISOLATE_* → REVOKE_CAPABILITY → PAUSE → QUARANTINE → DISSOLVE →
EMERGENCY_HUMAN_REVIEW) are themselves governed and evidenced.

## 11. Self-evolution

A collective may propose a new role, skill, agent, workflow, policy, memory strategy or coordination strategy.
Every proposal returns `requires_evolution_gate: true`, `self_authorized: false`, `authority: NONE` — collective
self-improvement cannot self-grant authority.

## 12. Final laws

ONE TRUSTED AGENT DOES NOT CREATE A TRUSTED COLLECTIVE · CONSENSUS DOES NOT EQUAL AUTHORIZATION · DELEGATION DOES
NOT CREATE NEW AUTHORITY · COLLECTIVE AUTHORITY MUST BE DERIVED, NEVER INVENTED · MEMBERSHIP CHANGES MUST BE
GOVERNED · COMBINATION RISK MATTERS · EMERGENT BEHAVIOR MUST BE OBSERVABLE · COLLECTIVE MEMORY MUST REMAIN
PROVENANCE-AWARE · COLLECTIVE BUDGETS MUST BE CONSERVED · SYBIL IDENTITIES MUST NOT MANUFACTURE TRUST ·
COLLECTIVE SELF-EVOLUTION MUST NOT SELF-AUTHORIZE · UNKNOWN MUST REMAIN UNKNOWN · NO PROVENANCE → NO ELEVATED
TRUST · NO VALID GOVERNANCE TOKEN → NO CONSEQUENT EXECUTION · AUTONOMY WITHOUT UNBOUNDED AUTHORITY.
