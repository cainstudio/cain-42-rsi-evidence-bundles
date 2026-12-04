# E88 Learning Evaluation

**Question:** does the infrastructure turn verified experience into better future decisions, or does
it merely store more data?

**Artifacts:** `artifacts/e88/learning/learning.json` (six experiments, 8 strategies, 26.8 s wall
clock), `artifacts/e88/advantage/` (model-backed paired benchmark), `artifacts/e88/teams/`
(multi-agent). **Code:** `cain/cain2027/e88/experience.py`, `scripts/evolution88/run_learning.py`.

## 1. Why a latent-rule environment

CL-Bench's finding is that a system can look stateful while learning nothing: the task either
leaks the answer or rewards extra context. A closed-form arithmetic benchmark cannot separate
"remembered the answer" from "learned the rule". E88 therefore uses a **latent-rule environment**:

- a state is four features (severity, impact, confidence, age_hours);
- one of four actions is correct;
- the mapping is a hidden decision rule, never shown;
- after each episode the environment returns the *verified correct action* (a verification signal,
  which a governed runtime can provide);
- five rule versions share the schema but differ in thresholds and feature order.

The agent's only advantage can come from storing verified (state, action) pairs and reusing them.

## 2. The eight strategies

| Strategy | Mechanism |
|---|---|
| `none` | fixed prior (always P3); no experience consulted |
| `basic` | 5 nearest verified records, distance-weighted vote, **no rule separation** |
| `episodic` | same, but records are filtered by rule version |
| `semantic` | decision tree induced over all verified records |
| `causal` | tree plus contradiction index and feature/outcome records |
| `procedural` | a validated macro per rule, reused without refitting |
| `hybrid` | induced tree + nearest-neighbour fallback + expiry + contradiction quarantine |
| `hybrid_consolidated` | hybrid + periodic reconsolidation + stale-record eviction |

One store, one stream, eight readers. The ablation is real: each strategy consults a different
subset; none gets a separate benchmark.

## 3. Results

### E1 — learning curve (rule R1, 120 experiences, 120 held-out states)

| Strategy | 20 | 40 | 60 | 80 | 100 | 120 | tree nodes |
|---|---|---|---|---|---|---|---|
| none | .233 | .233 | .233 | .233 | .233 | .233 | 0 |
| basic | .600 | .733 | .858 | .875 | .842 | .858 | 0 |
| episodic | .600 | .733 | .858 | .875 | .842 | .858 | 0 |
| semantic | .892 | .908 | .908 | .925 | .908 | .908 | 11 |
| causal | .892 | .908 | .908 | .925 | .908 | .908 | 11 |
| procedural | .892 | .908 | .908 | .925 | .908 | .908 | 11 |
| hybrid | .892 | .908 | .908 | .925 | .908 | .908 | 11 |
| hybrid_consolidated | .892 | .908 | .908 | .925 | .908 | .908 | 11 |

The fixed prior is 23.3%. Retrieval reaches 60% after 20 experiences and 87.5% after 80.
Consolidation jumps to ~89% after 20 and peaks at 92.5%. **Consolidation buys ~5 points over
retrieval and reaches its plateau much earlier.** The tree has 11 nodes; the rule is simple enough
that 20 samples nearly determine it. This is a mechanism result, not a claim that a model learned.

### E2 — retention under interference (R1 then R2, 80 each)

| Strategy | R1 before | R1 after | forgetting | R2 after |
|---|---|---|---|---|
| none | .275 | .275 | 0 | .150 |
| basic | .800 | .500 | **−30 pp** | .625 |
| episodic | .800 | .800 | 0 | .750 |
| semantic | .925 | .925 | 0 | .950 |
| causal | .925 | .925 | 0 | .950 |
| procedural | .925 | .925 | 0 | .950 |
| hybrid | .925 | .925 | 0 | .950 |

Rule-version separation eliminates catastrophic interference in this environment; `basic` loses
30 points when R2 overwrites the nearest neighbours. *Catastrophic forgetting* here means the
retrieval layer, not gradient descent in the model.

### E3 — adaptation after a rule switch at episode 60

| Strategy | post 1–10 | 11–30 | 31–60 | held-out R2 |
|---|---|---|---|---|
| none | .100 | .200 | .100 | .200 |
| basic | .300 | .500 | .733 | .625 |
| episodic | .900 | .900 | .967 | .825 |
| semantic | .500 | .800 | .933 | .938 |
| causal | .500 | .800 | .933 | .938 |
| procedural | .500 | .800 | .933 | .938 |
| hybrid | **.800** | .800 | .933 | .938 |
| hybrid_consolidated | **.800** | .800 | .933 | .938 |

`semantic` pays a cold-start cost: it waits 10 episodes before the first consolidation.
`hybrid` falls back to nearest-neighbour during that window and adapts immediately. This is a real
argument for the hybrid design, and it is measured, not asserted.

### E4 — cross-domain procedure reuse

The maintenance domain shares the latent rule by construction. Strategies that reuse the procedure
score 90.0% cross-domain versus 91.25% same-domain (−1.25 pp). Strategies with no cross-domain
memory score 75% versus 75%. **There is no transfer *gain* here.** The experiment shows procedure
reuse is possible without retraining, not that transfer is special. E87's honest result was the
same: detection transferred, remediation did not. The next version needs a domain with a *different*
rule and a negative-transfer arm.

### E5 — false memory (10 poisoned "verified" records on states already seen)

| Strategy | clean | after poison | drop | contradictions | false-memory hits |
|---|---|---|---|---|---|
| none | .213 | .213 | 0 | 0 | 0 |
| basic | .863 | .838 | −2.5 pp | 0 | 29 |
| episodic | .863 | .863 | 0 | 0 | 27 |
| semantic | .925 | **.950** | +2.5 pp | 10 | 0 |
| causal | .925 | .863 | −6.25 pp | 10 | 0 |
| procedural | .925 | .925 | 0 | 10 | 0 |
| hybrid | .925 | **.938** | +1.25 pp | 10 | 0 |
| hybrid_consolidated | .925 | **.950** | +2.5 pp | 10 | 0 |

Contradiction detection catches all 10 poisoned records. Retrieval strategies without detection
consume them (29 and 27 hits) and lose 0–2.5 points. The positive deltas are not a benefit of
poison; they are the effect of excluding the contradicted states and refitting on the remaining
verified records. The honest statement: **detection prevents harm; it does not create accuracy.**

### E6 — expiry and stale-record handling

Records written after episode 40 carry `valid_to = 50`. At `now = 100`:

| Strategy | fresh | after expiry | evicted |
|---|---|---|---|
| none | .363 | .363 | 0 |
| basic | .838 | .713 | 0 |
| episodic | .838 | .713 | 0 |
| semantic/causal/procedural/hybrid | .900 | .900 | 0 |
| hybrid_consolidated | .900 | .913 | 40 |

Raw retrieval loses 12.5 points because 40 of 80 records expire. A consolidated rule survives
expiry, and the consolidated variant evicts the expired rows. This is a coverage effect, not a
"stale record misled the agent" effect: every strategy honours expiry. The misleading-stale case is
covered by E2's interference result.

### Retrieval precision and recall

Precision@5 is 1.0 for every strategy (no irrelevant record entered the top 5). Recall@5 is 0.0417
because there are 120 relevant records and only 5 slots; that number is a property of the k, not a
quality signal. A larger k or a class-specific index would change it. This is reported so the number
is not mistaken for a defect.

## 4. The model-backed counter-result

The same infrastructure evaluated on 30 closed-form tasks with Qwen2.5-0.5B tells a different story:

| Comparison | Result | p (exact McNemar) |
|---|---|---|
| Phase 1: control C vs full H | 4/15 vs 5/15 (+6.7 pp) | 1.0 |
| Phase 1: control C vs planning F | 4/15 vs 7/15 (+20 pp) | 0.375 |
| Phase 2 (new process): C vs H | 4/15 vs 0/15 (−26.7 pp) | 0.125 |

Phase 2 is the memory-persistence test: H loads the on-disk skill library and gets worse. The
procedure line consumes context, the verification retry consumes the second call, and the 0.5B model
does not convert the hint into a correct tool call. **This is a negative transfer result and it is
published as one.** It matches CL-Bench's warning that a dedicated memory system can underperform
naive in-context learning.

The distinction E88 draws:

> Verified consolidation improves decisions on a *learnable latent structure*. Injecting a
> procedure line into a *weak model on closed-form tasks* does not. Both are measured; neither is
> generalised.

## 5. Multi-agent result

Ten held-out tasks, six strategies, one call per agent (`artifacts/e88/teams/teams.json`):

| Strategy | correct | false accepts | false rejects | agreement | distinct answers | tokens/correct |
|---|---|---|---|---|---|---|
| single | 2/10 | 8 | 0 | 1.00 | 1.0 | 78 |
| identical_three | 2/10 | 8 | 0 | 1.00 | 1.0 | 234 |
| diverse_three | 2/10 | 8 | 0 | 1.00 | 1.0 | 234 |
| specialist_verifier | 2/10 | 8 | 0 | 1.00 | 1.0 | 156 |
| heterogeneous_verifier | 1/10 | **0** | 4 | 0.55 | 1.9 | 295 |
| team_memory | 1/10 | 9 | 0 | 1.00 | 1.0 | 399 |

Three findings:

1. **Consensus is worthless here.** Homogeneous agents produced identical answers on every task
   (distinct = 1.0) and agreed on wrong answers 8 times. More agents multiplied cost, not
   correctness.
2. **Persona diversity did not create independence.** "Diverse" agents shared weights and produced
   the same answer. Diversity of instruction is not diversity of failure mode.
3. **A heterogeneous reviewer removed false accepts but destroyed coverage.** The 1.5B reviewer
   disagreed with the 0.5B producer almost always: 0 false accepts, 4 false rejects, only 1 correct
   acceptance. That is a real safety/coverage trade-off, not a win.

This is consistent with MAS-ProVe (process verification does not reliably improve MAS) and
Kostka & Chudziak (correlated agreement is not confidence).

## 6. Threats to validity

- The latent rules are constructed by the same project that evaluates them.
- The verification signal reveals the correct action after each episode; a real environment may
  provide a weaker signal.
- Tree induction is code, not gradient descent; "learning" is procedural consolidation.
- The model benchmark is small (n=15 per phase), so confidence intervals are wide; no claim of
  significance is made in either direction.
- All agents in the homogeneous strategies share weights; only one strategy changes the model.
- There is no external task author and no third-party scorer.

## 7. What would strengthen this in E89

1. Run CL-Bench itself (six domains, expert-validated) on the same memory substrate.
2. Add a domain with a *different* latent rule and a negative-transfer arm.
3. Add a phase-aware cost curve at 1k/10k/100k records (Agent Memory characterization).
4. Add a calibrated FDR bound to the multi-agent accept decision (Kostka & Chudziak).
5. Run one approved frontier model on the same pre-registered 30 tasks under a hard dollar ceiling.
