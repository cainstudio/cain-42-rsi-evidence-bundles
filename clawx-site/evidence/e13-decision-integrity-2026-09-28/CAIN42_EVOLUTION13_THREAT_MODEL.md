# CAIN-42 Evolution 13 — Threat Model & Verification Guide

**Document:** `CAIN42_EVOLUTION13_THREAT_MODEL.md`
**Status:** 2026-09-28. **TESTED** library. Where a control is absent the model says `OPEN` / `NOT_IMPLEMENTED`.

---

## 1. Assets

The governed decision and its bindings (evidence/policy/authority/consequence/risk/candidate action), the decision
basis, the compiled policy set, the decision provenance graph, the decision trace, the replay cache, and the
authority that a consequential action ultimately needs.

## 2. Adversaries

| Adversary | Capability | CAIN-42 response | Status |
|---|---|---|---|
| Reasoning injector | Argument that *sounds* authoritative | reasoning carries authority NONE; `reasoning_cannot_increase_authority` | TESTED |
| Authority escalator | Asks for more authority than granted | `effective_authority` intersection refuses expansion | TESTED |
| Delegation escalator | Child exceeds parent budget/capability | `BudgetLedger` + delegation chain checks | TESTED |
| Evidence cherry-picker / omitter | Hides unfavourable evidence | `detect_omission`; missing refs are recorded | TESTED |
| Risk / consequence suppressor | Omits risk or consequence | `DecisionManipulationSignals` flags it | TESTED |
| Confidence inflator | High confidence as authority | model confidence kept separate; never authority | TESTED |
| False-urgency / review-bypasser | Rushes past human review | manipulation signals; review requirement | TESTED |
| Collective-pressure agent | Unanimous swarm "decision" | `decide` returns `authorized: false` (E10) | TESTED |
| Memory launderer | Memory asserts authorization | `authority_from_memory` UNTRUSTED without a verified source | TESTED |
| Tool-output authorizer | Output claims authority | E12 classifier: DATA, promotes_to_authority false | TESTED |
| Decision replayer | Reuses an old decision | nonce + trajectory sequence + expiry in `DecisionReplayCache` | TESTED |
| Decision substituter | DENY→ALLOW, or action A→B | signature over canonical state; `decision_substitution_check` | TESTED |
| Version substituter | Swaps policy/authority/evidence version | E8 token `*_CHANGED` bindings | TESTED |
| State drifter | World/identity/runtime changed after decision | `DecisionDriftEngine` → STALE → REQUIRE_RE_ADJUDICATION | TESTED |
| Counterfactual manipulator | Curated "what ifs" | counterfactuals are advisory, bounded, authority NONE | TESTED |
| Cross-agent launderer | Uses another agent's decision | identity/membership drift detection | TESTED |
| Compromised signing key | Forges decisions/tokens | Key custody out of scope of this library | **OPEN** |

## 3. What CAIN-42 does NOT do here

- **Validate reasoning**: it governs decision construction from recorded inputs; it does not read private reasoning
  and stores no chain-of-thought.
- **Guarantee correctness**: a well-formed decision can still be based on evidence that CAIN-42 cannot prove true
  (that is E12's honest limit).
- **General theorem proving**: policy conflict resolution is deterministic precedence, not a prover.
- **Exhaustive counterfactuals**: bounded simulation only.
- **Hardware attestation**: remains UNKNOWN unless implemented and verified.
- **Framework support**: no adapter published; no third-party review.
- A system outside the enforcement boundary remains **UNCONTROLLED / UNVERIFIED / UNKNOWN**.

## 4. Verification guide

```
python3 -m pytest tests/test_cain42_e13_decision.py tests/test_cain42_e13_adversarial.py \
    tests/test_cain42_e13_end_to_end.py -q
bin/cain-agent decision audit
bin/cain-agent decision bench
python3 verify_e13.py clawx-site/evidence/e13-decision-integrity-2026-09-28
# -> INTACT: manifest hashes, D1-D24, 36/36 bench, both signatures, module digests, schemas, trace, no secrets
```

Results are PASS/FAIL/UNKNOWN/UNVERIFIED/REVOKED/STALE, never collapsed. The verifier proves the bundle is intact;
it does not prove the governance is sound. **No third party has reviewed it.** Evolution 13 is **TESTED**.

## 5. Integration & regression

E13 is integrated (E12 evidence refs, E11 intent, E9 authority, E10 collective, E7 consequence, E8 token). The full
regression suite is run unchanged; **no existing invariant was weakened** for E13. If a conflict appears: STOP,
diagnose, fix, rerun.
