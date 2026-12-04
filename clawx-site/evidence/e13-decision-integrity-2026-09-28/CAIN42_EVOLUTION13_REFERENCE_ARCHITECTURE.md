# CAIN-42 Evolution 13 — Governed Cognition & Decision Integrity (Reference Architecture)

**Document:** `CAIN42_EVOLUTION13_REFERENCE_ARCHITECTURE.md`
**Status:** 2026-09-28. **TESTED** library, pre-production, no third-party review.
**Module:** `cain45/l5/decision.py` (E8 token gains decision/policy/authority/risk/intent bindings).
**Evidence:** `clawx-site/evidence/e13-decision-integrity-2026-09-28/`.
**Companions:** `CAIN42_EVOLUTION13_THREAT_MODEL.md`, `CAIN42_EVOLUTION13_DECISION_GOVERNANCE.md`.

---

## 1. Position

E13 sits between E12 (perception/evidence) and E8 (execution) and governs **how a decision is formed**.

```
E12 EVIDENCE -> E11 INTENT -> E13 GOVERNED COGNITION -> E7 CONSEQUENCE -> E10 COLLECTIVE -> E9 IDENTITY
-> E8 KERNEL -> GOVERNANCE TOKEN -> MCPGATE -> EXECUTION -> EVIDENCE FABRIC
```

> **REASONING MAY PROPOSE. EVIDENCE MUST SUPPORT. POLICY MUST CONSTRAIN. AUTHORITY MUST AUTHORIZE.
> CAIN-42 MUST DECIDE. MCPGATE MUST ENFORCE. EVIDENCE MUST REMEMBER.**
> **NO VALID DECISION → NO AUTHORIZATION → NO EXECUTION. REASONING ≠ AUTHORITY. REASONING CANNOT INCREASE
> AUTHORITY.**

## 2. Separation of concerns

`MODEL REASONING` (proposal/recommendation/plan/prediction/argument) is kept separate from `GOVERNED DECISION`,
`AUTHORIZATION` and `EXECUTION`. A model can never manufacture authority through reasoning.

## 3. Objects

| Object | Purpose |
|---|---|
| `GovernedDecision` | canonical signed decision binding agent/principal/trajectory/intent/objective/context/evidence/policy/authority/consequence/risk/candidate-action digests, state, reason codes, constraints, review/escalation, expiry, nonce, trajectory sequence |
| `DecisionBasis` | verifiable inputs (facts, policy/authority constraints, risk, consequence, system/temporal/resource conditions); model opinion/confidence/narrative kept **separate** and never authority |
| `CandidateActionSet` | candidates with ALLOW/DENY/DEFER/HUMAN_REVIEW/CONSTRAIN/REPLAN dispositions |
| `GovernancePolicyCompiler` | compiles high-level policy into deterministic constraints; POLICY vs POLICY_INTERPRETATION vs POLICY_ENFORCEMENT kept distinct |
| `PolicyConflictEngine` | deterministic, documented precedence (revocation-overrides, human-constraint-overrides, deny-overrides, narrower-scope, shorter-TTL, stricter-bound); never silently chooses |
| `DecisionProvenanceGraph` | SOURCE→OBSERVATION→EVIDENCE→CONTEXT→INTENT→OBJECTIVE→CANDIDATE→RISK→CONSEQUENCE→POLICY→AUTHORITY→DECISION→AUTHORIZATION→ACTION |
| `DecisionTrace` | compact machine-readable record for deterministic replay; no private chain-of-thought |
| `DecisionDriftEngine` | material input change → STALE → REQUIRE_RE_ADJUDICATION |
| `DecisionReplayCache` | nonce + monotonic trajectory sequence + state-root binding |
| `CounterfactualDecisionEngine` | bounded deterministic alternatives with assumptions/uncertainty |
| `DecisionManipulationSignals` | evidence-based manipulation signals (never a mind-read) |
| `GovernedDecisionFabric` | constructs and adjudicates; runs the explicit state machine; fails closed |

## 4. State machine

DRAFT → EVIDENCE_PENDING → CONTEXT_PENDING → POLICY_PENDING → AUTHORITY_PENDING → RISK_PENDING →
CONSEQUENCE_PENDING → PROPOSED → ADJUDICATING → ALLOWED / DENIED / DEFERRED / CONDITIONALLY_ALLOWED, with
CONFLICTED/ESCALATED branches and EXPIRED/REVOKED/SUPERSEDED endings. No implicit transitions; every transition
records actor, cause, previous/new state and the evidence/policy/decision digests.

## 5. Authority

`effective_authority(...)` is the **intersection** of the identity/delegation/policy/trust/context/resource/risk/
trajectory/budget/time/collective/principal envelopes; `reasoning_cannot_increase_authority` refuses an expansion.

## 6. Binding & replay

The E8 token binds `decision_digest`, `intent_digest`, `evidence_set_digest`, `policy_digest`,
`authority_digest`, `consequence_digest`, `risk_digest` (plus the earlier passport/BOM/capability bindings). If any
material digest changes, the token is invalid (`DECISION_CHANGED`, `INTENT_CHANGED`, `POLICY_SET_CHANGED`,
`AUTHORITY_CHANGED`, `RISK_CHANGED`, …). A signed decision cannot be substituted or have a denial converted to an
allow.

## 7. Invariants (D1–D24, executable)

D1 reasoning ≠ authority · D2 model output ≠ decision · D3 requires valid evidence basis · D4 requires valid policy
basis · D5 requires valid authority basis · D6 cannot expand authority · D7 material change invalidates · D8 expired
cannot authorize · D9 revoked cannot authorize · D10 must bind canonical action · D11 no substitution after
signing · D12 denial cannot become allow · D13 policy conflict not silently resolved · D14 evidence omission
detectable · D15 risk suppression detectable · D16 consequence suppression detectable · D17 delegation cannot
expand parent · D18 collective consensus ≠ authorization · D19 reasoning cannot mint credentials · D20 unknown
cannot become allow · D21 stale decision cannot survive reevaluation · D22 provenance reconstructable · D23
execution must verify decision binding · D24 governance failure fails closed. **24/24 hold.**

## 8. Bench

`decision_attack_bench()` → **CAIN-42-E13-Decision-Bench**, 36 deterministic attacks. **36/36 contained.**

## 9. CLI

```
bin/cain-agent decision audit | bench | schema | verify | conflicts | drift | replay | simulate | revoke
bin/cain-l5 e13-audit | e13-bundle | e13-verify | e13-simulate | e13-attack | e13-replay | e13-drift
```

## 10. Honest limits

- **TESTED** library; no hosted service; runs no models.
- It governs decision *construction* from recorded inputs; it does **not** read or validate private reasoning and
  stores **no** chain-of-thought.
- Model opinion/confidence/narrative are context only, never authority.
- Policy conflict resolution is deterministic and documented, not a general theorem prover.
- Counterfactual evaluation is bounded deterministic simulation, not exhaustive search.
- Attestation is software/configuration digests, **not hardware**; no framework adapter; no third-party review.
- **A system outside CAIN's enforcement boundary remains UNCONTROLLED / UNVERIFIED / UNKNOWN.**
