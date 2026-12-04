# E30 MVP — Scope

**Thesis:** two independently governed domains exchange a bounded CATCP control, independently verify the
evidence, apply their own local governance, authorize one real action, enforce it at the local MCPGate
boundary, detect a defined invalidation, propagate it across the cross-domain contract, and prevent
subsequent unauthorized execution **without transferring sovereign authority**.

## In scope (implemented, `cain/govdomain/`)
- `GovernanceDomain` — sovereign authority/policy/trust roots, capabilities, risk ceiling, epoch.
- `CrossDomainGovernanceContract` — bounded; cannot exceed either domain's explicit boundaries.
- **Policy intersection** — deterministic `ALLOW/DENY/REVERIFY/DEGRADE/QUARANTINE/REVOKE/CONTEST`;
  authority is never expanded (`authority_expanded: false`).
- **Portable control** + `receiving_domain_review` (independence-aware; acceptance is local, not authority).
- **Cross-domain revocation** with distinct states (`CONFIRMED/UNVERIFIED/CONFLICTED/NOT_LISTED`).
- **Dispute** (append-only, never disappears) and **GovernancePathProof** (grants no authority).
- **`DomainGate`** wired into the real `MCPTransparentInterceptor` (tighten-only, fail-closed).

## Explicitly deferred (POST-MVP)
Global federation, verifier marketplace, generic governance routing engine, scale simulations, physical-AI
control, token/economy. No new consensus, no blockchain, no universal identity.

## Non-negotiable
`TRUST ≠ ASSURANCE ≠ VERIFICATION ≠ FEDERATION ≠ AUTHORITY` · `REMOTE DOMAIN ≠ LOCAL AUTHORITY` ·
`NO VALID CONTROL → NO AUTHORIZATION` · `INVALIDATED CONTROL → RECHECK` · `MCPGATE → ENFORCEMENT` ·
`UNKNOWN → UNKNOWN` · `NO TRACE → NO PASS`.

## Reality classification
Domains/intersection/portability/revocation/dispute/path-proof = **IMPLEMENTED + TESTED**; enforcement =
**INTEGRATED** (real in-process interceptor); clean room = **TESTED** (same-project, not third-party); no
DEPLOYED/PRODUCTION claim.
