# E90 — Causal Memory Research Review

**Status:** primary-source review completed 2026-11-18. This is a design review, not a claim that CAIN reproduces any paper's benchmark.
**Scope:** causal memory, objective-aware retrieval, temporal knowledge, continual learning and long-horizon agent memory.
**Rule applied:** a source is listed as reviewed only if its public page or abstract was actually fetched on 2026-11-18. Papers not fetched are listed under "Not reviewed".

## 1. Sources actually accessed

| # | Source | URL | Date on source | What it contributes | Methodology / benchmark | Limitations for E90 | What E90 took | What E90 did not copy |
|---|--------|-----|----------------|---------------------|--------------------------|---------------------|---------------|-----------------------|
| R1 | **Continual Learning Bench (CL-Bench)**, Asawa et al. | https://arxiv.org/abs/2606.05661 | submitted 4 Jun 2026 | Measures whether an LLM system *improves with sequential experience*; six domains; latent structure discoverable online. Introduces a gain metric to isolate learning from prior capability. | Expert-validated tasks in software engineering, signal processing, outbreak forecasting, DB querying, games, demand forecasting. Frontier models and several memory architectures. | Dedicated memory systems did **not** fix continual learning; naive ICL sometimes beat memory-management systems. Real environments; E90's simulator is not their benchmark. | The requirement to use a chronological experience boundary and to report a gain over a no-experience arm. | Their tasks, prompts, model results or gain numbers. E90 did not run CL-Bench. |
| R2 | **MemoryArena** | https://memoryarena.github.io/ | 2026 (arXiv 2602.16313) | Evaluates memory *in service of later decisions*, not recall in isolation. Interdependent multi-session tasks. | Human-crafted agentic tasks: web navigation, preference-constrained planning, progressive search, formal reasoning. | Near-saturated long-context benchmarks do not predict agentic memory performance. Their environments require web/tool simulators E90 does not have. | The separation of "remembered" from "used to decide", and held-out later tasks. | Their dataset, web environment, or reported scores. |
| R3 | **AMA-Bench / AMA-Agent**, Zhao et al. | https://proceedings.mlr.press/v306/zhao26bs.html | ICML 2026 (PMLR 306) | Long-horizon agent memory from trajectories (states, actions, observations, tool outputs). Argues existing systems fail because they miss causal and objective information and rely on lossy similarity retrieval. | Real and synthetic agent trajectories with expert QA; AMA-Agent reports 57.22%, +11.16% over the strongest baseline. | Their causal graph and tool-augmented retrieval are not public in enough detail to reproduce from the abstract. E90 did not run AMA-Bench. | The hypothesis that objective and causal structure matter more than lexical similarity; the decision to compare semantic-only against causal retrieval. | Their exact graph schema, retrieval algorithm, scores or data. |
| R4 | **AgentWorld**, Shu et al. | https://arxiv.org/abs/2609.31590 | submitted 25 Sep 2026 | Long-horizon multi-agent collaboration; 100 tasks + variants, 50+ rounds, 3–20 agents, asymmetric roles, black-box communication. Proposes Causal Collaboration Effectiveness (CCE), tracing which actions contributed to the outcome. | MMORPG sandbox; Gemini 3 Flash, Claude Haiku 4.5, GPT-5 Mini, DeepSeek R1-70B; best task success 52.0%. | E90 is single-agent at the decision point; no multi-agent collaboration experiment. CCE is a graph metric over agent actions, not a causal identification strategy. | The distinction between "the team acted" and "the action contributed"; the reporting of failure modes rather than only success. | Their environment, agents, models or 52% figure as a CAIN result. |
| R5 | **An Architecture for Long-Horizon Agents: Levels, Ticks and Cascaded Intelligence**, Nijkamp et al. | https://arxiv.org/abs/2609.19519 | submitted 17 Sep 2026 | A long-horizon harness: time-scale levels with bounded summaries, a clocked tick, and escalation to a stronger model after failed review. Ten-day campaign reproducing an RL result with one human check per day. | Single ten-day campaign; the claim is continuity across context resets, not a controlled memory benchmark. | One campaign, not a broad benchmark; the harness includes a human and a real model. E90 has neither. | Persistent operational knowledge that outlives a process; temporal versioning; the idea that the checks the harness already runs are where learning belongs. | Their level/tick implementation, model escalation, or ten-day result. |
| R6 | **AgentLAB**, Jiang et al. | https://proceedings.mlr.press/v306/jiang26as.html | ICML 2026 (PMLR 306) | Long-horizon attacks: intent hijacking, tool chaining, task injection, objective drifting, memory poisoning; 28 environments, 644 cases. Single-turn defenses fail. | Attack benchmark against representative LLM agents. | It tests LLM agents; E90 tests a memory store and an authority boundary. The attack success rates are not comparable. | The attack taxonomy used to design the E90 memory lab (poisoning, objective drift, injection, tool chaining). | Their agents, environments, payloads or success rates. |
| R7 | **Causal Inference: What If**, Hernán & Robins | https://miguelhernan.org/whatifbook | online book, cited 2020 edition | Potential outcomes, confounding, randomization, target trials, inverse-probability weighting, sensitivity analysis. | Textbook and code; not an agent benchmark. | Requires assumptions (consistency, positivity, no unmeasured confounding) that a simulator can satisfy and a real deployment cannot guarantee. | The epistemic rule that an association is not an intervention effect; the use of randomized batches; the explicit statement of confounders and alternatives. | Their estimators as a substitute for the E90 store's own recomputation. E90 uses simple two-proportion statistics, not TMLE/IPW. |

## 2. What the review changes in the design

1. **Recall is not the target.** MemoryArena and AMA-Bench both separate remembering from deciding. E90 therefore evaluates a *decision* (which action to take under conditions) and reports regret/expected success, not retrieval hit rate alone.
2. **Similarity is a weak prior.** AMA-Bench reports that lossy similarity retrieval misses causal and objective information. E90 keeps a lexical retrieval arm (C) and a real E88 text-memory arm (D) as baselines, then tests causal and objective arms against them.
3. **Chronology and held-out tasks are mandatory.** CL-Bench's gain metric requires experience first and evaluation later. E90 generates experience at t < 1000 and evaluation at t ≥ 1100, with disjoint task seeds and no `_truth` field written to memory.
4. **Randomization is necessary for a causal claim.** Hernán & Robins make the intervention/association distinction explicit. E90's store refuses any relationship above `HYPOTHESIS` unless it cites randomized batches; an observational association cannot be promoted by argument.
5. **Temporal knowledge must version, not overwrite.** The long-horizon architecture keeps operational knowledge across resets. E90 stores relationship versions and a lifecycle; a superseded version remains inspectable. The retention experiment measures forgetting with and without time-aware retrieval.
6. **Memory is an attack surface.** AgentLAB's memory-poisoning and objective-drift categories are implemented as lab scenarios. E90 also tests that a memory record containing an instruction is returned as data with `grants_authority: false`, and cannot authorize an MCPGate action.
7. **Report negative results.** CL-Bench found that dedicated memory did not automatically help. E90 reports where its arms lose, including the fact that naive observational effect estimates had a lower mean absolute error than the learned causal effects on the intervention magnitude test, even though the learned effects had better sign accuracy.

## 3. Design decisions and their source

| E90 decision | Source(s) | Why |
|---|---|---|
| Event schema with objective, conditions, action, outcome, verification, provenance | R2, R3, R5 | Decisions need context, not just text. |
| Epistemic ladder: observed sequence → correlation → hypothesis → mechanistic → intervention → replicated | R7, R3 | Separates what happened from what caused it. |
| Randomized batches as the only route to intervention-supported classes | R7 | An association cannot identify a causal effect without assumptions or design. |
| Objective-aware retrieval | R2, R3 | The same action can be right for one objective and wrong for another. |
| Temporal validity, drift and supersession | R5, R3 | Long-horizon knowledge becomes stale; history must remain. |
| Counterfactual table separate from events | R7 | An unobserved alternative must never be read back as history. |
| Lexical retrieval baseline and real E88 memory baseline | R1, R3 | A causal claim is only interesting if it beats simpler memory. |
| Memory poisoning, injection, objective drift lab | R6 | Persistent memory creates a long-horizon attack surface. |
| No language model in the decision path | R1, R3 | Isolates the memory architecture; avoids attributing model gains to memory. |

## 4. What E90 does **not** establish

- It does not reproduce CL-Bench, MemoryArena, AMA-Bench, AgentWorld, AgentLAB, or the ten-day long-horizon campaign.
- It does not show that causal memory improves a frontier model's real-world task success. The benchmark is a simulated SCM with a known mechanism.
- It does not show positive cross-domain transfer. The full arm recovers to the no-memory prior on four held-out families; it does not beat that prior on the positive-transfer families.
- It does not show that the learned effect *magnitudes* are accurate. Sign accuracy was 1.0 on 33 non-zero effects, but the mean absolute error of the learned magnitudes was 0.1946, worse than the naive observational estimate's 0.0919. The store's conservative sign test and the decision use are supported; precise effect-size estimation is not.
- It does not establish that any of this generalizes to a real customer environment, a real tool, or a heterogeneous multi-agent population.
- It does not establish independent verification. All checks are same-project; the evidence key is self-generated.

## 5. Not reviewed / not claimed

The following were not fetched or run and are **not** claimed as reviewed: the full CL-Bench codebase and leaderboard; MemoryArena's dataset; AMA-Bench's code; AgentWorld's MMORPG; AgentLAB's 644 cases; the ten-day campaign's code; Pearl's *Causality*; Spirtes et al.; any 2026 causal-discovery paper not listed above. The E90 design uses standard potential-outcomes reasoning (R7) and does not claim a new causal-discovery algorithm.

## 6. Source dates and retrieval record

All URLs above returned HTTP 200 on 2026-11-18. The fetched abstracts/pages were used for the contribution, methodology and limitation columns. Publication dates are the dates shown on the source pages (submission or proceedings). Where a paper's code or data was not fetched, the E90 document says so.
