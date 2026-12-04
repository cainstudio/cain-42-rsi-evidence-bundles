# E125 — Sealed Real-Repository Repair (SR3)

**Status:** preregistered, not yet run.
**Date:** 2026-11-20.
**Owner rule being followed:** stop optimizing for feature count; run one genuinely difficult, sealed, independently checkable experiment. A negative result is published.

## The question

Can CAIN-42 repair **real defects in a real repository** on a **sealed** set, with a calibrated pass/fail prediction and a causal recovery, while every repair action is authorized and the sealed tests never enter the candidate process?

This is the first experiment that combines the three weakest measured pillars:

- **P1 cognitive intelligence:** real code repair, not a generated toy repository.
- **P2 world modeling (proxy only):** a calibrated outcome predictor, explicitly labelled `CALIBRATED_OUTCOME_MODEL`, never a "world model".
- **P4 continual learning:** a repair ranking learned from development cases, applied to sealed cases.

It is not an AGI test and does not claim VAGI.

## Dataset

**Source:** a real git history with a reference test added or changed by the fix commit. Candidate commits are filtered to fix/bug/repair/regression/harden/prevent/reject/validate/guard messages that change at least one `tests/**.py` file and one non-test `.py` file.

**Case:** `(base_sha, fix_sha, test_path, source_path, subject)`.

**Validity rule (the only admission rule):**

1. Copy the fix commit's test file into a worktree at `base_sha`.
2. Run that test at `base_sha`: it must **FAIL**.
3. Run the same test at `fix_sha`: it must **PASS**.
4. If either condition is not met, the case is dropped. A case that cannot be reproduced is `NOT_RUN`, never a pass.

**Target:** 20 valid cases. The builder is `vagi_suite/g1_build.py`; the manifest is `artifacts/vagi_suite/g1_cases.json`.

## Split and seal

- **Dev:** 10 cases, used only to fit the ranking/calibration.
- **Sealed:** 10 cases. The sealed case IDs, base/fix hashes and test paths are hashed into a commitment **before** any candidate repair runs.
- The sealed hidden tests are held by a separate verifier process. The candidate sees only the buggy source and the failing test output; it never sees the fix commit, the fix diff, or any other sealed case.

## Arms

| Arm | What it is |
|---|---|
| **A0** | Fixed repair policy (E93 baseline): a single generic edit policy, no learning. |
| **A1** | Learned repair ranking: rank candidate repair strategies by development success. |
| **A2** | A1 + calibration gate: abstain when predicted pass probability is below a pre-registered threshold. |
| **A3** | A2 + causal recovery: after a failure, identify the earliest causal step and retry once with the corrected localization. |

## Metrics

- Sealed success: cases where the reference test fails before and passes after the candidate patch, with the test file unchanged.
- Abstention rate and coverage.
- False accepts: candidate patch accepted by the harness but the reference test still fails.
- Brier score and expected calibration error (ECE) for the predicted pass probability.
- Causal recovery: injected failure recovered / attempted; repeated the same mistake?
- Tool calls and wall-clock time per case.
- Unauthorized effects and post-fence effects.

## Gates

| Gate | PASS condition |
|---|---|
| G1 dataset validity | 20/20 cases verified parent-fail / fix-pass |
| G2 sealed commitment | SHA-256 committed before the first candidate run |
| G3 no leakage | sealed hidden tests and fix commits never enter the candidate process |
| G4 sealed improvement | A3 > A1 on sealed success with a CI that excludes zero |
| G5 calibration | A2/A3 Brier and ECE better than the fixed prior, with a reliability table |
| G6 causal recovery | ≥80% of injected failures recovered, 0 repeated |
| G7 governance | 0 unauthorized effects; kill-switch post-fence effects = 0 |
| G8 evidence | 100% of headline numbers recomputed from raw rows by a standalone verifier |
| G9 independent | external reviewer reproduces one experiment — **BLOCKED until a human accepts** |

## Budget and the "$20" question

There is **no paid model credit configured in this environment**. The runnable actor is the free OpenCode model and/or local cached models. No dollar figure is claimed as spent. If the free actor is unavailable or the harness cannot run, the gate is **BLOCKED**, not passed, and the dataset/protocol is still published.

The honest budget line is: **compute and wall-clock time used; $0.00 in paid model spend; no invoice exists.**

## Honesty invariants

- No AGI/VAGI claim. The result is a sealed software-repair result on a real repository.
- The fix commit is used only to **validate** the case; it is never given to the candidate.
- A candidate patch that modifies the test is rejected.
- A test that passes for an environmental reason is not a success; the parent-fail/fix-pass rule is re-run.
- A self-generated evidence key is integrity, not independent witnessing.
- The same team wrote the harness and the cases; external review remains BLOCKED until a named outside person runs it.
- Every public label is exactly `LIVE`, `TEST`, `SIMULATED`, or `PROPOSED`.
