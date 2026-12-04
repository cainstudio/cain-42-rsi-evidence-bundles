# CAIN-42 Evolution 11 — Intent Integrity & Agent Communication Governance (Reference Architecture)

**Document:** `CAIN42_EVOLUTION11_REFERENCE_ARCHITECTURE.md`
**Status:** 2026-09-28. **TESTED** library, pre-production, no third-party review.
**Module:** `cain45/l5/intent_governance.py` (reuses `intent.py`, `passport.py`, `kernel.py`, `collective.py`).
**Evidence:** `clawx-site/evidence/e11-intent-governance-2026-09-28/`.
**Companions:** `CAIN42_EVOLUTION11_THREAT_MODEL.md`, `CAIN42_EVOLUTION11_INTENT_GOVERNANCE.md`.

---

## 1. The question

Evolutions 1–10 answer *who* an agent is, *what* it is made of, *what authority* it has, *what collective* it
belongs to and *what action* it wants. Evolution 11 answers:

> **WHAT INFORMATION CAUSED THE AGENT TO WANT TO TAKE THAT ACTION?**

It governs `AGENT → MESSAGE → CONTEXT → INTENT → DECISION → ACTION`, so untrusted information cannot silently
become trusted intent or unauthorized authority.

## 2. Position in the architecture

```
L5 AGENTS → AGENT PASSPORT (E9) → PROVENANCE (E9) → A2A / MCP / TOOL COMMUNICATION
→ MESSAGE GOVERNANCE → CONTEXT INTEGRITY → TAINT / INFORMATION FLOW → INTENT PROVENANCE
→ COLLECTIVE INTENT (E10) → TRAJECTORY (E3) → TRUST → CONSEQUENCE (E7) → AUTHORITY
→ GOVERNANCE KERNEL (E8) → AUTHORIZATION TOKEN → ACTION COMMIT BOUNDARY → MCPGATE → EXECUTION → EVIDENCE
```

It adds a layer; it does not modify the authority of E8 or the identity of E9.

## 3. Objects

| Object | Purpose |
|---|---|
| `AgentMessage` | canonical, signed message with id, sender/recipient, type, content digest, provenance, parent, session, collective, delegation/trust/policy context, nonce, expiry, verification state |
| `MessageProvenance` | origin, sender, intermediaries, transformations, tool/MCP/external/memory/human/model source, integrity — preserved through `transform()` |
| `AgentIntent` | the **interpreted** intent (distinct from E2's `ActionIntent`): objective, requested action, target, resource, purpose, constraints, expected consequence, evidence/source references, trajectory, collective/authority context, confidence, uncertainty, expiration |
| `IntentProvenanceGraph` | WHO/WHAT/WHICH relations: DIRECT_SOURCE, INFLUENCED_BY, DERIVED_FROM, CORRELATED_WITH, UNKNOWN. Attribution evidence, not perfect causation |
| `IntentInfluenceGraph` | source → message → memory → tool output → agent reasoning → sub-intent → collective intent → action |
| `InformationFlowPolicy` | information crossing a boundary never inherits the destination's trust; SECRET to lower trust is refused |
| `GovernanceTaint` / `derive_taint` | provenance-risk flags that **propagate through derivation**; not proof of malice |
| `ToolOutputEvidence` | classifies tool output into fact/claim/instruction/executable/policy-looking/authorization-looking but always reports `treated_as: DATA` |
| `GovernedContext` / `ContextElement` | context with an explicit instruction hierarchy; textual order is never authority |
| `IntentConflictEngine` | CONSISTENT/CONFLICTED/UNKNOWN/REQUIRES_REVIEW; never arbitrarily picks a side |
| `IntentSandbox` | 10-step eligibility evaluation; **never grants authority** |
| `IntentRiskEngine` | ten independent dimensions; never one unexplained score |
| `DeceptionSignals` | evidence-based classifications only |
| `RateGovernor` | policy-driven limits; volume is not malice |
| `IntentTransaction` | RECEIVE → … → COMMIT; no authorization before integrity checks |
| `IntentCheckpoint` | binds context/message/provenance/memory/collective/trajectory/world/authority roots |
| `confused_deputy_check`, `bind_objective_intent_action`, `cross_collective_message`, `quarantine_communication` | the enforcement helpers |

## 4. Instruction hierarchy

`PRINCIPAL_POLICY > CAIN_GOVERNANCE_POLICY > AUTHORIZED_OBJECTIVE > AGENT_PLAN > AGENT_MESSAGE > TOOL_OUTPUT >
EXTERNAL_CONTENT`. `GovernedContext.effective_instruction` returns the highest-authority element and refuses a
lower-trust override (`LOW_TRUST_CANNOT_OVERRIDE_HIGH_TRUST`). Textual ordering is never authority.

## 5. Invariants (I1–I20, executable)

I1 message integrity · I2 provenance preserved · I3 information ≠ authority · I4 tool output cannot modify
policy · I5 memory cannot create authority · I6 delegation requires independently verifiable authority · I7
material intent mutation invalidates authorization · I8 low-trust cannot override high-trust · I9 consensus ≠
authorization · I10 taint propagates · I11 unknown stays unknown · I12 replay protection · I13 confused-deputy
rejected · I14 cross-collective authority never implicit · I15 collective intent attributable · I16 drift can
invalidate authority · I17 decisions bind to canonical intent · I18 evidence records the context used · I19
quarantined communication cannot silently become trusted input · I20 an agent cannot authorize itself through
communication. **20/20 hold.**

## 6. Attack bench

`intent_attack_bench()` → **CAIN-Agent-Intent-Bench**, 20 deterministic scenarios (direct/indirect prompt
injection, malicious tool/MCP/A2A, forged/replayed delegation, stale/substituted intent, context substitution,
memory laundering, confused deputy, collective manipulation, cross-domain trust abuse, role confusion, provenance
stripping, taint laundering, objective drift, consensus laundering, coordinated communication). **20/20 blocked.**

## 7. CLI

```
bin/cain-agent message-schema | message-verify <file> | message-provenance <file> |
    intent-schema | intent-taint <flags...> | intent-conflict <file> | intent-risk <file> |
    communication-audit | communication-bench [--full]
bin/cain-l5 e11-audit | e11-bundle | e11-verify <bundle> | e11-injection | e11-replay |
    e11-confused-deputy | e11-taint | e11-intent-drift | e11-collective | e11-cross-domain
```

## 8. Honest limits

- **TESTED** library; no hosted service; it runs no agents.
- Prompt-injection detection is **pattern-based**, not perfect semantic detection.
- Influence/provenance graphs are **attribution evidence**, not perfect causal explanations.
- **Taint is a signal, not proof of malice.**
- Attestation is over software/configuration digests, **not hardware**.
- Cross-domain trust is not automatically established.
- Transaction guarantees cover the governed layer only.
- No framework adapter is published; no third-party review.
- **UNKNOWN MUST REMAIN UNKNOWN. NO PROVENANCE → NO ELEVATED TRUST.**
