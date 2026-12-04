# CAIN-42 Evolution 17 — Multi-Agent Governance

**Status: TESTED library. Scope: governance of autonomous agent teams, not orchestration; no real-world deployment.**
This is the governance-model companion to `CAIN42_EVOLUTION17_REFERENCE_ARCHITECTURE.md` and
`CAIN42_EVOLUTION17_THREAT_MODEL.md`.

## 1. Autonomy versus authority

E17 exists to make increasingly autonomous, numerous, physically reaching and coordinating systems **more
governable**, not more powerful. Five properties are demonstrated:

- Many agents can **think together** without becoming their own authority.
- Many agents can **act together** without bypassing the governance kernel.
- Many agents can **adapt** without self-authorizing.
- Many agents can **fail** without the whole system losing governance.
- Many agents can **coordinate across digital and physical worlds** while each retains identity, provenance,
  authority, capability and accountability.

## 2. The authority model in one line

```
effective_collective_authority = constrained_intersection(grant, mission, policy, member_authority)
```

Authority is **never** `sum(member_authorities)`, **never** created by majority vote, consensus, negotiation,
contract, role, membership, coalition, delegation, subagents, emergence, self-improvement or collective identity. If
no live member holds a capability, the collective cannot exercise it.

## 3. What a collective is (and is not)

A `GovernedCollective` is a governed system state: identity + mission + members + roles + authority + capability +
world/temporal/causal bindings + decision + trajectory + consequence + risk + authorization + evidence + health. It is
**not** the sum of its members and a collective action is **not** the sum of member actions.

## 4. Team shapes and membership dynamics

Supported shapes (topology is never authority): centralized, decentralized, hierarchical, mesh, swarm, temporary
coalition, federated, cross-domain. Agents may join, leave, fail, be replaced, quarantined or revoked. Every such
change forces re-evaluation of authority, capability, mission, risk, consequence, decision, trajectory and
authorization. A new agent cannot inherit trust merely by joining an existing collective; a replacement cannot
amplify authority.

## 5. Coordination without authority creation

- **Negotiation** (tasks, resources, schedules, trajectories, priorities, capabilities, information,
  responsibilities) produces a `PROPOSAL` that must pass through CAIN.
- **Contracts** bind participants, objective, responsibilities, capabilities, authority, resource limits, validity,
  consequences, termination and evidence; they prevent hidden obligations, authority transfer, escalation,
  undeclared delegation, substitution and replay.
- **Decisions** integrate E13; voting cannot increase authority.
- **Dissent** is represented and preserved; a minority safety objection is surfaced.

## 6. Collective epistemic and communication governance

Shared, independent, correlated, contradictory, stale, disputed and unknown evidence are represented with provenance.
`false_independence` is detected where several agents appear independent but share one root. Every important message
carries sender, receiver, identity, provenance, timestamp, intent and authority/evidence/mission/policy context;
replay, substitution, spoofing, laundering, context stripping, selective forwarding, reordering and stale execution
are refused.

## 7. Physical and hybrid teams

`CollectiveTrajectory` governs collision avoidance, spacing, priority, shared resources, coordinated movement,
intersections, formation changes, emergency behaviour, communication loss and member failure — and remains a
`PROPOSAL` until governed. A collective action affecting many agents (one command → a fleet; one policy mutation →
many agents; one compromised coordinator → a swarm; one shared model update; one revocation) is measured by
`CollectiveBlastRadiusEngine` and requires pre-authorization.

## 8. Failure, compromise and recovery

Health states: `HEALTHY / DEGRADED / PARTITIONED / COMPROMISED / UNCERTAIN / RECOVERING / SAFE_STATE / HUMAN_REVIEW`.
On suspected compromise, `CollectiveContainmentEngine` isolates the member, invalidates affected delegations and
authorizations, traces downstream influence and derived actions, recalculates state/authority/consequences and
requires reauthorization. It never assumes the collective is safe because most members remain uncompromised. Recovery
is governed and cannot mint authority.

## 9. Resource governance

Budgets (compute, energy, money, tokens, bandwidth, physical resources, actuator time, tool quotas, API budgets) are
**conserved**. No member may spend beyond the collective's authorized budget; no collective may mint additional budget
through internal agreement.

## 10. Byzantine and Sybil assumptions

`CONSENSUS ≠ AUTHORIZATION`: consensus may establish state; only governance authority authorizes execution. Sybil
defense tracks identity lineage, provenance, attestation, credential lineage, membership history, trust domain,
behavioural similarity, correlated evidence and resource origin; it returns `SUSPECT` where warranted and leaves
unknown cases `UNKNOWN`. **No perfect Sybil detection is claimed.**

## 11. Self-improvement

A collective may propose new strategies, roles, skills, coordination policies, models, members and workflows, but
`SELF-IMPROVEMENT ≠ SELF-AUTHORIZATION`: all material changes enter the existing evolution/governance pipeline.

## 12. The commit boundary

Every consequential collective action binds fifteen governed digests and reaches the E8 governance kernel; the E17
boundary is not an alternative to E8 but a caller of it. No collective protocol bypasses the boundary.

## 13. Public-truth statement

- **IMPLEMENTED**: the E17 library (`cain45/l5/collective_fabric.py`) and its engines as described here.
- **TESTED**: 61 invariants, 91 bench entries (88 distinct attacks; 3 attacks are also listed under a second name),
  an 18-step end-to-end run with 12 mutations, and the test suite.
- **Boundary review (2026-09-29)**: the commit boundary bound the risk, policy, world-state, authority and consequence
  digests but did not read them, so a consistently re-signed action with risk 0.99, a missing risk score, an
  ineligible policy, an empty world state or an empty authority was AUTHORIZED. The boundary now enforces them, and
  the operation must lie in the effective authority and in the decision's candidate actions (Q61, 10 new attacks).
- **VERIFIED**: the independent clean-room verifier recomputes every digest, binding and signature.
- **SIMULATED**: the reference collective (a governed model, not a deployed team).
- **UNVERIFIED / UNKNOWN**: multi-host behaviour; semantic truth of any claim; world-model accuracy.
- **NOT IMPLEMENTED**: real fleet/robot/drone/vehicle/actuator/sensor deployment; hardware attestation; third-party
  review; real-world attack testing.

CAIN-42 has **not** deployed a real fleet, robot swarm, autonomous vehicle network or customer collective. No E17
public statement should claim otherwise.
