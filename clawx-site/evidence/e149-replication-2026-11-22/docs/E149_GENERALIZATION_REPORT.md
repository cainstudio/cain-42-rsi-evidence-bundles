# E149 Generalization Report (Track C)

CAIN-42 · FIRME AI CORPORATION · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

## What was tested

Only the E145 2D linear-threshold domain (`thr`, budget 14), the same family E148 used for its held-out test:
128 new 40-task blocks, G148 vs G147, preregistered non-inferiority margin −0.8 discoveries/block (−2 pp).
The result is in `E149_E148_REPLICATION_REPORT.md` and `artifacts/e149/analysis.json` (`track_a.held_out`).
This is a repeat of E148's transfer test on fresh data, **not** a new unfamiliar family.

## What was not tested, and why

| Requested | Status | Reason |
|---|---|---|
| New task families (different rules, state representations, objectives, observation constraints, interfaces, noise) | NOT RUN | Requires new environment code written and frozen before the run; not built in E149 |
| SWE-bench Verified | BLOCKED | The candidate is a Bayesian active-identification config, not a coding agent; no harness run |
| OSWorld | BLOCKED | No desktop-agent harness or VM image on this host |
| PaperBench, MLE-bench | BLOCKED | No harness, no credentials, no model in the loop |

Constructed environments are research instruments; no external-benchmark claim is made.
