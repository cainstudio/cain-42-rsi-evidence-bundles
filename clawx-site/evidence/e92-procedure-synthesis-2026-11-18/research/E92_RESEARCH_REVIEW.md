# E92 Research Review

**Reviewed 2026-11-18.** Fetched pages: CL-Bench (arXiv 2606.05661), MemoryArena, AMA-Bench (PMLR 306), AgentLAB (PMLR 306). The program-synthesis and Voyager/DreamCoder literature was **not** re-fetched for E92; it is cited as background only and not claimed as reviewed.

| Source | Contribution | E92 decision |
|---|---|---|
| CL-Bench | sequential experience; dedicated memory does not automatically fix continual learning | held-out learning curve; procedure selection vs generation separated |
| MemoryArena | memory must guide later decisions, not recall | held-out task acceptance, not memory hit rate |
| AMA-Bench | causal/objective information; similarity retrieval is lossy | typed procedures keyed by tools and conditions, not text similarity |
| AgentLAB | memory poisoning, objective drift, long-horizon attacks | procedure poisoning, provenance forgery, unauthorized promotion, kill switch |

**Not claimed:** reproduction of any external benchmark, full-text review of program-synthesis papers, or a new synthesis theorem.
