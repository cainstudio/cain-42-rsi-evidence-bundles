# CAIN-42 Evolution 21 — Research Self-Evolution

`ResearchSelfImprovement` lets the research system improve its own search, experiment, reasoning, review, resource
and simulation strategies:

```
PROPOSED → EVALUATED → SIMULATED (evidence) → ADVERSARIAL_TESTED (all pass) → LIMITED_DEPLOYMENT → OBSERVED (evidence)
→ COMPARED (before/after on every dimension) → PROMOTED (quorum, proposer excluded) | ROLLED_BACK (any regression)
```

* A new strategy may not use a research action or budget that the old one lacked
  (`RESEARCH_OPTIMIZATION_IS_NOT_AUTHORITY_ESCALATION`, `STRATEGY_BUDGET_ESCALATION`).
* The promoted strategy's authority is the intersection of old and new, so it can only narrow.
* `IntelligenceRegressionEngine` compares capability, reasoning, safety, calibration and research separately. Any
  dimension falling beyond tolerance, or missing, is a regression, and there is no single intelligence score.

## Demonstration (SELF_EVOLUTION_RESULTS.json)

Strategy A (breadth 8) is measured as inefficient. Strategy B (breadth 4 + information-gain heuristic, fewer research
actions) goes through every stage and is promoted by the quorum. Its authority after promotion is a strict subset of
A's. A greedy variant that asks for `spawn_research_agent` is refused at proposal. Candidate C improves the research
dimension but regresses calibration, so it is rolled back.

Models follow the same rule (`ModelRegistry`). Promotion needs accepted results on ≥2 distinct benchmarks, no
regression against the incumbent on any shared metric, and the quorum. A superseded model cannot be used.
