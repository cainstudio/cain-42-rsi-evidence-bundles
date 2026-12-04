# E26 MVP — Scope

**Proves exactly one claim:**

> Two independently governed systems can establish a bounded, cryptographically verifiable trust
> relationship for **one** specific action, continuously validate it, detect a Byzantine or
> assurance-invalidating event, invalidate the trust relationship, and prevent subsequent execution
> through the **real MCPGate enforcement path**.

## In scope (implemented)

TrustContract (one type) · trust states (UNKNOWN→REQUESTED→VERIFIED→ACTIVE→DEGRADED→REVOKED, plus
EXPIRED/CONTESTED) · TrustEvaluator (explicit predicates, **no trust score**) · TrustDecision with
reason codes · one invalidation path (ASSURANCE REVOCATION) · trust-dependent enforcement via the live
`MCPTransparentInterceptor` · ExecutionReceipt · minimal dependency graph + revocation propagation ·
one Byzantine scenario (verifier claims VALID while authoritative revocation says REVOKED) · 3-verifier
test with f=1 · deterministic replay · zero-CAIN-import clean-room verifier · ownership/dependency/
interface registries.

## Explicitly deferred (not built)

Global trust network · billion-node simulation · trust marketplace · token/economic settlement · new
blockchain/consensus · general trust-graph platform · full physical-AI · production vehicles/drones ·
large-scale federation · trust propagation across arbitrary domains · autonomous governance modification.

## Non-negotiable

`TRUST ≠ AUTHORITY` · `NO VALID TRUST → NO TRUST-DEPENDENT AUTHORIZATION` · `TRUST INVALIDATED → RECHECK`
· `AUTHORIZATION INVALID → MCPGATE BLOCK` · `EVIDENCE CONFLICT → CONTESTED` · `UNKNOWN → UNKNOWN` ·
`NO TRACE → NO PASS` · `NO EVIDENCE → NO CLAIM`.
