# CAIN-42 Evolution 18 — 4D Spatial Autonomy Fabric (Reference Architecture)

**Status: TESTED library. Not hosted. No vehicle, drone, robot, sensor or actuator is deployed or controlled.**
This documents the E18 fabric in `cain45/l5/spatial_autonomy.py`, a strict extension of E15 (spatial + physical),
E16 (temporal + causal) and E17 (multi-agent collective action).

## 1. The actionable 4D world

Not merely "what is there?" but:

```
WHAT IS THERE? -> WHAT IS IT DOING? -> WHERE CAN IT GO? -> WHAT IS IT LIKELY TO DO NEXT?
-> WHAT CAN WE SAFELY DO? -> WHAT HAPPENS IF WE DO IT? -> DO WE HAVE AUTHORITY?
-> IS THAT AUTHORIZATION STILL VALID RIGHT NOW?
```

## 2. Governance path

```
SENSORS -> PERCEPTION -> MULTIMODAL EVIDENCE -> 4D WORLD STATE -> ENTITY TRACKING -> INTENT ESTIMATION ->
PREDICTED TRAJECTORIES -> REACHABLE SETS -> INTERACTION GRAPH -> COUNTERFACTUAL FUTURES -> CONSEQUENCE FIELD ->
GOVERNANCE EVALUATION -> AUTHORITY -> CAPABILITY -> POLICY -> RISK -> TRAJECTORY AUTHORIZATION ->
E8 GOVERNANCE KERNEL -> EXECUTION -> OBSERVATION -> RE-PREDICTION -> RE-AUTHORIZATION
```

This is a continuous control loop. CAIN-42 does not replace AV foundation models, VLA models, perception models,
world models, flight controllers, vehicle controllers, robot policies, navigation stacks, autopilots or
safety-certified control systems. It **governs** them. Model output never becomes authority.

## 3. Core structures

- `EntityState4D` at (X, Y, Z, T) with velocity, acceleration, angular velocity, orientation, dimensions,
  classification, provenance, a covariance that is never collapsed, and a `layer` (`OBSERVED`, `PREDICTED`, …).
- `ActionableWorld4D`: versioned, hash-chained, branchable; entities, environment, geofences, roadspace, airspace,
  policy, reachable sets, trajectory fields, interactions, uncertainty.
- `ReachabilityEngine` / `ReachableSet`: **PHYSICALLY_REACHABLE**, **POLICY_PERMITTED** and **AUTHORIZED** are three
  distinct sets; a reachable set is never an authorized set.
- `TrajectoryHypothesis` / `TrajectoryField`: multiple hypotheses, each with probability, assumptions, source model,
  version, horizon, uncertainty, consequence estimate and interaction dependencies; a prediction is never reality.
- `AgentIntentField` / `IntentHypothesis`: probabilistic intent (continue, stop, yield, turn, merge, climb, land,
  hover, reroute, …); intent is evidence, never authority.
- `IntentTrajectoryConsistencyEngine`: intent/trajectory vs physics, mission, capability, policy; material
  inconsistency increases uncertainty or forces re-evaluation.
- `SpatialInteractionGraph`: approaching, following, crossing, merging, overtaking, converging, separating, formation,
  conflict, dependency, cooperative, potential collision — evolving continuously.
- `ConflictField`: spatial, temporal, trajectory, altitude, lane, intersection, resource, actuator, kinematic, policy,
  authority, capability conflicts. Safety is never reduced to a distance threshold.
- `TimeToConsequenceEngine`: time to collision / boundary violation / resource conflict / mission failure /
  irreversible state / human exposure / policy violation — each with uncertainty (`TTC = 2.4s ± uncertainty`).

## 4. Authorization as a function of world state

`GovernanceWindow` binds **TIME + SPACE + STATE + TRAJECTORY + AUTHORITY** (plus policy), not merely time:
`AUTHORIZATION = f(identity, evidence, world_state, time, trajectory, capability, authority, policy, risk,
consequence, uncertainty)`. If any material input changes, **REVALIDATE**; if the required state cannot be
established, **DO NOT EXECUTE**.

`MicroAuthorization` authorizes small bounded increments (`EXECUTE NEXT GOVERNED ACTION WINDOW`, then OBSERVE →
REVALIDATE → PREDICT → REAUTHORIZE → CONTINUE). `SpatialAuthority` constrains authority by region, altitude, road,
lane, facility, zone, restricted area, mission boundary and temporal window.

## 5. Airspace, roadspace, policy, geofences

- `GovernedAirspace`: altitude bands, geofences, dynamic exclusion zones, launch/landing/emergency zones, corridors,
  separation, weather and communication constraints. Safe autonomous navigation governance only; **no weapon
  targeting or offensive autonomy**.
- `GovernedRoadspace`: topography, lanes, intersections, controls, closures, construction, speed limits, vehicle
  classes and pedestrian zones, bound directly to trajectory governance.
- `SpatialPolicyCompiler`: compiles policy into machine-evaluable constraints and returns **ELIGIBLE**, never
  AUTHORIZED.
- `DynamicGeofence` / `GeofenceRegistry`: versioned, signed, time-bounded, provenance-bearing, revocable; a material
  change invalidates affected authorization.

## 6. Identity, fusion, models, ensembles, futures

`SpatialIdentityBinding` prevents ENTITY A silently becoming ENTITY B. `MultimodalSpatialFusion` fuses camera, lidar,
radar, GNSS, IMU, maps, telemetry, thermal, depth, external agents and world models, tracking agreement, disagreement,
confidence, provenance, freshness and independence; conflicting safety-critical evidence never silently resolves to
ALLOW. `WorldModelArbitrationEngine` compares identity, version, lineage, state, prediction, confidence, calibration,
history, domain and environment and **never simply selects the highest confidence**. `PredictionEnsemble` detects
consensus, disagreement, correlated errors, outliers and drift (three models trained on the same data are not three
independent sources). `SpatialFutureTree` branches CONTINUE / STOP / SLOW / YIELD / REROUTE / ALTITUDE_CHANGE / LAND /
SAFE_STATE; simulation remains simulation.

## 7. Actionability and selection

`ActionabilityEngine` returns an `ACTIONABILITY_STATE`: ACTIONABLE / CONDITIONALLY_ACTIONABLE /
REQUIRES_REVALIDATION / REQUIRES_HUMAN / SAFE_STATE_ONLY / DENIED / UNKNOWN — from physical/temporal/spatial
feasibility, policy permission, capability and authority availability, consequence and uncertainty acceptability and
execution-boundary reachability. `GovernedActionSet` evaluates the whole action space. `ConsequenceAwareActionSelection`
ranks by feasibility, authority, risk, consequence, uncertainty, reversibility, mission and policy; the result is a
**PROPOSAL** until E8.

## 8. Uncertainty and clocks

`UncertaintyBudget` tracks perception/localization/prediction/model/identity/communication/actuator/environment
uncertainty and responds REAUTHORIZE / DEGRADE / SAFE_STATE / HUMAN_REVIEW. Uncertainty **propagates** and may not
disappear between layers. `GovernanceClock` tracks sensor/world/prediction/authorization/policy/geofence/trajectory/
model/evidence age. `GovernanceLatencyBudget` returns SAFE_DEGRADE, never governance bypass.

## 9. Domain fabrics, twin, gap, replay, boundary

`DroneAutonomyFabric` and `VehicleAutonomyFabric` are domain-neutral proposal interfaces (takeoff, navigate, waypoint,
altitude change, hover, land, return / trajectory, lane change, merge, intersection, stop, yield, route, degraded,
safe state). They never directly control hardware. `CrossDomainSpatialGovernance` supports DRONE / CAR / ROBOT /
DIGITAL_AGENT / HUMAN_OPERATOR in one environment without a shared autonomy model. `GovernedSpatialDigitalTwin` keeps
REALITY / OBSERVED / MODEL / PREDICTED / SIMULATED / AUTHORIZED / EXECUTED distinct. `RealityGapMonitor` measures
PREDICTED vs OBSERVED vs EXECUTED. `SpatialIncidentReplay` reconstructs a consequential event from immutable evidence.
`SpatialCommitBoundary` binds **sixteen** digests and hands a canonical action to the E8 kernel.

## 10. Verification

- **89 machine-checkable invariants** (`check_e18_invariants`, Q01–Q89; Q81–Q89 added by the 2026-09-29 boundary review).
- **123 bench entries** (`spatial_attack_bench`): 109 distinct attacks, each a real assertion, plus 14 invariants re-run
  as scenarios (reported separately as `reused_invariant_scenarios`).
- A **20-step end-to-end run** with one unmutated control and **12 mutations** (`end_to_end_demo`); each mutation changes
  the thing it names (GNSS position, roadspace map, policy, authority, capability, actuator feasibility, ...).
- The commit boundary **enforces** the verdicts it binds (`SpatialCommitBoundary.verdict_reasons`): policy eligibility,
  ACTIONABLE state, authority revocation and spatial domain, risk and uncertainty thresholds (unknown refuses), and
  trajectory/entity identity.
- An independent **clean-room verifier** (`scripts/cain45/verify_e18.py`) importing no CAIN code.

## 11. What E18 is not

E18 is not an autonomous-driving model, a flight controller, a vehicle controller, a robot policy, a navigation stack,
an autopilot or a certified control system. Real vehicle/drone/robot/sensor/actuator/airspace integration, hardware
attestation, real-world safety guarantees and third-party review are `NOT_IMPLEMENTED` / `UNKNOWN` / `NOT_PERFORMED`.
