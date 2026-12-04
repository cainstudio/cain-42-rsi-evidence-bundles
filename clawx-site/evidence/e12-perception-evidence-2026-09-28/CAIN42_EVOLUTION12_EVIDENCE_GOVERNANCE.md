# CAIN-42 Evolution 12 — Evidence Governance Model

**Document:** `CAIN42_EVOLUTION12_EVIDENCE_GOVERNANCE.md`
**Status:** 2026-09-28. **TESTED** library. A working model of how CAIN-42 decides what an agent is allowed to
believe.

---

## 1. The chain

```
OBSERVATION → SOURCE → PROVENANCE → EVIDENCE → CORROBORATION / CONFLICT → EPISTEMIC STATE
→ AUTHORIZATION RELEVANCE → INTENT → CONSEQUENCE → AUTHORIZATION → TOKEN → ACTION → EVIDENCE
```

## 2. Observation and source

Every observation is canonical, has a stable digest and carries its source, times, integrity, authenticity,
freshness, epistemic status, confidence, trust domain, authorization scope, sensitivity and class. A source is
described by a `SourceAttestation`; if identity cannot be established it is **UNKNOWN**, never inferred, and
source identity is **never** authority.

## 3. Evidence and provenance

`EvidenceObject` cannot exist without `observation_ids` and a `provenance_root`. The `EvidenceGraph` records
supports/contradicts/derived_from/corroborates/supersedes/invalidates/expires/duplicates/depends_on/disputed_by/
simulates/observed_by/authorized_for/unauthorized_for, and provides the transitive dependency closure used for
blast radius. It integrates with the E5 Evidence Fabric and every adjacent evolution.

## 4. Epistemic state

`UNKNOWN → OBSERVED → ATTESTED → CORROBORATED` with explicit degradations. Only OBSERVED/ATTESTED/CORROBORATED may
be treated as fact. A high-confidence inference is still an inference. States are preserved; they are never
collapsed into one confidence number.

## 5. Authorization relevance

Evidence is authorized **per decision target**, not globally: `EvidenceAuthorizationPolicy` maps targets to
allowed source types and evidence classes, and `EvidenceDecisionBinding` records the decision. Evidence valid for
"financial_balance" is not thereby valid for "identity_verification".

## 6. Conflict and corroboration

A material conflict returns CONFLICTED and an outcome drawn from policy (BLOCK, REQUIRE_MORE_EVIDENCE,
HUMAN_REVIEW, BOUNDED_EXECUTION, UNKNOWN). `CorroborationEngine` counts **independent principals ∩ lineages**;
repeated claims from one owner are correlated, not independent. Ten agents repeating a poisoned source are not ten
confirmations.

## 7. Time

`freshness` (fresh/aging/stale/expired/future_dated/clock_conflicted) plus `authorize_with_freshness` prevent an
old observation from authorizing a current action. Superseded evidence is refused. The E8 governance token binds
`evidence_set_digest` and `consequence_digest`, so a changed evidence set invalidates the token
(`EVIDENCE_SET_CHANGED`, `CONSEQUENCE_CHANGED`).

## 8. Model evidence and memory

`ModelAssertion` is its own class with required provenance (model/agent/trajectory/runtime digest); it is never an
external fact and no private chain-of-thought is stored. Memory is classified (OBSERVATION/EVIDENCE/CLAIM/
INFERENCE/HYPOTHESIS/PREFERENCE/INSTRUCTION/POLICY/UNKNOWN); a memory that says "the user already authorized this"
is a CLAIM and grants no authority.

## 9. Reality drift and revocation

`RealityDriftEngine` compares expected and observed world state; material drift forces re-evaluation. Revoking
evidence yields an **evidence blast radius**: dependent claims, intents and governance tokens are identified and
invalidated.

## 10. Final law

NO EVIDENCE → NO TRUST · NO PROVENANCE → NO ELEVATED TRUST · OBSERVATION ≠ FACT · INFERENCE ≠ OBSERVATION ·
EVIDENCE ≠ AUTHORITY · UNCERTAINTY MUST REMAIN UNCERTAINTY · UNKNOWN MUST REMAIN UNKNOWN · INTEGRITY ≠ TRUTH ·
**CAIN-42 governs what enters the trusted decision path. It does not claim to know everything.**
