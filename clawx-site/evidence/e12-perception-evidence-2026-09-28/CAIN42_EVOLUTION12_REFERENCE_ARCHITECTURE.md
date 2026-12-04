# CAIN-42 Evolution 12 — Perception, Evidence & Reality Governance (Reference Architecture)

**Document:** `CAIN42_EVOLUTION12_REFERENCE_ARCHITECTURE.md`
**Status:** 2026-09-28. **TESTED** library, pre-production, no third-party review.
**Module:** `cain45/l5/perception.py` (reuses `intent_governance` E11, `passport` E9, `kernel` E8, `collective` E10,
`consequence_governance` E7).
**Evidence:** `clawx-site/evidence/e12-perception-evidence-2026-09-28/`.
**Companions:** `CAIN42_EVOLUTION12_THREAT_MODEL.md`, `CAIN42_EVOLUTION12_EVIDENCE_GOVERNANCE.md`.

---

## 1. Position

Evolution 12 governs the perception layer that precedes every other layer:

```
WORLD / EXTERNAL SYSTEMS -> OBSERVATION -> SOURCE -> PROVENANCE -> EVIDENCE -> CORROBORATION / CONFLICT
-> EPISTEMIC STATE -> GOVERNED CONTEXT -> INTENT (E11) -> CONSEQUENCE (E7) -> AUTHORIZATION (E8)
-> GOVERNANCE TOKEN -> MCPGATE -> EXECUTION -> EVIDENCE
```

Trust chain: **PERCEIVE → VERIFY → CLASSIFY → GOVERN → AUTHORIZE → EXECUTE → PROVE.** It prevents an agent from
silently converting untrusted input → model interpretation → belief → intent → authorization → action without a
governed evidence transition.

## 2. Typed concepts (never collapsed)

`OBSERVATION`, `EVIDENCE`, `FACT`, `INFERENCE`, `HYPOTHESIS`, `MEMORY`, `CLAIM`, `INTENT`, `AUTHORITY`,
`MODEL_ASSERTION`. A model cannot elevate "I think X happened" into "X happened" merely by generating the
statement.

## 3. Objects

| Object | Purpose |
|---|---|
| `ObservationEnvelope` | canonical observation: id, source, provenance, content digest, times, integrity/authenticity/freshness/epistemic statuses, confidence, corroboration/conflict state, trust domain, authorization scope, sensitivity, simulation status, class, parent/supersedes |
| `SourceAttestation` | what CAIN knows about the source; identity status is ESTABLISHED or UNKNOWN, and source identity is never authority |
| `EvidenceObject` | evidence traceable to observations, with provenance root, integrity proof, temporal validity, epistemic status, corroboration score, conflict set, confidence, decision targets |
| `EvidenceGraph` | SOURCE→OBSERVATION→EVIDENCE→CORROBORATION→INFERENCE→CLAIM→INTENT→ACTION with supports/contradicts/derived_from/corroborates/supersedes/invalidates/expires/duplicates/depends_on/disputed_by/simulates/observed_by/authorized_for/unauthorized_for |
| `EvidenceIntegrity` | separates **integrity**, **authenticity**, **provenance** and **semantic correctness** |
| `ModelAssertion` | model-generated evidence as its own class, requiring model/agent/trajectory/runtime provenance; never an external fact; no private chain-of-thought stored |
| `EvidenceAuthorizationPolicy` / `EvidenceDecisionBinding` | target-specific evidence authority |
| `ConflictResolver` | deterministic conflict handling; never silently resolved |
| `CorroborationEngine` | provenance-aware independence (principal + lineage) |
| `GovernedEpistemicState` | KNOWN/ATTESTED/CORROBORATED/INFERRED/DISPUTED/UNKNOWN preserved, never one score |
| `RealityDriftEngine` | expected vs observed world state → REALITY_DRIFT |
| `EvidenceRevocationRegistry` | revocation with **evidence blast radius** (dependents, intents, tokens) |
| `IntentEvidenceBinding` | binds an intent to the material evidence that caused it |

## 4. Epistemic state machine

`UNKNOWN → OBSERVED → ATTESTED → CORROBORATED`, with explicit degradations to DISPUTED/CONFLICTED/STALE/EXPIRED/
REVOKED/UNVERIFIED. **UNKNOWN never jumps to TRUSTED/CORROBORATED**, and **INFERRED never becomes FACT** (only
OBSERVED/ATTESTED/CORROBORATED may be treated as fact).

## 5. Source authority, conflict, corroboration, time

- Evidence authority is **target-specific**: relevant ≠ authorized to determine a decision.
- A material conflict returns CONFLICTED with an outcome (BLOCK / REQUIRE_MORE_EVIDENCE / HUMAN_REVIEW /
  BOUNDED_EXECUTION / UNKNOWN) — never a silent winner.
- `independent = |principals ∩ lineages|`; 100 observations from one principal are one independent source.
- `freshness` yields fresh/aging/stale/expired/future_dated/clock_conflicted; stale/expired/superseded evidence
  cannot authorize; the E8 token binds `evidence_set_digest` and `consequence_digest`, so a changed evidence set
  yields `EVIDENCE_SET_CHANGED`.

## 6. Invariants (P1–P20, executable)

P1 observation ≠ authority · P2 inference ≠ observation · P3 memory ≠ proof · P4 model assertion ≠ external fact ·
P5 unknown cannot mint trust · P6 unverified source cannot gain elevated authority · P7 correlated sources are not
independent · P8 stale evidence cannot silently authorize · P9 expired evidence cannot authorize · P10 revoked
evidence invalidates dependencies · P11 material conflict cannot be silently resolved · P12 evidence authority is
target-specific · P13 tool output is data unless explicitly authorized · P14 retrieved content cannot change policy ·
P15 evidence change requires reevaluation · P16 intent must declare material evidence dependencies · P17 action
authorization must bind required evidence · P18 model assertions require provenance · P19 integrity ≠ truth ·
P20 unknown must remain unknown. **20/20 hold.**

## 7. Bench

`evidence_attack_bench()` → **CAIN-42-E12-Evidence-Bench**, 32 deterministic scenarios. **32/32 contained.**

## 8. CLI

```
bin/cain-agent evidence audit | inspect | verify | graph | provenance | conflicts | corroborate | revoke |
    freshness | impact | diff | simulate | bench | schema
bin/cain-l5 e12-audit | e12-bundle | e12-verify | e12-simulate | e12-poison | e12-conflict | e12-drift |
    e12-revocation
```

## 9. Honest limits

- **TESTED** library; no hosted service; runs no agents.
- A valid hash proves bytes did not change — **never that they are true**.
- Injection detection is **pattern-based**; independence is principal+lineage based.
- Semantic authenticity of image/audio/video is **not** established; integrity/authenticity/provenance metadata.
- Attestation is software/configuration digests, **not hardware**.
- Cross-domain trust is not automatic; no framework adapter; no third-party review.
- A system outside CAIN's enforcement boundary remains **UNCONTROLLED / UNVERIFIED / UNKNOWN**.
- **NO EVIDENCE → NO TRUST. UNKNOWN MUST REMAIN UNKNOWN.**
