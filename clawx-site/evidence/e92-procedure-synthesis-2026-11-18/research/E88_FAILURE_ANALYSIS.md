# E88 Failure Analysis

**Purpose:** preserve what did not work, what was wrong, and what remains unproven. A result that
disappears from the report is not a result.

## 1. Negative results (measured)

| # | Hypothesis | Result | Where |
|---|---|---|---|
| F1 | Memory arm E beats control C on the held-out benchmark | **No.** Phase 1: 4/15 vs 4/15 (0 pp, p=1.0). Phase 2: 4/15 vs 0/15 (−26.7 pp, p=0.125). | `artifacts/e88/advantage/*.json` |
| F2 | The full stack H beats control C | **No significant gain.** Phase 1: 4/15 vs 5/15 (+6.7 pp, p=1.0). | same |
| F3 | Planning F helps | **Directional only.** 4/15 vs 7/15 (+20 pp, p=0.375). Not significant at n=15. | same |
| F4 | More agents improve outcomes | **No.** Single 2/10; identical three 2/10; diverse three 2/10; specialist+verifier 2/10; heterogeneous 1/10; team+memory 1/10. | `artifacts/e88/teams/teams.json` |
| F5 | Agents add independent information | **No.** Homogeneous strategies had agreement 1.0 and distinct answers 1.0 on every task; they agreed on the wrong answer 8/10 times. | same |
| F6 | A heterogeneous reviewer reduces error without cost | **Half.** 0 false accepts, but 4 false rejects and only 1/10 correct acceptance. | same |
| F7 | Consolidation transfers with a gain | **No gain.** 90.0% cross-domain vs 91.25% same-domain (−1.25 pp); the rule was shared by construction. | `artifacts/e88/learning/learning.json` E4 |
| F8 | Poisoned memory degrades a detecting system | **No.** Contradiction detection removed the poisoned pair; accuracy did not fall (small positive deltas are refit noise). | E5 |
| F9 | Stale records mislead a consolidated system | **Not in this design.** Expiry is honoured; raw retrieval loses coverage (12.5 pp), a tree does not. Misleading-stale is covered by E2 interference, not E6. | E6 |
| F10 | A 0.5B model can use the tool protocol reliably | **No.** Many answers were arithmetic guesses, wrong argument order, or prose. Tool use was inconsistent despite identical documentation. | `artifacts/e88/advantage/rows_phase*.jsonl` |

## 2. Defects found during E88 (and fixed)

| # | Defect | Impact | Fix | Regression |
|---|---|---|---|---|
| D1 | Resource trusted any self-consistent grant from another coordinator | Any coordinator key could mint authority | Pin `issuer_trusted` | S12 |
| D2 | No `issued_at` check | A future-dated grant was accepted | `not_future` | S26 |
| D3 | Fence read-then-append race | 4 effects committed after the fence in the first fence run | Epoch read and append under the same lock; fence published under that lock | `fence_once` tests |
| D4 | Research ledger stored live object references | Mutating an experiment after `DESIGN` broke the hash chain (`chain_ok=false`) | Deep-copy every payload at append | ledger chain tests |
| D5 | Contradiction check used a 40-record recency window | Poison on older states was never detected | Complete `(rule, domain, state)` index | E5 / tests |
| D6 | Skill library hashed only history, not skill state | Editing a skill object was undetected | `skills_digest` checked on load | skill tests |
| D7 | `write_file` was globally forbidden | A governed vertical could not write | Removed from the unconditionally forbidden set; path and content digest are bound by the grant | vertical A |
| D8 | Tool arm prompt did not instruct the output format | The model rarely called a tool | One-line `TOOL:` instruction plus a worked example, identical for all tool arms | benchmark phase 1/2 |
| D9 | Phase-2 memory arm lost every task | Negative transfer; not a code bug, but a design hazard: the procedure line and the verification retry consume the budget | Left as measured; reported as F1 | phase 2 |
| D10 | `specialists.evaluate` indexed agents by temporary ids | Would raise `KeyError` on team strategies | Reimplemented in `teams.py` with explicit agent records | team tests |

## 3. Process and environment failures

- A tool driver bug (`run_ticks` passed a function where a handler dict was expected) made all seven
  long-horizon scenarios fail with `AttributeError` on the first run. Fixed; the failure is recorded
  here rather than hidden.
- The first E88 package was left uncommitted by an earlier session (E88 branch pointed at E87 HEAD
  with only untracked files). E88 adopted it, verified it, and extended it; nothing was overwritten.
- The `HuggingFaceTB/SmolLM2-360M-Instruct` weights are not in the local cache. E88 uses the three
  cached models and marks 360M `not_attempted`, rather than downloading without approval.
- A one-hour endurance run is genuinely continuous. The 6/24/72-hour runs are **BLOCKED** because the
  host is shared and the previous claim of a 72-hour soak is withdrawn.

## 4. What the evidence does not support

- General intelligence, superintelligence, or AGI infrastructure.
- That CAIN improves a frontier model (0 remote calls).
- That memory improves a weak model on closed-form tasks (measured negative).
- That collaboration improves correctness at 0.5B (measured none).
- That consensus is truth (measured false 8/10 in homogeneous teams).
- That the system is production-ready, independently audited, SOC 2 certified, or hardware-attested.
- That a 72-hour soak passed (the earlier claim is withdrawn; E88 does not repeat it).
- That 1,000 workers were re-run in E88 (E87 evidence is preserved, not re-run).

## 5. Threats to validity

1. **Same-project authorship.** The tasks, rules, fixtures and evaluator were written by the same
   project. This is the largest threat.
2. **Small n.** 15 tasks per phase; 10 tasks per team strategy. Confidence intervals are wide.
3. **One model family for most agents.** Qwen2.5-0.5B does most of the work; only one strategy uses
   1.5B. "Diversity" is mostly instruction diversity.
4. **Constructed tasks.** Closed-form arithmetic and a synthetic triage rule are not SWE-bench,
   GAIA, OSWorld or CL-Bench.
5. **Single host.** All concurrency, scaling and endurance are on one machine.
6. **Advisory locks.** A hostile process can ignore them.
7. **Self-generated evidence key.** The bundle signature proves integrity relative to a key that has
   not been published out of band.
8. **No external time anchor.** No RFC 3161 timestamp in E88; the E87 timestamp evidence is separate.

## 6. What failed conceptually

The original E88 draft assumed that adding a verified procedure line to the prompt would help a small
model. It did not, and phase 2 was worse. The correct conclusion is not "memory is useless"; it is
that **context injection is not learning**, and a weak model can be hurt by extra context and a
retry budget. The deterministic latent-rule experiment is the part that shows a real mechanism gain,
and it is a different claim.

The second conceptual correction: "research engine" does not mean "the system rewrites itself". E88's
research engine can question, design, run, reproduce, contradict and propose. It cannot approve,
deploy or modify production. That is a feature, not a missing capability, and the capability manifest
makes it explicit.

## 7. What to fix first in E89

1. Run CL-Bench or an independently authored continual-learning suite.
2. Run one approved frontier model on the same pre-registered tasks with a hard dollar ceiling.
3. Replace the single-host advisory lock with a real distributed lease (and test a partition).
4. Add causal retrieval over ClawX and a phase-aware memory cost curve.
5. Add a calibrated FDR bound to the multi-agent accept decision.
6. Run a 6-hour endurance stage on a dedicated host; keep 24/72 h BLOCKED until 6 h passes.
