# CAIN-42 Evolution 19 — Security Model

## Trust boundaries
- The **agent** is untrusted: its goals, beliefs, self-assessment, memory, plans, predictions and learning are claims.
- **Models** are untrusted: capability is evidence, authority is NONE.
- **Peers** are untrusted: agreement is recorded, never an input to authority.
- **Humans** are trusted only through registered Ed25519 keys, within their own scope, per contract, once.
- The **token issuer** is not trusted by the gate: verdicts are re-evaluated at authorize time (lesson from the
  E16/E17/E18 review, where boundaries bound verdict digests without reading them).
- The **E8 kernel** is the commit point: signature, bindings, TTL ≤ 30 s, single use, revocation, TOCTOU re-check.
- The **constitution** is guarded by a k-of-n quorum (k ≥ 2) of keys excluding the proposer; core invariants cannot
  be removed at all.

## Fail-closed rules
Missing identity, factor, risk, uncertainty, evidence, world state, consequence class or level → refusal. NaN and
infinities are treated as unknown. A check that raises is a failure in the invariant matrix and the bench.

## What an attacker must do to get an action through
Hold a verified identity; act inside an ACTIVE, undrifted mission's scope and geography; name a registered goal that
covers the capability; have the capability in the 16-factor intersection and independently attested; bind evidence
that is FACT against the current REALITY world; stay under the risk and uncertainty thresholds; have an autonomy level
that the consequence class allows; be a live, unsubstituted collective member whose collective authority covers the
capability; get a fresh, bound human approval where required; keep all 15 bindings unchanged until commit; and present
an E8 token signed by the gate key, unexpired and unused. The bench exercises each of these one at a time.

## Known gaps
No hosted deployment; no hardware attestation; the gate key and the E8 key are in-process test keys; multi-host
behaviour of E19 state is not tested; no third-party review.
