# CAIN-42 Evolution 20 — Reference Architecture

```
AGENT → COLLECTIVE → ORGANIZATION → INSTITUTION → MISSION → ECONOMIC / RESOURCE ACTIVITY →
CROSS-INSTITUTION COORDINATION → REAL-WORLD EFFECT
```

E20 governs machine-native institutions, not only agents and actions. The core law is **AUTONOMOUS ORGANIZATION ≠
AUTONOMOUS AUTHORITY**: a collective can grow more capable, coordinated, wealthy or reputable, and none of that can
widen its authority. Code: `cain45/l5/institution_fabric.py` (fabric), `cain45/l5/institution_evidence.py` (bench,
invariants, end-to-end, mutation self-test, scale simulation).

## Authority is computed, never stored

```
institution authority = constitution boundary ∩ founding authority ∩ parent institution ∩ autonomy-state ceiling
                        (∩ emergency set while an emergency is active)
member authority      = (admission grant ∪ live delegations, each ∩ the delegator's own authority)
                        ∩ institution authority ∩ parent agent (for a spawned child)
cross-institution     = relationship scope ∩ grantor's live authority ∩ grantee member's authority
federation            = ∩ of every member institution's authority; policy = ∪ of their constraints
```

Membership count, votes, consensus, reputation, trust, wealth, resource balance, market wins, rewards, capability,
model and centrality are **not parameters** of any authority function (`NON_AUTHORITY_INPUTS`; a unit test checks the
signatures).

## Layering (reuse, not duplication)

| Layer | Reused from | How |
|---|---|---|
| Lineage | E19 `StateLineage` | every institutional event is a hash-chained governed state record |
| Constitutional quorum | E19 `GovernanceRoot` | k-of-n constitutional keys, proposer excluded; state escalation to AUTONOMOUS+, constitutional mutation, governed widening, recovery and dissolution need it |
| Memory poisoning | E19 `MemoryPoisoningDetector` | institutional memory quarantines injected instructions |
| Action gate | E19 `ActionContractGate` | each institutional action becomes a sixteen-field E19 contract; the member's institutional authority is the `collective_constraints` factor of the sixteen-factor compiler |
| Commit | E8 `ActionCommitBoundary` | AUTHORIZED means E8 committed |

## The commit path

`InstitutionExecutionGate.execute` evaluates E20's own verdicts: the institution is alive and not contained, its
constitution is intact, the member is live (identity, credential, delegation, expiry), the capability is in the
computed authority (or the cross-institution scope), any cited contract is active and covers the action, risk is
known and below threshold, and the source is not a simulation. Then E19 judges the contract, and only then does E8
commit. A token passed in never skips a verdict, and verdicts are re-run after the token is issued (TOCTOU).

## Components

Identity + passport + founding grant · constitution (frozen; mutation needs a quorum and cannot exceed the founding
authority) · organization graph (typed views: role, membership, delegation, authority, capability, resource; cascading
revocation; retired ids) · 11-state autonomy machine with ceilings · conserved resource ledger (signed mints, custody,
nonces, escrow, freeze, rebuild-from-chain) · economic gate (12 bindings; SIMULATED settlement) · contracts (11
fields, two signatures, 7 bindings) · negotiation (signed, hash-linked, single-use offers) · agent creation (7
independently bounded inheritance dimensions, signed birth certificate) · termination / dissolution (governed
cascades, signed receipts, tombstones) · institutional memory · reputation · market simulation · incentives ·
diplomacy / federation · bounded trust graph · collusion signals · power observability · blast radius · court ·
audit · supply chain · digital twin · 15-stage institutional control loop · governed evolution · recovery.
