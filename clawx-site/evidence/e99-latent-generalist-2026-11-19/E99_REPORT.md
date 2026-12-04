# E99 — the latent generalist, measured

**Status:** three independent sealed sets; a rapid heartbeat, not general VAGI intelligence.

## Setup

- OpenWorld-v3: six hidden dynamics families, visible goal, zeroed context (recurrence must infer the family).
- Solvability filter: an oracle must solve each task before it enters the set.
- 200 training environments, 30 validation, 3 × 100 sealed environments.
- Models: GRU latent recurrent neural model vs non-recurrent MLP, same data and budgets.

## Sealed heartbeat

| Set | GRU greedy | MLP greedy | Random | GRU CEM |
|---|---:|---:|---:|---:|
<tr><td>0</td><td>93/100</td><td>68/100</td><td>20/100</td><td>83/100</td></tr><tr><td>1</td><td>84/100</td><td>63/100</td><td>24/100</td><td>70/100</td></tr><tr><td>2</td><td>88/100</td><td>70/100</td><td>23/100</td><td>80/100</td></tr>

Group means: GRU greedy **88.3%**, MLP **67.0%**, random **22.3%**.

## Model

| Model | Category | State MAE | Progress Brier |
|---|---|---:|---:|
| GRU | LATENT_RECURRENT_NEURAL | 0.068867 | 0.251271 |
| MLP | NONRECURRENT_NEURAL | 0.068287 | 0.248299 |

## Skill, failure, workers, governance

- Skill synthesis: **32/50** (64.0%) — a synthesized bang-bang controller, not a pre-written library.
- Natural failure: precision **0.375**, recall **1.0**, F1 **0.5455** — partial, not reliable.
- Workers: 2/5/10 real OS processes, **0** duplicate seeds, **21/40** success.
- Governance: BFT quorum **True**, post-fence authorized **False**, effects after fence **0**.

## Honest reading

The latent recurrent model beats the non-recurrent MLP by roughly 20 percentage points on all three sealed sets. That is a real heartbeat: recurrence is doing work when the context is hidden. It is still a six-family control environment, the goal is visible, the skill is weak, failure localization is partial, and there is no external reviewer.

Not AGI. Not general VAGI intelligence. One measured generalization result.
