# E28 — Core Technical Mechanisms (reduction exercise)

Starting from the full repository, remove cosmetic features, CRUD, standard authn, ordinary RBAC/policy,
commodity gateway behaviour and duplicated infrastructure. The irreducible mechanisms that were actually
built and tested in this body of work are:

## M1 — Continuously conditioned authorization
`INPUT`: control object + live conditions · `STATE`: identity/authority/trust/assurance/policy/context/
deps/revocation · `TRANSFORMATION`: conjunction with deterministic precedence · `GOVERNANCE RULE`:
hard conditions cannot be widened · `OUTPUT`: ALLOW/DENY/REVERIFY/DEGRADE/REVOKE/CONTEST · `EFFECT`:
permission is time-, scope-, context- and dependency-conditioned.

## M2 — Dependency-driven invalidation + authorization blast radius
`INPUT`: declared dependency hashes + dependency graph · `TRANSFORMATION`: compare current vs declared;
compute transitive dependents · `OUTPUT`: REVERIFY + affected set · `EFFECT`: a world/software change
invalidates exactly the affected authorizations (computed deterministically).

## M3 — Comparative control-selection proof
`INPUT`: candidate set + envelopes + evaluations · `TRANSFORMATION`: hard filter → Pareto → quorum →
select · `OUTPUT`: proof binding considered/rejected/reasons/rule · `EFFECT`: comparative auditability.

## M4 — Bounded assurance with continuous invalidation
`INPUT`: E22 verification result + dependencies · `TRANSFORMATION`: bounded level A0–A5 with validity/
freshness/deps · `OUTPUT`: assurance object or invalidation · `EFFECT`: assurance is never permanent.

## M5 — Enforcement-boundary integration (real MCPGate)
`INPUT`: control/assurance/trust gate · `TRANSFORMATION`: tighten-only consultation at the live
`MCPTransparentInterceptor` · `OUTPUT`: ALLOW or DENIED · `EFFECT`: revocation blocks real execution.

## M6 — Attenuating delegation + lineage
`INPUT`: parent control · `TRANSFORMATION`: subset checks on capability/action/resource/expiry/epoch ·
`OUTPUT`: child control or rejection · `EFFECT`: no authority amplification; child dies with parent.

## M7 — Independence-aware Byzantine quorum
`INPUT`: evaluations + independence profiles · `TRANSFORMATION`: union-find correlation merge + threshold ·
`OUTPUT`: APPROVED/… · `EFFECT`: correlated evaluators cannot inflate assurance.

## M8 — Cross-language independent verification
`INPUT`: portable proof package · `TRANSFORMATION`: independent Go re-implementation (stdlib only) ·
`OUTPUT`: VALID/INVALID · `EFFECT`: verification result is not an artefact of one implementation.

**What is *not* core:** the many site/UI, billing, telemetry and CRUD components elsewhere in the repo.
They are supporting/optional and are not claimed as differentiators.
