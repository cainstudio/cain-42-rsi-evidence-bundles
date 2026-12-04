# E27 — Byzantine Autonomous Agent Trust-Control Protocol (CATCP) — Executive Summary

## The problem

Autonomous agents cannot safely operate at scale if authorization is a static permission issued once and
trusted indefinitely. An agent's identity, authority, model, tools, runtime, policy, assurance,
dependencies, environment and risk all change after authorization.

## The E27 proposition

> Autonomous permission becomes a portable, cryptographically bound **control condition** that remains
> valid only while its required governance conditions remain valid.

```
IDENTITY → AUTHORITY → TRUST → ASSURANCE → PROOF → CATCP CONTROL → INDEPENDENT VERIFICATION →
AUTHORIZATION → MCPGATE → EXECUTION → OBSERVATION → REVALIDATION → ALLOW/DEGRADE/REVERIFY/REVOKE
```

CATCP sits **around** MCP and A2A — it does not replace them. `A2A` = agent↔agent, `MCP` = agent↔tool/data,
`CATCP` = governance/trust/assurance/authorization control.

## What was actually built (E27 MVP)

`cain/govcontrol/` — a portable `CATCPControlObject` with cryptographically bound references to identity,
authority, capability, intent, policy, trust, assurance, proof, evidence, risk constraints, execution
scope, validity, freshness, epoch, revocation and **execution context**; a `CATCPDecision` evaluator with
explicit reason codes; one invalidation path; attenuation-safe delegation; lineage; authorization
blast-radius; and a tighten-only gate wired into the **real** `MCPTransparentInterceptor`.

**Continuous control validity** is the core mechanism: `evaluate_control` returns
`ALLOW | DENY | REVERIFY | DEGRADE | QUARANTINE | REVOKE | CONTEST` as a conjunction of identity ∧ authority
∧ trust ∧ assurance ∧ policy ∧ scope ∧ freshness ∧ execution-context ∧ revocation. If any required
condition fails, the control is invalid and the real enforcement boundary blocks execution.

## Evidence (machine-verifiable)

| Check | Result |
|---|---|
| E27 tests | **24 passed** (`tests/test_cain42_e27c_control.py`) |
| Invariants I001–I015 | **15/15 hold** |
| Attack lab | **12/12 contained** (agent/model/tool/resource substitution, delegation amplification, dependency change, revocation, verifier conflict, tamper, bypass, stale) |
| Clean-room verifier (`verify_e27.py`, zero CAIN imports) | **VALID**; rejects tamper, context substitution, revocation |
| Acceptance matrix | **28 criteria, COMPLETE** |
| Blast radius | `assur-1 → trust-1 → ctrl-child → exec-1` |
| Real MCPGate | valid control → ALLOW; revoked → DENIED |

## Reality classification (E24 boundary)

`control core = IMPLEMENTED + TESTED`; `MCPGate enforcement = INTEGRATED (real in-process interceptor)`;
`clean room = TESTED (same project, not third-party)`; `delegation/lineage/blast-radius = IMPLEMENTED + TESTED`.
No DEPLOYED / PRODUCTION_VALIDATED claim. No new consensus, no blockchain, no token.

## Strategic framing

`E22 VERIFY → E23 ASSURE → E24 DEFEND → E25 INTEROPERATE → E26 TRUST → E27 CONTROL`.

Potential mechanism candidates (engineering classification only, **no legal conclusion**, prior art
adjacent and crowded — see `docs/e24/E24_IP_FORENSIC_LEDGER.md`): continuously conditioned authorization;
portable governance control objects; context-bound authorization; trust/assurance-bound execution;
authority-attenuated autonomous delegation; dependency-driven authorization invalidation; control lineage;
authorization blast-radius. Each is a *combination* of known ideas; only the integrated chain is
potentially differentiated, and that must withstand external reproduction before any claim is made.
