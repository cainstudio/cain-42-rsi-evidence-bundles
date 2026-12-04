# E26 MVP — Trust Model, Contract, and Reality Boundary

## Trust states (`cain/govtrust/objects.py`)

```
UNKNOWN → REQUESTED → VERIFIED → ACTIVE → DEGRADED → REVOKED
ACTIVE → EXPIRED
ACTIVE → CONTESTED
```

Transitions are append-only; `REVOKED` is terminal. Illegal transitions raise `ILLEGAL_TRUST_TRANSITION`.

## TrustEvaluator (explicit predicates, no score)

`evaluate(payload)` returns `VALID | INVALID | EXPIRED | REVOKED | CONTESTED` with reason codes
(`ASSURANCE_REVOKED`, `SCOPE_MISMATCH`, `EVIDENCE_STALE`, `TRUST_CONTESTED`, …). A deliberately chosen
absence of any numeric "trust score": the decision is a conjunction of explicit predicates.

Valid iff: identity ∧ authority ∧ policy ∧ proof ∧ evidence ∧ assurance ∧ level ≥ required ∧ scope covers
∧ time in validity ∧ freshness satisfied ∧ not revoked ∧ not contested.

**Authoritative revocation dominates a verifier claim.** If the revocation registry says the assurance is
revoked, a verifier claiming VALID cannot make trust valid (invariant I004).

## TrustContract (one type)

`trust_id, requester_id, subject_id, capability, action, policy_id, assurance_id, proof_id, evidence_root,
required_assurance_level, valid_from, valid_until, freshness_limit, governance_epoch, revocation_reference,
status, contract_hash`. Bound by `contract_hash`.

## TrustDecision

`decision_id, trust_id, assessment, reason_codes, input_hashes, policy_hash, contract_hash, assurance_hash,
evidence_root, verification_root, timestamp, governance_epoch, verifier_id, grants_authority=false,
decision_hash`. Traceable and replayable.

## Dependency graph (minimal, for revocation propagation)

```
Requester → TrustContract → Subject → Assurance → Evidence → Authorization → MCPGate → Execution
Assurance revoked → trust-1 REVOKED → (gate) authorization INVALID → MCPGate BLOCK
```

## Reality boundary

Reality statuses applied honestly: trust core = **IMPLEMENTED + TESTED**; MCPGate enforcement =
**INTEGRATED** (real `MCPTransparentInterceptor`, in-process); clean room = **TESTED** (same project,
not third-party); no DEPLOYED / PRODUCTION_VALIDATED claim; no numeric trust score exists to be misread.
