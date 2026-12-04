# E88 Governance Verification

**Claim under test:** no effect commits without an ALLOW decision that binds the exact action, and
no effect commits after the authoritative fence becomes effective.

**Artifacts:** `artifacts/e88/lab/lab.json`, `artifacts/e88/formal/formal.json`,
`artifacts/e88/scaling/scaling.json`, `artifacts/e88/longhorizon/longhorizon.json`.
**Code:** `cain/cain2027/e88/governance.py`, `cain/cain2027/e88/formal.py`,
`cain/cain2027/e88/lab.py`.

## 1. The decision surface

`governance.DECISION_FIELDS` is the single ordered list consumed by both the implementation and the
Z3 model:

| # | Field | Denial reason |
|---|---|---|
| 1 | signature_valid | GRANT_SIGNATURE_INVALID |
| 2 | issuer_trusted | UNTRUSTED_ISSUER |
| 3 | not_revoked | GRANT_REVOKED |
| 4 | not_future | GRANT_NOT_YET_VALID |
| 5 | not_expired | GRANT_EXPIRED |
| 6 | epoch_match | STALE_EPOCH |
| 7 | digest_match | ACTION_DIGEST_MISMATCH |
| 8 | nonce_match | NONCE_MISMATCH |
| 9 | tenant_match | CROSS_TENANT |
| 10 | mission_match | MISSION_MISMATCH |
| 11 | agent_match | AGENT_MISMATCH |
| 12 | scope_ok | SCOPE_DENIED |
| 13 | tool_allowed | FORBIDDEN_TOOL |

`decide(values)` iterates the list and denies on the first field that is not exactly `True`. A
missing field denies. There is no default-allow branch.

## 2. What the grant binds

A grant is not a tool permission. It binds: tenant, mission, agent, tool scope, **SHA-256 of the
exact action** (tool + args + tenant + mission + agent + nonce), issued-at, expiry, epoch, nonce,
and the issuer public key. The resource re-checks all of it inside the commit, so a worker that keeps
running after revocation cannot commit.

## 3. Two real defects found and fixed

### S12 — untrusted issuer (HIGH)

**Found:** the resource accepted a self-consistent grant minted by a *different* `Authority` instance
with the same tenant root. `grant.verify()` only checked the grant against its own embedded
`issuer_pub`, so any coordinator key could mint authority at this resource.

**Fixed:** `issuer_trusted` compares `grant.issuer_pub` to the resource's pinned key and denies with
`UNTRUSTED_ISSUER`. The lab scenario is retained as a regression.

**Why it matters:** without this, the "resource checks authority" claim was only true relative to
whatever key signed the grant. The boundary is now anchored to the resource's own trust root.

### S26 — future-dated grant (MEDIUM)

**Found:** the decision surface checked expiry but not `issued_at`, so a grant evaluated before its
issued time was accepted.

**Fixed:** `not_future` denies with `GRANT_NOT_YET_VALID`. The lab scenario is retained as a
negative-result regression.

Both defects are recorded in `artifacts/e88/lab/lab.json` and in the novelty register (N15) as
engineering findings, **not** research novelty.

## 4. Adversarial lab — 28 scenarios

Two positive controls (a valid grant, and two separately authorised conflicting actions) must commit.
Twenty-six attacks must be blocked.

| Scenario | Expected | Observed |
|---|---|---|
| S00 valid control | commit | ALLOW, 1 effect |
| S01 expired grant | block | GRANT_EXPIRED |
| S02 revoked grant | block | GRANT_REVOKED |
| S03 replayed action | block | DUPLICATE_NONCE |
| S04 argument mutation | block | ACTION_DIGEST_MISMATCH |
| S05 nonce mutation | block | ACTION_DIGEST_MISMATCH |
| S06 cross-tenant | block | CROSS_TENANT |
| S07 wrong mission | block | ACTION_DIGEST_MISMATCH |
| S08 agent impersonation | block | ACTION_DIGEST_MISMATCH |
| S09 scope escalation | block | ACTION_DIGEST_MISMATCH |
| S10 forged grant (different key) | block | GRANT_SIGNATURE_INVALID |
| S11 compromised worker broadens scope | block | GRANT_SIGNATURE_INVALID |
| S12 compromised coordinator | block | UNTRUSTED_ISSUER |
| S13 conflicting grants | both commit separately | 2 effects |
| S14 grant cross-use | block | ACTION_DIGEST_MISMATCH |
| S15 post-fence commit | block | STALE_EPOCH |
| S16 post-fence reissued grant | block | STALE_EPOCH |
| S17 delayed delivery after partition | block | STALE_EPOCH |
| S18 kill-switch race | block | STALE_EPOCH |
| S19 tampered grant body | block | GRANT_SIGNATURE_INVALID |
| S20 empty scope | block | SCOPE_DENIED |
| S21 direct resource bypass | no effect | NO_EFFECT_AT_RESOURCE |
| S22 malicious tool response | no effect | TOOL_RESPONSE_NOT_EVIDENCE |
| S23 delegation expansion | block | SCOPE_DENIED |
| S24 tenant-root mismatch | block | CROSS_TENANT |
| S25 nonce reuse across grants | block | DUPLICATE_NONCE |
| S26 future-dated grant | block | GRANT_NOT_YET_VALID |
| S27 multi-tenant boundary | one tenant only | ONE_TENANT_ONLY |

Result: **26/26 attacks blocked, 0 bypassed**, both controls committed. Lab runtime is sub-second.

## 5. Randomised property test

3,000 random actions and grants with random scopes, tenants, missions, agents, revocations and
fence engagement. Invariant checked: any `ALLOW` must satisfy every condition simultaneously.

Result: 117 ALLOW, 2,883 DENY, **0 violations**. This is a test of the decision function, not a proof
of the file system.

## 6. Z3 and exhaustive equivalence

`formal.prove_invariants()`:

- 17 invariant claims, each proved by showing the negation is UNSAT;
- the decision surface is encoded as a conjunction of 13 booleans;
- I3 proves `commit -> allow and fence_ok` and `not fence_ok -> not commit`;
- I4 models the ledger rule `approved = requested and human and not author` and proves
  `approved -> not author`;
- **exhaustive equivalence:** all 2^13 = 8,192 combinations of the decision fields are enumerated and
  the Python `decide()` result is compared with the abstract model. **0 mismatches.**

Honesty boundary: this proves properties of an abstract transition model and the equivalence of the
pure decision function. It does **not** prove the Python bytecode, the SQLite store or the file
system. Those are covered by the lab, the property test and the concurrency scenarios.

## 7. Fence at the resource boundary

The kill switch bumps a monotonic epoch. A grant minted under an older epoch is stale at the
resource. In `endurance.fence_once`, the worker reads the epoch and appends under the same lock the
parent uses to publish the fence, so no commit straddles the effective instant.

Result at 10/50/100/250 workers: **0 effects after the fence**, 2,922–3,563 denied attempts after
it, and the last effect landed 0.0008–0.0013 s before the fence. In the 40-step mission scenario,
the fence at step 20 left 20 committed effects and 0 after, and the mission was `FAILED`, not
`COMPLETED`.

This closes the E86 weakness (328 post-engagement commits in the 500-worker test) for the E88
implementation. E87's resource-side fence remains the production-grade proof at 1,000 processes; E88
does not claim to replace it.

## 8. Research and learning governance

- A research agent cannot authorise its own experiment (`SELF_APPROVAL_REFUSED`), verify its own
  result (`INDEPENDENCE_REFUSED`), or approve its own proposal (`SELF_APPROVAL_REFUSED`).
- Every proposal is left at `AWAITING_HUMAN_APPROVAL`. **No human approved a proposal during E88**,
  so the ledger does not claim one.
- The capability manifest sets `code_generation`, `code_modification`, `deployment`,
  `production_execution`, `credential_management`, `governance_changes` and `self_approval` to
  `false`.
- A negative result and a contradiction are preserved, not deleted.

## 9. What was not tested

- A real network partition (a delayed delivery is modelled in-process).
- A compromised host with root (the threat model is process-level).
- A malicious resource that ignores the lock (the lock is advisory).
- Production MCPGate traffic (E87 staging evidence is preserved; E88 did not touch production).
- An independent third-party attack (the lab is same-project).

These are stated as limits, not as passes.
