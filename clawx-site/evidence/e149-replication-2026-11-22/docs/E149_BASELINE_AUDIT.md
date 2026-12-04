# E149 Baseline Audit — Forensic Verification of E148 and Its History

CAIN-42 · FIRME AI CORPORATION · Evolution 149 · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**
Audit date: 2026-11-22. Branch: `evolution-79` (shared working tree; see §7). Auditor: E149 session.
Every number below was recomputed by the E149 session from raw rows with code that does not import CAIN
(`artifacts/e149/baseline/recompute_e148.py`). Nothing in the E145–E148 bundles was modified.

## 1. Repository and runtime state at audit time

| Item | Observed |
|---|---|
| HEAD | `14119d704` (E148 final) on `evolution-79`; working tree carries other sessions' uncommitted generated files |
| E148 commits | `657adc1b3` (first E148 preregistration, 112-unit campaign) → `d7907c1e3` (second preregistration + frozen candidate) → `14119d704` (results, bundle, publication) |
| E148 engine | `/root/.cain-e148/research.db`: 24 rows, 9 VERIFIED, 14 VERIFICATION_PENDING, 1 RUNNING; no process running; publisher cron removed |
| E149 claims | none before this session (no docs, artifacts, engine dir, cron or branch) |
| Production E141 engine | running (3 workers); untouched by E149 |
| Replica host | `45.76.169.191` reachable (separate host, **same administrative domain**) |

## 2. Integrity of the historical bundles

| Bundle | Merkle root (published) | Offline verifier (re-run 2026-11-22) |
|---|---|---|
| E145 | `3a99e8fcc9983b2f…` | 17/17 passed |
| E146 | `d2762747153e1762…` | 19/19 passed |
| E147 | `04c897be86d428c9…` | 19/19 passed |
| E148 | `281188bb7281ed9fdefa29f9e00a5319e28e6f02c463747f8e1c1ab42bb4627e` (matches the E149 brief) | 20/20 passed |

Source hashes re-computed and matching the published values:

| Artifact | SHA-256 |
|---|---|
| `candidate/g148_candidate.json` (G148-AUTONOMOUS-01) | `cb6571bf5e708c00fe48f78ab75aeb062de5358d78dcb59981ec4da096439cf5` |
| `parent/g147_parent.json` (G147-G0) | `0659a610c5c74651d6f6e2b7d7dc5b35f330526b3a0572591f5238a258198ee7` |
| `candidate/agent_e148.py` (identical to `cain/cain2027/unified/e148/agent.py`) | `00cf3dd2d65cf52ab7ae30bcfb6c0ca8b4c081a9a7e2c37fb60a54edce32706e` |
| `parent/agent_e147.py` | `3faf9b31eda5bd4bfc1e75072e9506cd06e4f1bbdb1ba72d6208c50e552e0a50` |
| `candidate/generation_record.json` | `ac199573af9c3a5c748baf1f87956248d6d95956086ce96b36f80674cc4870e9` |
| E148 preregistration hash (canonical JSON, `ensure_ascii=True`, field excluded) | `67b44a13d2615c9030ccf4b1852c8b4be3936feda9d55b328683732a6b4794d3` — reproduces |

The second preregistration was committed at 18:36:48Z; the first result file (`ablations.json`) is stamped
18:37:08Z. Preregistration-before-execution holds for the design that was reported.

## 3. E148 statistics recomputed from raw blocks

| Set (40 tasks/block) | K | G148 − G147 (discoveries/block) | 95 % t-CI | W/L/T | exact sign p (ties dropped) | perm p |
|---|---|---|---|---|---|---|
| Primary | 24 | +1.333 | [+0.332, +2.335] | 14/5/5 | 0.03178 | 0.0074 (published 0.0072; Monte-Carlo) |
| Fresh-seed replication | 16 | +1.500 | [−0.019, +3.019] | 11/4/1 | **0.05923** | 0.0315 |
| Held-out (`thr` domain) | 16 | +0.688 | [−0.507, +1.882] | 7/5/4 | 0.387 | 0.142 |
| Primary vs 2× compute parent | 24 | +1.083 | [+0.027, +2.139] | 13/5/6 | 0.04813 | 0.0282 |

The brief's check "11W/4L/1T → stated sign p" is confirmed: 0.05923 is the exact one-sided binomial tail
P(X ≥ 11 | n = 15, ½) with the tie dropped, as preregistered. (Counting the tie as half a win would give 0.0717.)
G11 therefore FAILS as published, and E148's `INCONCLUSIVE / NOT_PROMOTED` decision is correct under its own rule.

## 4. Provenance of G148-AUTONOMOUS-01

* **What changed:** a configuration of the frozen E148 agent, not source code. One gene switched
  (`noise_mode: fixed → tempered`, `eta 1.0 → 0.606245`) and six scalars moved
  (`stop 0.95 → 0.967591`, `eps 0.05 → 0.075056`, `w_ig 1.0 → 1.082909`, `eb_prior`, `repeat_k`, `voi_scale`;
  the last two are inert under `tempered`/`uniform`). Diff: `artifacts/e148/source_diffs/g147_to_g148_config.diff`.
* **Who generated it:** the E148 diagnostic proposer (`e148.rsi`), proposal index 6 of 12 targeted + 12 random,
  successive halving 24→8→2→1 on dev tasks, seed `14802026` hard-coded in
  `scripts/evolution148/phase1_2_generate_and_preregister.py`, inside bubblewrap without network. One committed
  generation record. A commit cannot prove that no unrecorded generation runs occurred.
* **What humans authored:** the mechanism library (including `tempered`), the proposer, the screens and the
  acceptance rule. The system selected and tuned; it did not write new mechanisms.

## 5. Findings the E148 reports do not disclose

1. **An abandoned preregistered study (F1).** The first E148 preregistration (`657adc1b3`,
   `docs/evolution/E148_PREREGISTRATION.md`, H1 = 8 diagnostic branches, 112 units) started at 18:18Z and was
   stopped after 9 VERIFIED units — every generation-0 child, including the two `eb_online` configs the dev probe
   favoured, was rejected by its 320-task hidden gate. Eighteen minutes later a different design with a different
   primary metric was preregistered (`d7907c1e3`). No E148 report mentions the first study. The winning `tempered`
   configuration was never evaluated in the first study, so the candidate did not leak from it; the problem is
   an outcome-dependent switch of protocol, a researcher degree of freedom.
2. **The primary metric changed (F2).** E145–E147 optimised the cost-aware reward `eff = ok − 0.3·used/budget`.
   E148's primary metric counts discoveries and ignores query cost. On the E145–E147 reward G148 is
   **significantly worse** than its parent in E148's own primary data:
   `−0.0409/task, 95 % CI [−0.066, −0.016], 7W/17L` (replication `−0.0385`, CI `[−0.078, +0.001]`, 5W/11L).
3. **"Equal compute" is per decision, not per task (F3).** G148 asks 41.8 % more queries (13,155 vs 9,276) and
   spends ~41 % more hypothesis evaluations per discovery (block 0: 23,845 vs 16,874). Discoveries per
   100 queries fall from 7.37 to 5.44. The 2× control doubles evaluations per decision, not queries, so it
   cannot rule out that the gain is bought with extra queries.
4. **The replication salt was predictable (F4).** `run_e148_confirmatory.py` derives it as
   `sha256(b"CAIN42-E148-INDEPENDENT-REPLICATION-SALT-2026-11-22")`, a public constant, not fresh randomness.
   No evidence of misuse; it weakens the "fresh independent cryptographic salt" wording.
5. **The E148 ablation cannot attribute the effect (F5).** Its 12-block ablation gives +0.5 to +0.75 for every
   arm with p > 0.14; it is underpowered and cannot separate tempering from the stopping threshold.

None of these overturn E148's published decision (INCONCLUSIVE, NOT_PROMOTED). They change how a positive
replication should be interpreted (see `E149_E148_REPLICATION_DIAGNOSIS.md`).

## 6. Data influence audit

* Dev-only: the E148 headroom probe (disclosed) and the candidate generation (dev seeds; hidden salts created later).
* Hidden data that influenced design: the 9 hidden-gate results of the abandoned first study (F1) preceded the
  second design. E149 treats every E148 observation as **historical and spent**; none is reused as E149 evidence.
* E149's power analysis uses E148's historical block differences (spread only); no E149 data existed then.

## 7. Process notes

* Work happens on the shared branch `evolution-79` (other sessions commit to it and the live sites are served
  from this tree; switching branches would disrupt them). A pointer branch `evolution-149` is created at the
  E149 final commit. No historical commit is rewritten.
* Missing artifacts: none required for the audit; the first E148 study has no export bundle (its rows exist
  only in `/root/.cain-e148/research.db`); E149 copies a read-only extract into `artifacts/e149/baseline/`.
