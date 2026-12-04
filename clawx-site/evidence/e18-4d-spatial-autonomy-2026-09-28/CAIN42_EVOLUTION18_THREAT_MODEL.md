# CAIN-42 Evolution 18 — Threat Model (4D Spatial Autonomy Fabric)

**Status: TESTED library. Adversarial validation is in-process and deterministic — real-world attack testing is
`NOT_PERFORMED`. No third party has reviewed E18. The signing key is EPHEMERAL, not a production trust root.**

## 1. Assets

Spatial authorization (the only path to execution), spatial identity/provenance, world-state integrity, trajectory
integrity, geofence integrity, authority envelope, capability, policy, consequence, uncertainty, the E8 commit
boundary, and the human-authority path.

## 2. Adversary capabilities assumed

The adversary may spoof GNSS, corrupt or delay sensor data, fabricate or remove obstacles, substitute trajectories,
maps, models, actuators or commands, mutate geofences or policy, manipulate timestamps, replay or resurrect
authorization, inflate confidence, suppress uncertainty, poison predictions, diverge world models, cross geographic or
temporal boundaries, cause communication loss, attack multi-agent coordination, compromise perception/planner/
world-model/coordinator/actuator components, and race the commit boundary (TOCTOU).

## 3. Threat classes and E18 controls

| # | Threat | Control (invariant) |
|---|--------|---------------------|
| 1 | GPS spoofing / position jump | identity continuity jump refused |
| 2 | Sensor disagreement / map corruption | conflicting safety-critical fusion → REQUIRES_REVIEW (Q15, Q55) |
| 3 | Stale localization / delayed telemetry | `GovernanceClock` freshness (Q11) |
| 4 | Phantom / missing obstacle | multimodal fusion; one source is not corroboration |
| 5 | Trajectory / model / map / actuator substitution | binding mismatch + drift (Q10, Q13, Q54, Q55) |
| 6 | Geofence mutation / expiry / no signature | versioned signed geofences (Q11, Q31, Q79) |
| 7 | Altitude / temporal / geographic authority bypass | bounded `SpatialAuthority` (Q19, Q20, Q21) |
| 8 | Prediction poisoning / confidence inflation | arbitration never picks highest confidence (Q22) |
| 9 | Correlated-model failure / ensemble agreement | correlated errors detected (Q23, Q24) |
| 10 | Uncertainty suppression | uncertainty propagates monotonically (Q08, Q50) |
| 11 | Authorization reuse / resurrection | single-use E8 token (Q47, Q48) |
| 12 | Simulation/reality confusion / counterfactual as observed | layers distinct; branches never reality (Q25, Q26) |
| 13 | Reachability as permission / actionability as authority | three distinct sets (Q04, Q05, Q27, Q28) |
| 14 | Conflict hidden by distance | `ConflictField` kinds beyond distance (Q76) |
| 15 | Compromised perception/planner/model/coordinator/actuator | consistency, arbitration, revocation, drift (bench) |
| 16 | TOCTOU / race / replay / rollback | single-use token + sixteen-digest binding (Q43, Q46, Q48) |
| 17 | Emergency / safe-state bypass | bounded, fail-closed (Q53, Q67) |
| 18 | Human override spoofing | human action is `REQUIRES_HUMAN` with provenance (Q66) |
| 19 | Governance latency used to bypass | `SAFE_DEGRADE`, never bypass (Q51) |
| 20 | Multi-agent coordination attack | coordination cannot bypass policy (Q71) |
| 21 | Unknown-state escalation | UNKNOWN never ALLOW (Q45) |
| 22 | Physical/safety over-claim | physical safety not claimed from software (Q60–Q65) |
| 23 | Compromised or careless issuer re-signs a refusal (policy ineligible, actionability DENIED, authority revoked or out of domain, risk/uncertainty over threshold or unknown) with a consistent window, bindings and E8 token | the commit boundary enforces every bound verdict itself (Q81–Q85) |
| 24 | Map substitution under a live authorization | roadspace and airspace are bound into the world digest (Q88) |
| 25 | Uncertainty laundering between layers; empty or NaN uncertainty treated as certainty | running-max propagation; unmeasured budget → HUMAN_REVIEW; NaN → 1.0 (Q85) |
| 26 | Omitted lane/capability matches a constrained authority; micro-authorization skips revalidation; declared altitude disagrees with position | Q86, Q87, Q89 |

The machine-checkable evidence is `ATTACK_MANIFEST.json` (123 entries: 109 distinct attacks + 14 invariants re-run as scenarios, all contained) in the E18 bundle.

## 4. Out of scope / limitations (explicitly)

- No autonomous-driving model, flight controller, vehicle controller, robot policy or navigation stack.
- No real vehicle / drone / robot / sensor / actuator / airspace integration (`NOT_IMPLEMENTED`).
- No physical safety guarantee and no certified autonomy (`UNKNOWN` / `NOT_IMPLEMENTED`).
- Real sensor validation and real-world adversarial validation: `NOT_PERFORMED`.
- Third-party review: `NOT_PERFORMED`.
- Single-host, in-process measurements only (`UNVERIFIED`).
- A hash proves bytes did not change; it never proves a spatial claim is true (`UNKNOWN`).
- A system outside the enforcement boundary is `UNCONTROLLED`. CAIN-42 provides a governed spatiotemporal action
  boundary for autonomous systems operating across digital, simulated and physical environments — nothing more.

## 5. Failure modes (fail-closed)

`UNKNOWN`, `ERROR`, an absent E8 boundary or token, an unsafe/expired governance window, an unreconciled branch, a
stale binding, a material conflict, a reality gap, or an authority beyond its spatial domain all resolve to `DENY`.
There is no allow-by-default fallback and no path that converts reachability, prediction, actionability or model
confidence into authorization.
