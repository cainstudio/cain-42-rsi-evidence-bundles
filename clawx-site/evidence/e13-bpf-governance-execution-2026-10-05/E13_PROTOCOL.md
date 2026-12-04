# E13 BPF Governance Protocol (v2)

Implemented by `cain/govbpf/`; independently checked (zero CAIN imports) by `verification/govbpf/verify_e13.py`.

## Primitives

`digest(domain, obj) = SHA-256(canonical_json({"d": domain, "o": obj}))`; Merkle roots are RFC 6962;
signatures are Ed25519 over canonical JSON. No custom cryptography.

A **quorum certificate** for schema S is `{schema: S, body, sigs: [{replica, sig}]}` with signatures over
`{"d": S + ".qc", "o": body}`. Valid iff at least `threshold` distinct genesis replicas signed validly
(default N = 4, threshold = 3).

## Governance state

`{tenant, epoch, replicas, threshold, active, revoked{AUTHORIZATION, LEASE, AGENT}, quarantined, used_nonces, history}`.
`governance_root` is the Merkle root over tenant, epoch, replicas+threshold, active (policy hash, program hash),
revoked, quarantined and the history of certificate body digests. Consumed nonces are local replay state and are
not part of the root.

| Change | Certificate schema | Rule |
|---|---|---|
| Activate policy | `cain.govbpf.activation.v2` | `new_epoch = epoch + 1`, `prev_root = governance_root`, and the receiving node recompiles the policy itself; policy hash and program SHA-256 must match the certified ones |
| Revoke / quarantine / release | `cain.govbpf.revocation.v2` | same epoch, `prev_root = governance_root`; kinds AUTHORIZATION, LEASE, AGENT, QUARANTINE_AGENT, RELEASE_AGENT; a revoked agent cannot be released; there is no kind that adds replicas, changes the threshold or grants anything |

## Compiler

Canonical policy (`cain.govbpf.policy.v2`: scope_comm, write/exec prefixes ending in `/`, IPv4 allowlist, version,
mode ENFORCE) → `cain.ebpf_enforcer.compile_policy` → bpftrace program text → `program_sha256`.
Deterministic. The kernel program confines only threads that exec the sandbox binary, plus their fork/clone
descendants; renaming the process does not leave scope. It denies with `-EPERM` via `bpf_override_return`.
Paths match prefixes only at a `/` boundary, any path containing `/..` is denied, and the full PATH_MAX is read.

## Execution authorization

`cain.govbpf.authorization.v2` body: authz_id, decision ALLOW, tenant, E11 lease (`lease_body`), lease_digest,
governance_epoch, governance_root, policy_hash, program_sha256, workload {scope_comm, binary_sha256},
write_scope, code_sha256, nonce, issued_ms, expires_ms (no later than the lease), plus the quorum certificate.

Verification denies, by name, anything other than: valid QC; ALLOW; same tenant; lease digest; current epoch,
policy, program and governance root; not revoked, not quarantined; identity; nonce unused; inside the time window
and the lease; matching workload binary; exact code; scope within the policy; lease resource within the scope.
Any exception is a denial.

## Execution and receipt

The executor compiles the active policy narrowed to the authorization's write scope and attaches it. It refuses
unless the program file actually loaded hashes to that artifact. It then consumes the nonce, runs the exact
code, and signs a `cain.govbpf.receipt.v2`. The receipt binds the authorization digest, active/enforced/loaded
program hashes, code hash, return code, stdout hash, governance root/epoch and the Merkle root of the kernel
observations (DENY events). A denial receipt records `spawned: false`.

## Artifact set (what the verifier reads)

`genesis.json`, `events.json` (ACTIVATION, AUTHORIZATION (+code), REVOCATION, RECEIPT (+observations), in
order), `trust.json` (executor public key), `checkpoint.json` (replica-signed final root), and optionally
`programs/<sha>.bt`. Public bundles omit `programs/`, so program text is checked only as a commitment.
