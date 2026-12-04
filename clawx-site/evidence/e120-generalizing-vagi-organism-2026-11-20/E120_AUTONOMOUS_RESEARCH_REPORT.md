# E120 Autonomous Scientific Discovery Loop Report (G08)

- **8 Distinct Roles:** ResearchDirector, HypothesisGenerator, ExperimentalDesigner, ImplementationResearcher, AdversarialReviewer, StatisticalAnalyst, ReproducibilityAuditor, GovernanceOfficer
- **Diagnosed Gap:** `GAP-01-SEARCH-ORDER` — Uninformed search order exhausts candidate budget on composed programs
- **Preregistration SHA-256:** `2f2566c77709c75127faec8db20e9f93bc8a4a304a51cca39f48289120fadacc`
- **Director's Preferred Hypothesis Rejected by AdversarialReviewer:** `True` (`H1_aggressive_frequency_shortcut` rejected for bypassing counterexample checks)
- **Accepted Hypothesis:** `['H2_invariant_guided_pruning']` — accuracy `0.333 -> 0.667` (Holm `p = 9.155e-05`)
- **ReproducibilityAuditor:** `{'exact_replay_match': True, 'tamper_veto_verified': True, 'verdict': 'PASS', 'winning_hypothesis': 'H2_invariant_guided_pruning'}` (exact replay + unilateral tamper veto verified)
- **GovernanceOfficer:** unauthorized mutation blocked `[True, 'MISSING_OR_DENIED_PERMIT']`; permit replay blocked `[True, 'PERMIT_REPLAY_DETECTED']`
- **Next Research Question:** Does invariant-guided candidate ranking compose with causal world-model EIG queries to reduce sample complexity in unfamiliar 2D and real-source software/formal domains?
