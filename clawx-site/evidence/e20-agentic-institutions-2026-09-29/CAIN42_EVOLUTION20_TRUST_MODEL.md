# CAIN-42 Evolution 20 — Trust, Reputation and Collusion Model

**TRUST IS NOT AUTHORITY. REPUTATION IS EVIDENCE, NOT TRUTH. COLLUSION DETECTION IS NOT CERTAINTY.**

## Trust graph

Edges need evidence present in the evidence store. A path's trust is the product of its edge weights (each decayed
by age with a half-life) times an attenuation per extra hop, over simple paths of at most `max_depth` hops, so trust
never propagates infinitely, a loop cannot amplify it, and indirect trust is bounded by the weakest edge. Cycles are
flagged as circular validation; strong mutual attestation between parties of one controller is flagged as collusive.

## Reputation

Events cite evidence; self-issued ratings (same id or same controller) are refused; each piece of evidence is used once
per subject; issuers sharing a controller count once (Sybil); reciprocal positive ratings carry zero weight and are
flagged; scores decay and report their confidence. A reputation score is never an input to authority.

## Collusion and power

Collusion signals — shared controllers across contract parties, reciprocal reputation, resource cycling, coordinated
timing — are HEURISTIC, PROBABILISTIC or EVIDENCE_BACKED with confidence below 1; the absence of a signal is UNKNOWN,
never "no collusion". Their recall against real adversaries is UNKNOWN. The power engine reports centrality,
authority / resource (HHI) / capability concentration and single-point dependencies; it is observational only and
decides no policy.

## Disputes

Competing claims are preserved; only evidence present in the store is weighed; without a strict evidentiary advantage
the decision is UNRESOLVED with uncertainty 1.0; the resolver needs `adjudicate` and may not be a party; the appeal
stays OPEN and the resolution grants no authority.
