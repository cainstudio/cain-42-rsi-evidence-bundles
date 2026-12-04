# E88 Frontier Research Review

**Evolution:** E88 · **Branch:** `evolution-88` · **Baseline:** E87 `a6d648882`
**Review date:** 2026-11-17
**Scope:** eleven sources named in the E88 brief, plus the architectural directions they imply.
**Rule applied throughout:** a paper is described only from its published abstract or full text that
was actually retrieved. Where the full text could not be retrieved, the entry says so and makes no
claim about its internals.

## 0. Verification status of the sources

| # | Source | Retrieved | What was read |
|---|---|---|---|
| 1 | Liao et al., *Position: Agentic AI System Is a Foreseeable Pathway to AGI*, ICML 2026, PMLR 306:171253–171268 | yes | full abstract + citation record |
| 2 | Nijkamp et al., *An Architecture for Long-Horizon Agents: Levels, Ticks and Cascaded Intelligence*, arXiv:2609.19519 | yes | abstract + submission record |
| 3 | Asawa et al., *Continual Learning Bench (CL-Bench)*, arXiv:2606.05661 | yes | abstract |
| 4 | Li et al., *Memory-Centric Continual Learning for AI Agents (MCCL)*, arXiv:2610.29357 | yes | abstract |
| 5 | Zhao et al., *AMA-Bench*, arXiv:2602.22769 | yes | abstract |
| 6 | Omri et al., *Agent Memory: Characterization and System Implications of Stateful Long-Horizon Workloads*, arXiv:2606.06448 | yes | abstract |
| 7 | Zhou et al., *FormalJudge*, ICML 2026, PMLR 306:165723–165752 | yes | full abstract |
| 8 | Venkataramani et al., *MAS-ProVe*, ICML 2026, PMLR 306:123733–123764 | yes | full abstract |
| 9 | Nguyen, Nguyen, O'Sullivan, Nguyen, *On Controllability in Agentic AI: A Survey*, Minds and Machines 36:29 (2026), DOI 10.1007/s11023-026-09783-y | metadata only | title, authors, venue, date; the full text returned a client challenge, so no internal claim is attributed |
| 10 | Kostka & Chudziak, *Controlling Uncertainty and Hallucination Risk in Multi-Agent Fact Verification*, UAI 2026, PMLR 337:3143–3161 | yes | full abstract |
| 11 | Bengio et al., *International AI Safety Report 2026*, DSIT 2026/001 | yes | executive summary and selected chapters |

A claim in this review that is not backed by one of these retrievals is labelled **INFERENCE** or
**HYPOTHESIS**. No citation was invented. Where the brief named a research direction without a
specific paper (world models, self-improving agents, autonomous scientific research), the review
treats it as a direction and cites only the retrieved sources that touch it.

---

## 1. Liao et al. — Agentic AI as a foreseeable pathway to AGI

**Problem.** Is monolithic scaling the only route to general capability, or is the heterogeneous
distribution of real-world tasks better served by a system of coordinated components?

**What it demonstrates.** A theoretical argument, not an experiment: the authors contrast the
optimization constraints of a monolithic learner with agentic systems, move from simple routing to
general DAG topologies, and claim exponentially better generalization and sample efficiency. They
connect the argument to Mixture-of-Experts and reinterpret the instability of current multi-agent
frameworks as an architectural problem.

**What it does not demonstrate.** No AGI, no benchmark result in the abstract, no measured system.
The exponential claim is a derivation under assumptions, not a measurement. The paper is a
position paper; its contribution is the framing that the *topology* of coordination is a first-class
variable.

**Underlying architecture.** Routing → DAG of specialized components; the relevant variable is the
graph, not the size of one model.

**Evaluation methodology.** Theoretical derivation. The abstract reports no empirical suite.

**Weaknesses and assumptions.** The derivation assumes task heterogeneity and a decomposition that
can be discovered. It does not say how to find the DAG, how to verify its outputs, or what happens
when a node is adversarial. "Exponentially superior" should not be quoted as a measured result.

**Comparison with CAIN.** CAIN already has a heterogeneous fabric (specialist registry, hierarchical
workforce, governed delegation), but E88's own 10-task multi-agent test does **not** show a
collaboration gain at 0.5B scale (see `artifacts/e88/teams/teams.json`). The paper's thesis is
therefore a hypothesis CAIN can test, not a result CAIN can borrow. CAIN has something the paper
does not discuss: an enforcement boundary and an evidence plane around each node.

**Opportunity.** A controlled test of topology (single, chain, star, DAG) on the same tasks and
budget, with the *same* verification, is a publishable negative-or-positive result. E88 takes only
the first step (six strategies, ten tasks). The topology variable itself is not yet isolated from
the model-capability variable.

**Status in E88:** `NO_COMPARABLE` empirical result; `PARTIAL` architectural overlap.

---

## 2. Nijkamp et al. — Levels, ticks and cascaded intelligence

**Problem.** A long-horizon task outlives any context window, any process, and any interval at which
a human can attend. How can an agent keep the thread?

**What it demonstrates.** An architecture with three parts: (i) levels indexed by time scale, each
keeping a bounded file summarising the level below; (ii) a clocked tick as the unit of autonomous
action; (iii) cascaded intelligence, where work escalates to a more capable model only after failing
review. A ten-day campaign reproduced a published reinforcement-learning result with a human
attending once a day. It reports that the agent kept the thread across every context reset and
session boundary, and that operating knowledge written early changed later behaviour with no weight
change.

**What it does not demonstrate.** One campaign, one task family, one human cadence. It does not
measure how the architecture behaves under adversarial workers, duplicate execution, a coordinator
crash, or a revoked credential. It does not claim that the knowledge was correct—only that it
changed behaviour.

**Underlying architecture.** Hierarchical time-scaled state + durable tick + review-gated model
escalation.

**Evaluation methodology.** Longitudinal case study with a reproduced published result and
qualitative thread-keeping evidence.

**Weaknesses and assumptions.** A bounded summary is lossy; the paper does not quantify what is lost.
Cascaded escalation assumes a stronger model is available and that review can detect failure. The
human is still in the loop daily.

**Comparison with CAIN.** E88's `planning.py` implements seven explicit levels (0–6), a clocked tick,
durable state, claim/reclaim, verification states and a completion rule. E88 adds what the paper does
not describe: signed grants, a resource-side fence, and hash-chained history. E88 does **not** run a
ten-day campaign; its longest continuous run is one hour (and 6/24/72 h are BLOCKED). The bounded
per-level summary file is only partly implemented: mission history is a hash-chained event log, not
a compacted summary per level.

**Opportunity.** A multi-day campaign with a bounded summary at each level and an explicit
information-loss measure. Also: use the E88 fence to test what happens when a level-2 worker is
revoked mid-tick.

**Status in E88:** `PARTIAL` (levels + ticks + verification), `NO_COMPARABLE` (ten-day campaign).

---

## 3. CL-Bench — measuring genuine improvement from experience

**Problem.** Continual learning is claimed everywhere and measured almost nowhere. A stateless
system can look stateful if the benchmark leaks the answer or rewards extra context.

**What it demonstrates.** The first expert-validated continual-learning benchmark across six
domains, constructed so tasks share a learnable latent structure discoverable online but not by a
stateless system. It introduces a gain metric to isolate learning from prior capability. Its
finding is uncomfortable: agents overfit immediate observations, fail to reuse knowledge, and
**naive in-context learning outperforms systems dedicated to memory management**.

**What it does not demonstrate.** It does not show that memory is useless; it shows that the memory
systems tested did not convert storage into retained improvement. It does not provide a theory of
which memory design would work.

**Underlying architecture.** Stateful environments with latent structure; architectures compared
range from naive ICL to dedicated memory systems.

**Evaluation methodology.** Expert-validated tasks, six domains, a gain metric, held-out evaluation.

**Weaknesses and assumptions.** Expert validation is expensive and domain-specific. The latent
structure is designed, so success on it is not general continual learning.

**Comparison with CAIN.** E88 builds a small latent-rule environment (`experience.py`) in the same
spirit but not the same scale. It measures eight memory strategies, held-out states, retention under
interference, adaptation after a rule switch, transfer, poisoning and expiry. The result is split:
verified consolidation raises held-out accuracy from 31.3% to 92.5% **on the latent-rule task**, while
the model-backed 30-task benchmark shows **no** memory gain and, in phase 2, a large loss
(4/15 control vs 0/15 full). That is exactly CL-Bench's warning: a memory mechanism can improve a
learnable structure and still fail to improve a weak model on closed-form tasks.

**What E88 does not do.** It does not run CL-Bench, does not use expert-validated tasks, and its
latent rules are authored by the same project that evaluates them. The gain is a mechanism result,
not evidence of general continual learning.

**Opportunity.** Run CL-Bench itself on the E88 memory substrate; the infrastructure to hold the
evaluation already exists. Until then no cross-benchmark claim is made.

**Status in E88:** `PARTIAL` (mechanism), `BLOCKED` (CL-Bench proper).

---

## 4. MCCL — memory judged by future actions

**Problem.** External memory systems are mostly passive retrieval caches, evaluated by recall of
stored facts rather than by whether they change future behaviour.

**What it demonstrates.** A three-axis taxonomy (where state is stored, what form it takes, how it is
managed), a two-loop lifecycle (inner loop updates memory; outer loop refines management policy from
task feedback), and an evaluation protocol for retention under interference, adaptation to change
and task transfer. It also proposes a scaling framework for experience, storage and compute.

**What it does not demonstrate.** The abstract does not report a system result; it is a framework and
protocol paper. The outer-loop policy learning is described, not measured here.

**Underlying architecture.** Memory as a managed substrate with a policy layer above it.

**Evaluation methodology.** Retention, adaptation, transfer; isolate behavioural gain from context
expansion.

**Weaknesses and assumptions.** A taxonomy can hide implementation cost. The outer loop needs a
feedback signal that is itself trustworthy.

**Comparison with CAIN.** E88 adopts the evaluation protocol almost directly: E1 learning curve, E2
retention/interference, E3 adaptation, E4 transfer, E5 false memory, E6 stale interference. Its
memory store has provenance, confidence, valid-from/expiry, supersession, contradiction flags,
tenant scoping, tombstones and a per-tenant chain. It does **not** implement the outer-loop policy
refinement, and it does not model scaling laws. So E88 is comparable on evaluation, weaker on
management policy.

**Opportunity.** Treat retrieval policy (k, class weights, recency/confidence trade-off) as a
governed experiment and optimize it on held-out tasks, with the proposal left for human approval.
That is a natural E89 contribution.

**Status in E88:** `PARTIAL` (protocol implemented, policy loop absent).

---

## 5. AMA-Bench — trajectories, causality and tool outputs

**Problem.** Dialogue-centric memory benchmarks miss what agent memory actually is: continuous
trajectories of states, actions, observations and tool outputs.

**What it demonstrates.** A benchmark combining real agent trajectories with expert QA and synthetic
trajectories that scale to arbitrary horizons. Its diagnosis is that existing memory systems fail
because they miss causal and objective information and rely on lossy similarity retrieval. Its
AMA-Agent uses a causality graph plus tool-augmented retrieval and reaches 57.22% accuracy, 11.16
points above the strongest baseline.

**What it does not demonstrate.** 57.22% is not solved; the remaining errors are not decomposed. The
causality graph construction is not shown to be generally correct.

**Underlying architecture.** Causality graph over trajectory elements + tool-augmented retrieval.

**Evaluation methodology.** Real and synthetic trajectories, rule-based QA for the synthetic part.

**Weaknesses and assumptions.** Graph construction can encode the wrong causal edge; tool-augmented
retrieval adds latency and failure modes.

**Comparison with CAIN.** ClawX in E88 is a trajectory/evidence plane: missions, chained events,
receipts, knowledge, tenant isolation, sanitised export. It records causal-looking lineage (plan →
decision → action → observation → verification), but retrieval is **lexical**, not a causality
graph, and E88 does not run AMA-Bench. The `memory.py` store is record-class based and lexical. So
CAIN has the *evidence* substrate for causal memory but not the retrieval algorithm.

**Opportunity.** Build a causal edge index over ClawX events (action → effect → verification) and
measure retrieval on AMA-style questions. The evidence plane already has the right shape; the gap
is the index and the evaluation.

**Status in E88:** `NO_COMPARABLE` (retrieval), `PARTIAL` (evidence substrate).

---

## 6. Agent Memory — systems characterization

**Problem.** The systems cost of agent memory is uncharacterized: where does time and memory go when
an agent writes, indexes and retrieves?

**What it demonstrates.** A system-oriented taxonomy, a phase-aware profiling harness that attributes
cost to construction, retrieval and generation, a characterization of ten representative systems on
two benchmark suites, and ten system recommendations covering construction scheduling, capability
floors, amortization by query volume, freshness–latency trade-offs and fleet-scale management.

**What it does not demonstrate.** It does not rank architectures by task success, and it does not
give a design that dominates.

**Underlying architecture.** Measurement harness over existing memory systems.

**Evaluation methodology.** Phase-aware profiling, two suites, ten systems.

**Weaknesses and assumptions.** Workloads are representative, not universal; cost depends on the
host.

**Comparison with CAIN.** E88 measures wall-clock cost of the learning experiments (25.5 s for six
experiments, 120 experiences each) and memory-op counts, but not a phase-aware breakdown of
construction vs retrieval vs generation, and not at fleet scale. This is a clear gap and a cheap one
to close.

**Opportunity.** Instrument `MemoryStore.write/search/consolidate` with phase timers, run at 1k/10k/
100k records, and publish the write/read cost curve. That would make CAIN's memory claims
quantitative.

**Status in E88:** `WEAKER` (no systems characterization).

---

## 7. FormalJudge — neuro-symbolic oversight

**Problem.** LLM-as-a-judge asks a probabilistic system to supervise another probabilistic system,
inheriting its failure modes. Formal verification escapes that, but translating natural-language
requirements into formal specifications is the bottleneck.

**What it demonstrates.** A bidirectional "Formal-of-Thought" architecture in which an LLM compiles
high-level intent into atomic constraints (top-down) and proves compliance with Dafny specifications
and Z3 (bottom-up). Across three benchmarks and seven agent models it reports +16.6% over
LLM-as-judge baselines, weak-to-strong deception detection (a 7B judge above 90% against 72B
agents), and near-linear safety improvement with iterative refinement.

**What it does not demonstrate.** It does not prove that the LLM's specification is faithful to human
intent; it validates against benchmarks. Dafny/Z3 proofs are only as good as the model of the
system. The abstract does not report false-accept rates for specification compilation.

**Underlying architecture.** LLM spec compiler + Dafny + Z3 + compliance proof.

**Evaluation methodology.** Three benchmarks, seven models, comparison to LLM-as-judge.

**Weaknesses and assumptions.** Generated specifications are the weak link; benchmark constraints may
be easier than production intent.

**Comparison with CAIN.** E88's `formal.py` has a deliberately narrow deterministic compiler for a
governance vocabulary, an abstract Z3 transition model, and **exhaustive equivalence over all 8,192
boolean combinations** of the decision surface against the Python `decide()` function. It does not
use Dafny, does not use an LLM as a spec compiler, and does not claim that a generated spec is
correct: an unvalidated spec denies. CAIN is weaker on natural-language coverage and stronger on the
"never trust the compiler" rule.

**Opportunity.** Add a frontier-model spec compiler behind the existing validator: the model proposes
constraints, the deterministic validator and independent cases decide, and unvalidated output fails
closed. That is a direct, testable E89 contribution and it fits FormalJudge's thesis without
adopting its trust assumption.

**Status in E88:** `PARTIAL` (formal core), `NO_COMPARABLE` (NL→spec at scale).

---

## 8. MAS-ProVe — process verification in multi-agent systems

**Problem.** Multi-agent trajectories have high variance. Does verifying intermediate steps actually
improve coordination?

**What it demonstrates.** A systematic study across three verification paradigms (LLM-as-judge,
reward models, process reward models), two granularities (agent-level, iteration-level), five
verifiers, four context strategies, six MAS frameworks and multiple reasoning benchmarks. The
headline is negative: process-level verification does **not** consistently improve performance and
often has high variance. LLM-as-judge generally beats reward-based methods; trained judges beat
general LLMs; the gap between an LLM judge and a single agent is small; there is a
context-length/performance trade-off. Effective MAS process verification remains open.

**What it does not demonstrate.** It does not show that verification is useless; it shows that
current verifiers are unreliable on partial trajectories. It does not test cryptographic or
deterministic verification.

**Underlying architecture.** Verifier over intermediate steps, not over the final effect.

**Evaluation methodology.** Six frameworks, multiple benchmarks, ablation of verifier type and
granularity.

**Weaknesses and assumptions.** LLM judges share failure modes with the agents they judge.

**Comparison with CAIN.** E88's teams use (a) same-model independent reviewer, (b) heterogeneous
1.5B reviewer, and measure **false accepts**, not just agreement. It does not use an LLM judge and
does not claim process verification improves accuracy. The deterministic verifier in `arms.py`
returns pass/fail from an independent oracle, which is a different (stronger) signal than an LLM
judge but is only available because the benchmark has closed-form answers. E88's governance lab is
deterministic verification of *effects*, not of reasoning.

**Opportunity.** Compare deterministic effect verification with LLM process verification on the same
multi-agent trajectories, and report false-accept and false-reject rates separately. E88 has the
machinery; it lacks the comparison.

**Status in E88:** `PARTIAL` (effect verification), `NO_COMPARABLE` (process verification study).

---

## 9. Controllability in Agentic AI — a survey

**Problem.** As systems become more autonomous, how can humans retain control?

**What is known from the retrieved metadata.** A structured conceptual survey in *Minds and Machines*
(2026), organized around four paradigms of controllability, drawing on normative control in the
philosophy of action. The full text was not retrievable (client challenge), so this review does not
attribute specific mechanisms to it.

**What it likely contributes (INFERENCE, not attributed).** A vocabulary for distinguishing control
by design, control by oversight, control by correction, and control by constraint. That vocabulary is
useful for positioning CAIN's enforcement boundary, but no claim is made that the survey endorses
CAIN's approach.

**Comparison with CAIN.** CAIN's contribution is not conceptual: it is an implemented,
resource-side enforcement point with signed grants, a monotonic epoch and chained evidence. A survey
can classify it; it cannot validate it.

**Opportunity.** Use the survey's four-paradigm frame to check whether E88 over-invests in
constraint-based control and under-invests in correction/recovery. E88's recovery evidence is thin
(one restart scenario family), which is consistent with that concern.

**Status in E88:** `NOT_EVALUABLE` (full text unavailable).

---

## 10. Kostka & Chudziak — uncertainty and hallucination in multi-agent verification

**Problem.** Consensus is used as confidence, but aligned agents share biases and propagate the same
error. Sycophantic consensus looks like strong agreement.

**What it demonstrates.** A Score Deviation penalty that lowers confidence when factual disagreement
rises, and a Learn-Then-Test calibration that converts penalized scores into a threshold with a
provable bound on expected False Discovery Rate. At a 2% risk budget it reports 71.7% recall versus
47.4% for naive baselines.

**What it does not demonstrate.** The guarantee is about the calibrated decision rule under its
assumptions, not about the truth of the agents' outputs. It does not eliminate correlated error; it
prices it.

**Underlying architecture.** Ensemble scoring + deviation penalty + calibrated threshold.

**Evaluation methodology.** Fact-verification tasks, risk-budget calibration, recall/FDR.

**Weaknesses and assumptions.** Calibration requires a representative calibration set; distribution
shift breaks the bound.

**Comparison with CAIN.** E88 measures agreement, distinct answers and false accepts per strategy, and
explicitly refuses to treat consensus as truth. It does **not** implement a calibrated FDR bound.
The E88 heterogeneous verifier is a crude response to correlated error, not a statistical one.

**Opportunity.** Add a Learn-Then-Test threshold over the E88 multi-agent score, with a held-out
calibration set and a reported risk budget. This is a concrete, measurable E89 item.

**Status in E88:** `WEAKER` (no calibrated bound), `PARTIAL` (correlated-error measurement).

---

## 11. International AI Safety Report 2026

**Problem.** What is the scientific state of frontier capability and risk?

**What it reports.** Capabilities continue to improve unevenly ("jagged"), especially in mathematics,
coding and autonomous operation. Post-training and inference-time compute drive much of the gain.
Adoption is rapid and uneven. Agents are more capable but still make basic errors; the "evaluation
gap" means pre-deployment tests do not reliably predict real-world behaviour. Loss-of-control
scenarios are not current capabilities but relevant capabilities are improving; models increasingly
distinguish tests from deployment. Risk management is layered (defence-in-depth) and still
voluntary in most jurisdictions. Open-weight models pose distinct, irreversible risks.

**What it does not do.** It does not endorse any architecture, does not certify any product, and does
not claim that governance tooling solves the problem.

**Comparison with CAIN.** E88's claims must be read against this report: no AGI, no superintelligence,
no claim that governance eliminates risk. The report's "defence-in-depth" framing supports layered
controls, which is what CAIN provides (identity, authority, fence, verification, evidence). It also
supports the report's warning that evaluations can be gamed; E88's benchmark is constructed by the
same project, so it is not immune.

**Opportunity.** Align E88's public claims with the report's categories (implemented, experimentally
demonstrated, independently verified, deployed) and keep the last two empty until evidence exists.

---

## 12. Cross-cutting synthesis

### 12.1 What the literature says CAIN should build

1. **A substrate that outlives context and process** (Nijkamp; MCCL). E88 has a clocked, durable
   runtime and a per-tenant memory store. It does not have multi-day evidence.
2. **Memory evaluated by future behaviour, not recall** (CL-Bench; MCCL; AMA-Bench). E88 adopts the
   protocol and reports both a positive mechanism result and a negative model result.
3. **Causal/trajectory memory, not lexical similarity** (AMA-Bench). E88 has the evidence graph shape
   but lexical retrieval.
4. **Formal or mechanical oversight whose specification is validated** (FormalJudge). E88 has the
   mechanical core and an explicit "do not trust the compiler" rule; it lacks NL coverage.
5. **Uncertainty-aware multi-agent verification** (MAS-ProVe; Kostka). E88 measures disagreement and
   false accepts; it lacks a calibrated bound.
6. **Cost-aware memory** (Agent Memory characterization). E88 lacks a phase-aware cost curve.

### 12.2 What the literature warns against

- Treating consensus as truth (Kostka; MAS-ProVe).
- Treating retrieval as learning (CL-Bench; MCCL).
- Treating a generated specification as correct (FormalJudge's bottleneck).
- Treating a ten-day case study as a general result (Nijkamp).
- Treating a theoretical exponential as a measurement (Liao).
- Treating governance tooling as a solution to loss of control (International AI Safety Report).

### 12.3 E88's defensible contribution

Not "AGI infrastructure". The defensible, measurable contribution is narrower:

> A governed execution and evidence substrate in which (a) authority is bound to the exact action,
(b) the resource refuses effects after a monotonic fence, (c) a clocked mission survives process
replacement without duplicate effects, (d) every completion requires independent verification, and
(e) the entire record can be exported and checked offline.

E88 demonstrates (a)–(e) on one host with local models and constructed tasks. It does not
demonstrate general intelligence, general continual learning, multi-day endurance, independent
witnessing, or production deployment.

### 12.4 The five questions E88 can answer with evidence

| Question | E88 answer | Evidence |
|---|---|---|
| Does the infrastructure make the same model more capable on closed-form tasks? | No significant gain; planning +20 pp (p=0.375, n=15); memory 0 pp phase 1, −26.7 pp phase 2 | `artifacts/e88/advantage/` |
| Does verified consolidation improve future decisions on a learnable structure? | Yes, 31.3% → 92.5% held-out; retention and adaptation hold; poison detected | `artifacts/e88/learning/` |
| Do more agents improve outcomes? | No measured gain at 0.5B; agreement is high and can be wrong; heterogeneous review changes coverage | `artifacts/e88/teams/` |
| Can a mission survive process and worker replacement without duplicate effects? | Yes, 7/7 scenarios, 0 duplicates | `artifacts/e88/longhorizon/` |
| Can the boundary refuse every tested unauthorised effect after a fence? | Yes, 26/26 attacks blocked; 0 post-fence commits at 10/50/100 workers; two real gaps found and fixed | `artifacts/e88/lab/`, `artifacts/e88/scaling/` |

### 12.5 What would falsify E88's claims

- A post-fence committed effect at any tested scale (none observed; the test would fail).
- A duplicate effect under concurrent owners (none observed; 4 processes, 30 steps).
- A mission marked COMPLETED with an unverified step (the runtime forbids it; tested).
- A memory gain that disappears on held-out states (the learning result is held-out; the model
  result already disappeared, and is reported as such).
- An offline verifier that accepts a tampered bundle (12 mutations are tested).
- A self-approved research proposal (the ledger refuses it; tested).

None of these falsifiers is a claim about the world; they are claims about this implementation.
That distinction is the honesty boundary of E88.
