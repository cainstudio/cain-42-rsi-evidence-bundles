# CATCP — CAIN Autonomous Trust-Control Protocol (candidate protocol)

**Status: CAIN-42 candidate protocol.** Not an industry standard. Design for independent implementation
and conformance. Formalizes what is implemented in `cain/govcontrol/` and exercised through the real
`cain.mcp_proxy` enforcement path.

## 1. Purpose

Let an autonomous system carry a portable, machine-verifiable **control condition** — not a static
permission — whose validity depends on identity, authority, trust, assurance, policy, scope, freshness,
execution context and revocation state. Invalidation propagates to the execution boundary.

## 2. Objects

- **CATCPControlObject** (`cain.govcontrol.control.v1`) — see `schemas/catcp/control.schema.json`.
  Cryptographically bound by `control_hash`; context bound by `context_digest`; `grants_authority` is
  always `false`.
- **CATCPDecision** (`cain.govcontrol.decision.v1`) — `decision ∈ {ALLOW, DENY, REVERIFY, DEGRADE,
  QUARANTINE, REVOKE, CONTEST}` with explicit `reason_codes` and `decision_hash`.
- **CATCPLineage** (`cain.govcontrol.lineage.v1`) — parent/child control, delegator/delegatee,
  attenuation, scopes, validity, epoch, proof.

## 3. Control validity rule

```
VALID  ⇔  integrity(control)
        ∧ identity_valid ∧ authority_valid ∧ trust_valid ∧ assurance_valid
        ∧ policy_version = control.policy_reference
        ∧ context_digest(presented) = control.context_digest
        ∧ domain-state deps unchanged
        ∧ now ≤ valid_until ∧ (now − valid_from) ≤ freshness_limit
        ∧ not revoked ∧ lineage valid (child requires parent)
```

Precedence of failure: `REVOKE` > `CONTEST` > `DENY` (context/policy/lineage/authority/identity) >
`REVERIFY` (stale/dependency) > `DEGRADE` (trust) > `ALLOW`.

## 4. Delegation

`DELEGATED_AUTHORITY ≤ DELEGATOR_AUTHORITY` — child `execution_scope.capabilities`, `allowed_actions`,
`execution_scope.resources` must be subsets of the parent, `valid_until` must not exceed the parent, and
`governance_epoch` must match. A child is invalid when its parent is invalid.

## 5. Messages (state transitions)

`CONTROL_ISSUE → CONTROL_PRESENT → CONTROL_VERIFY → CONTROL_DECISION → CONTROL_EXECUTE →
CONTROL_REVALIDATE → CONTROL_DEGRADE | CONTROL_REVERIFY | CONTROL_REVOKE | CONTROL_CONTEST`.
Each message is authenticated, epoch-bound, replay-resistant (`decision_hash`/`control_hash`), and
scope-constrained.

## 6. Error semantics

Every non-ALLOW decision carries a stable reason code (`CONTEXT_MISMATCH`, `DEPENDENCY_CHANGED`,
`CONTROL_EXPIRED`, `CONTROL_STALE`, `CONTROL_REVOKED`, `DELEGATION_AMPLIFICATION`, `CONTROL_INVALID`,
`VERIFIER_CONFLICT`, …). No opaque decision path.

## 7. Security properties

P1 control cannot grant authority. P2 context substitution denies. P3 delegation cannot amplify.
P4 dependency change requires reverification. P5 revocation blocks. P6 verifier conflict is contested.
P7 child invalid when parent invalid. P8 tampered control denied.

## 8. Conformance

Vectors: `vectors/catcp/conformance_vectors.json` (9 classes: valid, expired, revoked, context mismatch,
dependency change, stale, verifier conflict, tampered, delegation amplification). Runner:
`cain.govcontrol.conformance.run_conformance` — executes each vector through the in-repo evaluator **and**
the zero-CAIN clean-room verifier `verification/govcontrol/cleanroom/verify_e27.py`, requiring agreement.
Current result: **9/9**.

## 9. Versioning & compatibility

`control.version` (integer) and `schema` string. Unknown `schema` versions are rejected (fail-closed).
Protocol version: `catcp/0.1`. Transport-agnostic (can travel alongside A2A messages and gate MCP calls).

## 10. Independent implementation target

The clean-room verifier implements this spec without importing CAIN. A full external implementer would
need: the schema, the validity rule, the delegation rule, canonical JSON profile + SHA-256, and the
vectors. The Go verifier for the E22 package (`independent/go/e22verify/`) demonstrates the cross-language
approach; a Go CATCP verifier is the next reproducibility step (not yet built).
