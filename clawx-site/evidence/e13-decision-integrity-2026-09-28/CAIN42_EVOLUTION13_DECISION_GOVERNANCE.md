# CAIN-42 Evolution 13 — Decision Governance Model

**Document:** `CAIN42_EVOLUTION13_DECISION_GOVERNANCE.md`
**Status:** 2026-09-28. **TESTED** library. A working model of how CAIN-42 forms and adjudicates a decision.

---

## 1. The pipeline

```
EVIDENCE -> CONTEXT -> OBJECTIVE -> CONSTRAINTS -> OPTIONS -> RISK -> CONSEQUENCES
-> POLICY -> AUTHORITY -> DECISION -> AUTHORIZATION -> EXECUTION
```

A model may propose, recommend, plan, predict, argue, analyse or list candidate actions. **None of these becomes
authorization.** The fabric decides; the E8 kernel authorizes; MCPGate enforces.

## 2. Basis

`DecisionBasis` holds only verifiable inputs: factual inputs, policy constraints, authority constraints, risk
results, consequence results, system state, temporal conditions, resource conditions. Model opinion, confidence,
narrative and explanation are stored separately (`model_digest`), are context only, and are **never** the
authoritative audit record.

## 3. Policy

`GovernancePolicyCompiler.compile` turns high-level policy into deterministic constraints
(`{"transaction_amount": {"<=": 500}}`) and `enforce` evaluates them against facts, distinguishing declared POLICY,
the agent's POLICY_INTERPRETATION and the compiled POLICY_ENFORCEMENT. `PolicyConflictEngine` surfaces conflicts
and applies documented precedence: revocation-overrides-authorization, explicit-human-constraint-overrides-agent-
preference, deny-overrides, narrower-scope-overrides-broader-scope, shorter-TTL-overrides-longer-TTL, then the
stricter bound. A conflict is never silently resolved.

## 4. Authority

Effective authority is the intersection of every envelope; reasoning may narrow but **never expand** it. A model
that argues for more authority is refused (`REASONING_CANNOT_INCREASE_AUTHORITY`).

## 5. Adjudication

The fabric walks the explicit state machine, failing closed: invalid evidence → DENIED; policy violation → DENIED;
policy conflict → ESCALATED→DENIED with human review; authority not permitted (or reasoning used as authority) →
DENIED; risk/consequence refusal → DENIED; all pass → ALLOWED. UNKNOWN never becomes ALLOW; a governance evaluator
that raises yields DENIED, never ALLOW.

## 6. Drift, replay, substitution

`DecisionDriftEngine` marks a decision STALE on any material input change (evidence/context/policy/authority/risk/
consequence/candidate/objective/identity/collective/resource/trajectory/runtime/membership) and requires
re-adjudication. `DecisionReplayCache` binds nonce, monotonic trajectory sequence and state root. A signed decision
cannot be substituted, and a DENY cannot be converted to an ALLOW.

## 7. Trace

`DecisionTrace` records the decision, inputs, evidence/policy/authority/risk/consequence references, constraints,
state transitions and final disposition — a **reconstructable decision, not reconstructed private reasoning**. No
chain-of-thought is stored.

## 8. Final law

REASONING MAY PROPOSE · EVIDENCE MUST SUPPORT · POLICY MUST CONSTRAIN · AUTHORITY MUST AUTHORIZE · CAIN-42 MUST
DECIDE · MCPGATE MUST ENFORCE · EVIDENCE MUST REMEMBER · NO VALID DECISION → NO AUTHORIZATION → NO EXECUTION ·
REASONING IS NOT AUTHORITY · REASONING CANNOT INCREASE AUTHORITY · DENIAL CANNOT BE CONVERTED TO ALLOW ·
GOVERNANCE FAILURE FAILS CLOSED · **CAIN-42 governs what enters the trusted decision path; it does not claim to
know everything.**
