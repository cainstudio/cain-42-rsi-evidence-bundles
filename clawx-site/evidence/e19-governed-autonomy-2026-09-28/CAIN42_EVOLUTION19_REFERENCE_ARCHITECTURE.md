# CAIN-42 Evolution 19 — Reference Architecture

```
AGENT → IDENTITY → MISSION → GOALS → BELIEFS/EVIDENCE → WORLD STATE → INTENT → PREDICTION → TRAJECTORY →
CONSEQUENCE → AUTHORITY → CAPABILITY → AUTHORIZATION → ACTION → EXECUTION → OBSERVED OUTCOME →
REALITY COMPARISON → LEARNING/STATE UPDATE → RE-AUTHORIZATION → NEXT ACTION
```

## Layering (reuse, not duplication)

- **E8 governance kernel** (`cain45/l5/kernel.py`): `CanonicalAction`, `GovernanceAuthorizationToken`,
  `ActionCommitBoundary`. E19 does not replace it. `ActionContractGate.canonical_action` maps a contract onto an E8
  action (world root, policy root, capability commitment, authority commitment, trajectory, consequence, and the
  contract digest plus all 15 bindings in the parameters), and AUTHORIZED means E8 COMMITTED.
- **E18 4D world** (`cain45/l5/spatial_autonomy.py`): the end-to-end scenario runs against E18's
  `ActionableWorld4D`; a world mutation changes its digest and invalidates the bound E19 contract.
- **E17 collective lesson**: E19's collective authority is the intersection of live members and the grant, like E17;
  agreement is recorded but is never an input to authority.

## The gate (the one E19 commit path)

1. `verdict_reasons`: fields present; agent matches; not a fork/simulation; identity verified; contract TTL and time
   window; mission ACTIVE, undrifted, in scope (agent, capability, geography, target); goal registered, not
   terminated, covers the capability; effective authority COMPILED and contains the capability; verified capability;
   every evidence claim is FACT; world is REALITY and current; risk and uncertainty known and under threshold;
   consequence class needs a minimum autonomy rank; collective membership and collective authority; sealed runtime
   graph unchanged; human approval where required.
2. `invalidation`: any of identity, passport, credential, mission, goals, beliefs, world, spatial, trajectory, policy,
   model, capability, authority, collective or human-authority digests changed since the contract was bound.
3. Only if both are empty: E8 `authorize` then `commit` (TOCTOU re-check, single-use token, revocation).

Tokens are issued only for contracts whose verdicts pass (`issue_token`), but the gate never trusts that: a token a
compromised issuer signs over a refusing state is still refused (bench category `reissued_refusal`, invariant G100).

## Autonomy is derived

`derive_autonomy_level(identity, trust, evidence count, uncertainty, anomalies, revoked, contained, recovering,
supervision)`: higher levels need more trust, more independent evidence and less uncertainty; each consequence class
needs a minimum rank (low 2, medium 3, high 4, critical 5). `autonomy_function` combines the level with the compiled
authority and verified capabilities, and any deficiency (mission, goals, beliefs, world, model) zeroes authority.
