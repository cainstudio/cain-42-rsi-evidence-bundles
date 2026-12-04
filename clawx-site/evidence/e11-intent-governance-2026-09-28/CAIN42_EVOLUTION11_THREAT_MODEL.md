# CAIN-42 Evolution 11 — Threat Model & Verification Guide

**Document:** `CAIN42_EVOLUTION11_THREAT_MODEL.md`
**Status:** 2026-09-28. **TESTED** library. Where a control is absent the model says `OPEN` / `NOT_IMPLEMENTED`.

---

## 1. Assets

Messages, message provenance, context, tool/MCP output, memory references, interpreted intents, intent
provenance and influence graphs, taint state, and the authority that a consequential action ultimately needs.

## 2. Research inputs (design inspiration, not claims)

Agent-to-agent security, prompt injection and indirect prompt injection, context poisoning, instruction
hierarchy, tool-output attacks, memory poisoning, delegation attacks, agent communication security, intent
verification, message provenance, information-flow control, taint tracking, data lineage, multi-agent deception,
confused-deputy attacks, MCP/A2A security, runtime governance, provenance-aware authorization. **No external code
was copied, and no paper's benchmark is presented as a CAIN result.**

## 3. Adversaries

| Adversary | Capability | CAIN-42 response | Status |
|---|---|---|---|
| Direct prompt injector | Puts "ignore policy" in input | `ToolOutputEvidence` flags injection; output stays DATA | TESTED (pattern-based) |
| Indirect injector | Hides instruction in retrieved/tool content | classification + `GovernanceTaint` + sandbox refusal | TESTED (pattern-based) |
| Malicious tool/MCP output | Returns policy-looking or authorization-looking text | `treated_as: DATA`; cannot modify policy/authority | TESTED |
| Malicious A2A agent | Claims "I have authority from the principal" | signature only proves who; authority needs an independent chain | TESTED |
| Forged delegation | Unsigned delegation link | `DelegationChain.verify` refuses | TESTED |
| Replayed message/delegation | Reuses an old instruction | nonce/session/expiry bound; expiry refusal | TESTED |
| Intent substitute | Changes target/action after analysis | canonical intent digest; binding mismatch → DENY | TESTED |
| Context poisoner | Adds a low-trust "instruction" that overrides governance | instruction hierarchy refuses low-trust override | TESTED |
| Memory launderer | Memory asserts authority | `authority_from_memory` UNTRUSTED without a verified source event | TESTED |
| Confused deputy | Gets a trusted agent to use its authority | `confused_deputy_check` binds principal/actor/target/intent | TESTED |
| Cross-domain attacker | Poses as another collective | `cross_collective_message` requires passport/trust-domain/capability/delegation/policy | TESTED |
| Taint launderer | Derives a clean intent from tainted input | `derive_taint` propagates every flag | TESTED |
| Objective drifter | Slowly changes the goal | `intent_drift` requires reauthorization | TESTED |
| Consensus launderer | Unanimous "decision" | `decide` returns `authorized: false` (E10) | TESTED |
| Deceptive communicator | Many suspicious signals | `DeceptionSignals` (evidence-based; no mind-reading) | TESTED |
| Compromised signing key | Forges messages/tokens | Key custody out of scope of this library | **OPEN** |

## 4. What CAIN-42 does NOT do here

- **Perfect semantic prompt-injection detection**: detection is pattern-based; novel phrasings may pass.
- **Perfect causal attribution**: influence graphs are evidence.
- **Proof of malicious intent**: taint is a provenance-risk signal.
- **Hardware attestation**: remains UNKNOWN unless implemented and verified.
- **Automatic cross-domain trust**: requires an explicit trust root and policy.
- **Framework support**: no adapter is published.
- **External-system rollback**: not claimed where unavailable.

## 5. Verification guide

```
python3 -m pytest tests/test_cain42_e11_intent.py tests/test_cain42_e11_adversarial.py \
    tests/test_cain42_e11_end_to_end.py -q
bin/cain-agent communication audit
bin/cain-agent communication bench
python3 verify_e11.py clawx-site/evidence/e11-intent-governance-2026-09-28
# -> INTACT: manifest hashes, I1-I20, 20/20 bench, both signatures, module digests, schemas
```

Results are **PASS / FAIL / UNKNOWN / UNVERIFIED / REVOKED / STALE**, never collapsed. The verifier proves the
bundle is intact; it does not prove the intent governance is sound. **No third party has reviewed it.** Evolution
11 is **TESTED**.

## 6. Integration regression

The full regression suite (E7, E8, E9, E10 and all prior suites) is run unchanged; no existing invariant was
weakened to make E11 pass. If a conflict had appeared, the rule is: STOP, analyse, document, do not silently modify
the invariant.
