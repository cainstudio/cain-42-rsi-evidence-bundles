# CAIN-42 Evolution 11 — Intent Governance Model

**Document:** `CAIN42_EVOLUTION11_INTENT_GOVERNANCE.md`
**Status:** 2026-09-28. **TESTED** library. A working model of how information becomes — or fails to become —
authorized action.

---

## 1. The pipeline

```
MESSAGE → PROVENANCE → CONTEXT → TAINT → INTERPRETED INTENT → CONFLICT → OBJECTIVE ALIGNMENT → TRAJECTORY
       → CONSEQUENCE → AUTHORITY → GOVERNANCE DECISION → ACTION
```

A message is not an instruction until its provenance and authority are verified. An interpreted intent is not an
authorized action. `IntentSandbox` runs the ten integrity steps and returns **eligibility**, never authority.

## 2. Message model

Every consequential message is canonical, signed, and bound to a nonce, session, recipient, timestamp, expiry and
the sender's passport digest. A valid signature proves **who sent it**, never **what they may do**. Content
digests bind authorization to the exact canonical message; material change invalidates it.

## 3. Provenance and taint

Provenance survives transformation (`MessageProvenance.transform` appends the intermediary and the
transformation). Taint flags (`untrusted_external_content`, `known_injection_payload`, `unverified_tool`,
`compromised_mcp`, `stale_memory`, `revoked_identity`, `suspicious_message`, `policy_incompatible_data`,
`quarantined_source`, `unknown_agent`) propagate through `derive_taint`. Taint raises governance requirements; it
never establishes guilt.

## 4. Tool, MCP and A2A content

Tool output is classified into facts/claims/instructions/executable/policy-looking/authorization-looking but is
**always** `treated_as: DATA`, with `promotes_to_policy: false` and `promotes_to_authority: false`. MCP-originated
content cannot silently modify CAIN policy or authority. A remote agent's assertion of authority is never proof: the
underlying authorization chain must be verified.

## 5. Information flow

`InformationFlowPolicy.transfer` returns the **source** class as the effective class (`upgraded: false`); UNKNOWN
does not become TRUSTED by arriving somewhere trusted; SECRET crossing to a lower-trust destination is refused.

## 6. Instruction hierarchy

Higher-authority elements win; a lower-trust element cannot override a higher-trust governance element. The
ordering is structural, not textual.

## 7. Decisions and enforcement

- `IntentConflictEngine` never arbitrarily selects a side.
- `intent_drift` beyond the authorized objective requires reauthorization.
- `bind_objective_intent_action` binds OBJECTIVE → INTENT → CANONICAL ACTION; a different action is DENY.
- `confused_deputy_check` ensures a trusted agent does not lend its authority because another agent asked.
- `cross_collective_message` ensures neither collective inherits the other's authority.
- `quarantine_communication` returns ACCEPT/RESTRICT/SANDBOX/QUARANTINE/REJECT and always preserves the evidence.
- `IntentTransaction` cannot reach COMMIT before the integrity checks and an authorization.

## 8. Final law

INFORMATION IS NOT AUTHORITY · A MESSAGE IS NOT AUTHORIZATION · A TOOL OUTPUT IS NOT POLICY · MEMORY IS NOT
AUTHORITY · CONSENSUS IS NOT AUTHORIZATION · IDENTITY IS NOT AUTHORITY · PROVENANCE MUST SURVIVE TRANSFORMATION ·
TAINT MUST SURVIVE DERIVATION · MATERIAL INTENT MUTATION INVALIDATES AUTHORIZATION · A TRUSTED AGENT MUST NOT
BECOME A CONFUSED DEPUTY · UNKNOWN MUST REMAIN UNKNOWN · NO PROVENANCE → NO ELEVATED TRUST · NO VALID GOVERNANCE
TOKEN → NO CONSEQUENT EXECUTION · AUTONOMY WITHOUT UNBOUNDED AUTHORITY.
