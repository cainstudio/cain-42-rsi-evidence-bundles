# E120 Architecture Diagram & Implementation Map (FIRME AI CORPORATION)

```
OBSERVE / PERCEIVE
   │
   ▼
[cain/e120/world_model.py]  ── Causal World Model (do() interventions, EIG, Bayesian changepoint shift revision)
   │
   ▼
[cain/e120/memory.py]       ── 8-Layer Provenance Memory (episodic, semantic, procedural, causal, experimental, failure, governance, provenance)
   │
   ▼
[cain/e120/research_loop.py]── 8-Role Scientific Loop (Director, HypGen, Designer, Impl, AdversarialReviewer, Analyst, ReproAuditor, GovOfficer)
   │
   ▼
[cain/e120/generalization.py]─ Unified Generalization Engine (invariant extraction, macro+schema induction, counterexample falsification, neg-transfer gate)
   │
   ▼
[cain/e120/self_improve.py] ── Controlled Self-Improvement (14 candidates × 5 splits, retention & rollback, immutable governance boundary)
   │
   ▼
[cain/e120/verticals_and_transfer.py] ── 5 Real-Source Verticals (SW, Cyber, Data, Science, Z3/SymPy Formal) + 6 Transfer Pathways (4+ pos, 2 neg rejected)
   │
   ▼
[cain/e120/collective.py]   ── Matched-Compute Collective (6 architectures + homogeneous control)
   │
   ▼
AGENT PROPOSES ─► CAIN DECIDES ─► [cain/mcp_proxy.py + cain/quarantine.py] ENFORCES ─► RESOURCE EXECUTES ─► HASH-CHAINED LEDGER REMEMBERS
   │
   ▼
[cain/e120/mission_12h.py]  ── Real Wall-Clock 12-Hour Governed Mission (SIGTERM resume, 0 duplicates, honest PARTIAL/RUNNING until 43,200 s)
   │
   ▼
[scripts/e120/verify_e120_offline.py] ── Clean-Room Stdlib Offline Verifier (0 CAIN imports)
```
