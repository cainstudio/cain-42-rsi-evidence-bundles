# E12 Trust Network State — v2 specification

Implemented by `cain/govnetwork/state.py`; independently re-implemented (zero CAIN imports) by
`verification/govnetwork/cleanroom/trustnet_verifier.py`. Both must accept and reject the same operations
and produce the same root (seeded differential test, 2,000 random operations).

## State

`schema = cain.trustnet.state.v2`. Sections committed by the root, in order:
`governance, epoch, identities, capabilities, trust_edges, contracts, interactions, revocations, incidents, chain`.

- `governance = {governors: {id: base64 Ed25519 public key}, threshold}` — fixed at genesis.
- `state_root` = RFC 6962 Merkle root over `[name, digest("cain.trustnet.section." + name, section)]`.
- `digest(domain, obj) = SHA-256(canonical_json({"d": domain, "o": obj}))` (sorted keys, compact).

## Operation

`op = {"body": {...}, "sigs": [{"signer", "sig"}]}`; `op_id = digest("cain.trustnet.op.v2.id", body)`.
A signature is Ed25519 over `canonical_json({"d": "cain.trustnet.op.sig.v2", "o": body})`.

Checked in this order; the first failure rejects and leaves the state byte-identical:

1. `body.type` known; `body.domain == state.domain` (WRONG_DOMAIN)
2. `op_id` not seen (REPLAYED_OP); `ts_ms` integer and `>= last_ts`; `epoch == state.epoch`
3. at least `threshold` distinct governors signed the body (UNAUTHORIZED_OP)
4. the type's own rule (below)

| Type | Rule (abridged) |
|---|---|
| REGISTER_IDENTITY | new id, not revoked, non-empty key not used by any identity |
| REGISTER_CAPABILITY | provider live; `expires_ms` integer > now |
| TRUST_TRANSITION | `value_bp` integer in [-10000, 10000]; positive values only on layer VERIFIED, never self; a VERIFIED raise cites a COMPLETED interaction between exactly these two parties, at most once per direction; layer REVOKED revokes the target |
| REGISTER_CONTRACT | parties distinct and live; certificate exists, not revoked, provided by the receiver for this capability; `now < valid_until <= cert.expires`; never `grants_permission` |
| RECORD_INTERACTION | contract live, not revoked, not expired; parties and certificate live; result in COMPLETED/FAILED/DENIED; 64-hex `proof_digest` (the E11 proof the governors verified) |
| REVOKE | kind IDENTITY/CAPABILITY/CONTRACT/DOMAIN; subject exists in its table; monotone |
| RECORD_INCIDENT | affected identity known; severity LOW..CRITICAL; 64-hex evidence root |
| ADVANCE_EPOCH | `new_epoch == epoch + 1` |

No operation grants authority. Trust is evidence, not permission.
