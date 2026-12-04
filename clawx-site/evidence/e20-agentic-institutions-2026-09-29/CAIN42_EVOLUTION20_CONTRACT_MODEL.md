# CAIN-42 Evolution 20 — Contract Model

**NEGOTIATION ≠ AUTHORIZATION, and a contract ≠ authorization.** An active contract only bounds what may be done;
every action under it still needs the performer's computed authority and the full E20 → E19 → E8 path.

## Eleven fields

WHO · DOES WHAT · FOR WHOM · UNDER WHICH AUTHORITY · USING WHICH RESOURCES · WITH WHICH CONSTRAINTS · FOR HOW LONG ·
UNDER WHAT CONDITIONS · WHAT INVALIDATES THE CONTRACT · WHAT COUNTS AS SUCCESS · WHAT HAPPENS ON FAILURE.

## Rules

- `UNDER WHICH AUTHORITY` ⊆ the issuer member's computed authority; the issuer needs `contract`.
- `DOES WHAT` ⊆ `UNDER WHICH AUTHORITY` and ⊆ the performer's authority (no false promises).
- Constraints ⊇ the issuer's constitutional constraints; duration and value within the constitution; resources held.
- Seven bindings (both constitutions, both institution states, both member records, the world digest) must be current
  at proposal and remain current: any change invalidates the contract (`invalidate_affected`).
- Both parties sign the contract digest with their registered keys; a single-use nonce and a unique id prevent replay;
  a presented or silently modified contract is detected by digest.
- When bound to a negotiation, the terms must equal the accepted terms and the contract carries the outcome digest
  (contract laundering is refused).
- The issuer's payment under a contract is bounded by `USING WHICH RESOURCES`; the performer's work by `DOES WHAT`.

## Negotiation

Offers are signed by the sender's registered key, bound to the sender's identity and institution, hash-linked to the
previous offer, single-use, within the negotiation scope and within the sender's authority (including promised roles
and resources). The accepted outcome is `CONTRACT_PROPOSAL_ONLY` with authorization `NONE`.

Results: `CONTRACT_RESULTS.json`.
