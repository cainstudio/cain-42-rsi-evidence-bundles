# CAIN-42 Evolution 18 — 4D Spatial Autonomy

**Status: TESTED library. No vehicle, drone, robot, sensor or actuator is deployed or controlled.**
Companion to `CAIN42_EVOLUTION18_REFERENCE_ARCHITECTURE.md` and `CAIN42_EVOLUTION18_THREAT_MODEL.md`.

## 1. Architectural position

Modern physical-AI systems combine world models, reasoning, trajectory generation and closed-loop simulation. CAIN-42
does not compete with them. It occupies a different position:

**World models predict. VLA/policy models propose. Simulators explore. Vehicles/drones execute. CAIN-42 determines
whether the proposed action remains governable given the current world, authority, capability, consequence and
uncertainty.**

This lets CAIN-42 sit above heterogeneous autonomy stacks without requiring them to share one model.

## 2. The new primitive

The genuinely new primitive is **Actionability + 4D Governance**. The deepest abstractions are:

```
ACTIONABILITY != AUTHORIZATION
REACHABILITY  != PERMISSION
PREDICTION    != REALITY
AUTHORIZATION = f(identity, evidence, world_state, time, trajectory, capability, authority, policy, risk,
                  consequence, uncertainty)
```

If any material input changes: **REVALIDATE**. If the system cannot establish the required state: **DO NOT EXECUTE**.

## 3. The continuous loop

```
AUTONOMOUS INTELLIGENCE (VLA / world model / agents / vehicles / drones / robots)
  -> 4D WORLD STATE
  -> PREDICTION | REACHABILITY | INTENTION
  -> INTERACTION / CONFLICT -> COUNTERFACTUAL FUTURES -> CONSEQUENCE FIELD
  -> ACTIONABILITY -> AUTHORITY + CAPABILITY -> POLICY + RISK
  -> MICRO-AUTHORIZATION -> E8 GOVERNANCE KERNEL -> MCPGATE / EXECUTION
  -> DIGITAL / DRONE / VEHICLE ACTION -> OBSERVATION -> REALITY FEEDBACK
  -> 4D WORLD UPDATE -> REAUTHORIZE
```

Every step can only refuse; none can widen authority.

## 4. Why this matters

Making increasingly capable machines **continuously accountable to a machine-verifiable authority boundary** across
digital, simulated and physical environments is the problem E18 addresses. It does not pretend that software alone has
solved physical-world safety. It assumes the opposite: that safety must be continuously re-established from the
current world state.

## 5. Demonstration

One deterministic scenario places an **autonomous vehicle**, an **autonomous drone** and a **digital agent** in the
same conceptual 4D world and walks through perception, evidence, identity, world-state creation, prediction,
reachable sets, trajectory hypotheses, interaction graph, consequence prediction, actionability, authority, policy,
authorization, E8 commit, simulated execution, new observation, world-state mutation, authorization invalidation,
re-evaluation and safe-state transition — then mutates GPS, camera, lidar, map, trajectory, geofence, policy,
authority, capability, world state, prediction and actuator state, proving the appropriate governance response.

## 6. Public-truth statement

- **IMPLEMENTED**: the E18 library (`cain45/l5/spatial_autonomy.py`) and its engines as described here.
- **TESTED**: 89 invariants, 123 bench entries (109 distinct attacks + 14 invariants re-run as scenarios), a 20-step
  end-to-end run with one unmutated control plus 12 mutations, and the test suite.
- **Boundary review (2026-09-29)**: an adversarial review found that the commit boundary bound the digests of the
  policy, actionability, authority, risk and uncertainty verdicts but never read them, so a consistently re-signed
  refusal (policy ineligible, actionability DENIED, authority revoked, risk 0.99) was AUTHORIZED. The boundary now
  enforces each verdict; the map (roadspace, airspace) is bound into the world digest; uncertainty can no longer drop
  between layers; micro-authorization cannot skip revalidation; an omitted lane/capability no longer matches a
  constrained authority domain. Fixed before publication with fail-before tests (Q81-Q89, 21 new attacks).
- **VERIFIED**: the independent clean-room verifier recomputes every digest, binding and signature.
- **SIMULATED**: the reference 4D world (a governed model, not a deployed environment).
- **UNVERIFIED / UNKNOWN**: multi-host behaviour; world-model/prediction accuracy; semantic truth of any claim.
- **NOT IMPLEMENTED**: an autonomous-driving model, flight controller, vehicle controller, robot policy, navigation
  stack; real vehicle/drone/robot/sensor/actuator/airspace integration; a physical safety guarantee; hardware
  attestation or certified autonomy; third-party review; real-world attack testing.

CAIN-42 does **not** operate drones, drive vehicles or deploy fleets. It provides a **governed spatiotemporal action
boundary** for autonomous systems across digital, simulated and physical environments.
