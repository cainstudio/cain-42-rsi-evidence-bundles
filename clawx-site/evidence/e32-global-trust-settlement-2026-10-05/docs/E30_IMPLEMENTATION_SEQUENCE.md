# E30 — Implementation Sequence & Phase Dependency Constitution

**Governing rule:** no phase may consume an unvalidated upstream contract. No downstream implementation
claim without a valid upstream; upstream change invalidates downstream evidence and forces revalidation.

## Phases (dependency order)
`P00 baseline → P01 scope/resource/ownership → P02 canonicalization → P03 domain+contract → P04 CATCP
control → P05 verification → P06 governance decision → P07 authorization binding → P08 MCPGate → P09 real
execution → P10 revocation → P11 failure atomicity → P12 race engine → P13 Byzantine/dispute → P14
replay/path-proof → P15 clean-room → P16 conformance → P17 security/chaos → P18 traceability/evidence →
P19 final validation → P20 freeze`.

Machine-readable: `artifacts/e30/mvp/E30_PHASE_DEPENDENCY_GRAPH.json` (acyclic, with per-phase owner,
inputs, outputs, blocking gate, revalidation scope, and honest status).

## Implemented status (evidence-based)
P00–P14, P17–P20 = **PASSED**. P15 clean-room = **PARTIAL** (Python zero-CAIN re-implementation only; no
cross-language domain verifier). P16 conformance = **PARTIAL** (single-language). Absolute gates
G01–G15 = PASSED; **G16 reproducible evidence = PARTIAL** (same-project clean room). The resulting claim
is narrowed accordingly.

## Blocking gates G01–G16
deterministic serialization · valid cross-domain contract · valid CATCP control · independent verification ·
sovereign local governance · atomic authorization commit · real MCPGate enforcement · real execution ·
revocation · failure atomicity · race safety · replay safety · no authority amplification · no MCPGate
bypass · complete traceability · evidence reproducibility.

## Revalidation
A change to canonical hashing, authorization binding, MCPGate integration, revocation semantics, control
binding, failure atomicity, race scheduling, or the public protocol spec invalidates all downstream
evidence (P02–P20 as applicable) and requires re-run. Old evidence is retained as historical, never deleted.

## Failure propagation
Upstream failure blocks dependents; **INCONCLUSIVE is not PASS**; a timeout is INCONCLUSIVE; a
non-idempotent UNKNOWN execution is never converted to NOT_EXECUTED without evidence; no phase creates a
dependency cycle (defect → remediate upstream → invalidate downstream → re-run).

## Applied
The race engine (P11/P12) found and fixed two real defects during this work (a standing MCPGate ALLOW
surviving authorization invalidation, and dispute not blocking) — the sequence behaved as intended.
