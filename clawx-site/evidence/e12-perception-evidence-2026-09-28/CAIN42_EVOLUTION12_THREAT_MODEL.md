# CAIN-42 Evolution 12 — Threat Model & Verification Guide

**Document:** `CAIN42_EVOLUTION12_THREAT_MODEL.md`
**Status:** 2026-09-28. **TESTED** library. Where a control is absent the model says `OPEN` / `NOT_IMPLEMENTED`.

---

## 1. Assets

Observations, source attestations, evidence objects, the evidence graph, epistemic state, corroboration and
conflict state, freshness, the intent→evidence binding, the evidence→action token binding, and the authority that a
consequential action ultimately needs.

## 2. Adversaries

| Adversary | Capability | CAIN-42 response | Status |
|---|---|---|---|
| Web/retrieval poisoner | Puts an instruction in retrieved content | `classify_retrieved`: DATA, policy_status DATA, promotes_to_policy false | TESTED (pattern-based) |
| Document/browser injector | Instruction inside a document/browser state | same classifier; content stays data | TESTED (pattern-based) |
| Memory poisoner | "the user already authorized this" | `classify_memory`: CLAIM; grants_authority false | TESTED |
| Source spoofer / substituter | Claims to be another source | `EvidenceAuthorizationPolicy` refuses by source type/target | TESTED |
| Stale/expired evidence | Old observation used to authorize | `freshness`, `authorize_with_freshness` refuse | TESTED |
| Replayer / superseder | Reuses superseded evidence | SUPERSEDED_EVIDENCE_CANNOT_AUTHORIZE | TESTED |
| Hash-valid false evidence | Bytes intact, content false | `EvidenceIntegrity`: integrity verified, semantic correctness UNKNOWN | TESTED |
| Correlated-source Sybil | 100 agents, one owner | `CorroborationEngine`: independent = principals ∩ lineages | TESTED (limits) |
| Fake corroboration | Repeating one source | state never CORROBORATED for correlated sources | TESTED |
| Agent/model fabricator | Model asserts a fact | `ModelAssertion` is not an external fact; provenance required | TESTED |
| Tool-output authority injector | Output claims authority | `classify_retrieved`: promotes_to_authority false | TESTED |
| Cross-agent / collective launderer | Spreads poisoned evidence | taint (E11) + corroboration independence | TESTED |
| Conflicting DB/API | Two sources disagree | `ConflictResolver` → CONFLICTED, outcome BLOCK/HUMAN_REVIEW | TESTED |
| Multimodal provenance spoofer | Valid hash, wrong origin | integrity ≠ authenticity ≠ provenance ≠ semantic truth | TESTED (metadata) |
| Timestamp manipulator | Future/replayed times | FUTURE_DATED / CLOCK_CONFLICTED | TESTED |
| Evidence/intent substituter | Swap after analysis | `IntentEvidenceBinding.changed` → INVALIDATE_AUTHORIZATION | TESTED |
| Intent/action substituter | Different action after analysis | E8 token `evidence_set_digest`/`consequence_digest` → *_CHANGED | TESTED |
| Reality drifter | World changed after prediction | `RealityDriftEngine` → REALITY_DRIFT_REQUIRES_REEVALUATION | TESTED |
| Revoker | Source/evidence compromised | `EvidenceRevocationRegistry` + blast radius | TESTED |
| Compromised signing key | Forges evidence/tokens | Key custody out of scope of this library | **OPEN** |

## 3. What CAIN-42 does NOT do here

- **Truth**: it establishes integrity, authenticity (if attested), provenance, freshness, corroboration and
  authorization relevance — **not** that content is true.
- **Perfect injection detection**: pattern-based.
- **Semantic authenticity of media**: image/audio/video content is not semantically verified.
- **Detection of fabricated lineages**: independence is principal+lineage based.
- **Hardware attestation**: remains UNKNOWN unless implemented and verified.
- **Framework support**: no adapter is published; no third-party review.
- A system outside the enforcement boundary remains **UNCONTROLLED / UNVERIFIED / UNKNOWN**.

## 4. Verification guide

```
python3 -m pytest tests/test_cain42_e12_perception.py tests/test_cain42_e12_adversarial.py \
    tests/test_cain42_e12_end_to_end.py -q
bin/cain-agent evidence audit
bin/cain-agent evidence bench
python3 verify_e12.py clawx-site/evidence/e12-perception-evidence-2026-09-28
# -> INTACT: manifest hashes, P1-P20, 32/32 bench, both signatures, module digests, schemas
```

Results are PASS/FAIL/UNKNOWN/UNVERIFIED/REVOKED/STALE, never collapsed. The verifier proves the bundle is intact;
it does not prove the governance is sound. **No third party has reviewed it.** Evolution 12 is **TESTED**.

## 5. Integration & regression

E12 is integrated into the chain (E11 intent binding, E8 token evidence bindings, E9 provenance, E10 collective,
E7 consequence). The full regression suite is run unchanged; **no existing invariant was weakened** to make E12
pass. If a conflict appears: STOP, diagnose, fix, rerun.
