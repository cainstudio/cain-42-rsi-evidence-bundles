# Evolution 88 — Autonomous Intelligence Infrastructure: Final Report

**Decision: RESEARCH COMPLETE; EXPERIMENTALLY DEMONSTRATED ON ONE HOST; NOT RELEASED.**
**Branch:** `evolution-88` · **Start:** `a6d648882` (E87 final) · **Worktree:** `/root/cain-e88-worktree`
**Code:** `cain/cain2027/e88/` (20 modules), `scripts/evolution88/` (9 scripts), `tests/test_e88_*.py` (94 tests).
**Evidence:** `artifacts/e88/bundle/` with `MANIFEST.json`, `PUBLIC_KEY.pem`, `verify_e88_offline.py`.

E88 is a **research and architecture evolution**, not a production release. It asks whether a
governed substrate can make autonomous work more persistent, more measurable and more defensible
without weakening the authority boundary. It reports both the capabilities it built and the
hypotheses that failed.

No AGI was achieved. No superintelligence was achieved. No claim of general continual learning,
production deployment, independent certification or unlimited scalability is made. No public site
was changed; a text-only, evidence-linked wording draft is at
`docs/evolution-88/E88_PUBLIC_SURFACE_DRAFT.md`.

---

## 1. Exact branch and final commit

- **Branch:** `evolution-88` in the dedicated worktree `/root/cain-e88-worktree`.
- **Start:** `a6d648882` — the E87 final commit.
- **E88 implementation commit:** `cd5a183cb577694100b741aa5b6893ba2cc60503`.
- **Evidence bundle:** built from that commit and committed on the same branch. The manifest records
  `cd5a183cb577694100b741aa5b6893ba2cc60503`; `git log` shows the later documentation and bundle commits.
- **Working tree before E88:** the branch already contained an **untracked E88 draft**
  (`cain/cain2027/e88/`, `scripts/evolution88/run_advantage.py`) left by an earlier session, plus an
  empty `docs/evolution-88/`. E88 adopted, verified and extended that draft; it did not overwrite it.
- **Production:** untouched. No gateway, DNS, Stripe, customer data or live infrastructure change.

## 2. E86 baseline preservation verification

- `evolution-86` head: `e2a97c123` (E86 Track A finished after the 07:14Z power loss).
- E86 reported **30 PASS / 2 PARTIAL / 1 NOT EVALUABLE / 1 BLOCKED**, with 14/14 offline checks and
  4/4 tamper mutations rejected.
- E87's forensic baseline already established the caveats E88 inherits: Track A verifies in its
  original worktree but not from a clean checkout (26/275 manifest files are gitignored); the
  published E86 Track A bundle held Ed25519 seeds; key `e86-solver` is **COMPROMISED**; the E86
  36→65 result belongs to E85 and is budget-confounded.
- E88 does **not** rewrite E86. It preserves the branch and cites the caveats. The E86 claim of
  "AGI infrastructure foundation" is treated as a phase label, not as evidence of intelligence.

## 3. E87 integration status

- `evolution-87` head: `a6d648882`. E87 decided **NOT RELEASED**: staging verified, not independently
  witnessed, not a production candidate. Its matrix is **19 PASS / 5 PARTIAL / 1 FAIL / 3 BLOCKED**
  over 28 gates.
- E88 **starts from E87's head** and reuses its definitions: resource-side fence, signed grants,
  ClawX commitments, hierarchical workforce.
- E88 does **not** re-run E87's 1,000-worker campaign. It cites E87's evidence as preserved and
  runs its own 10/50/100/250 scaling and one-hour endurance. The E87 `SEC-01/03/13` open HIGH
  findings remain open; E88 does not claim to close them.

## 4. Research papers reviewed

Eleven sources were named. Ten yielded an abstract or full text; the Minds and Machines survey
yielded metadata only because the publisher returned a client challenge. No citation was invented.

| # | Source | Retrieval |
|---|---|---|
| 1 | Liao et al., Agentic AI System Is a Foreseeable Pathway to AGI, ICML 2026 | abstract |
| 2 | Nijkamp et al., Long-Horizon Agents: Levels, Ticks and Cascaded Intelligence, arXiv:2609.19519 | abstract |
| 3 | Asawa et al., CL-Bench, arXiv:2606.05661 | abstract |
| 4 | Li et al., Memory-Centric Continual Learning, arXiv:2610.29357 | abstract |
| 5 | Zhao et al., AMA-Bench, arXiv:2602.22769 | abstract |
| 6 | Omri et al., Agent Memory systems characterization, arXiv:2606.06448 | abstract |
| 7 | Zhou et al., FormalJudge, ICML 2026 | abstract |
| 8 | Venkataramani et al., MAS-ProVe, ICML 2026 | abstract |
| 9 | Nguyen et al., On Controllability in Agentic AI, Minds and Machines 36:29 | metadata only |
| 10 | Kostka & Chudziak, UAI 2026 | abstract |
| 11 | International AI Safety Report 2026 | executive summary + chapters |

Full review: `research/E88_FRONTIER_RESEARCH_REVIEW.md`.
Mapping: `research/E88_RESEARCH_TO_ARCHITECTURE_MATRIX.json`.

## 5. New architectural insights

1. **Context injection is not learning.** Adding a verified procedure line to a 0.5B model's prompt
   did not improve closed-form accuracy; in phase 2 it lost every task. Verified consolidation on a
   learnable latent structure is a different mechanism and did improve held-out decisions. CL-Bench's
   warning is reproduced in miniature.
2. **Homogeneous consensus is worthless.** Six multi-agent strategies: the homogeneous ones produced
   identical answers on every task, agreed 100%, and were wrong 8/10 times. Adding agents multiplied
   token cost, not correctness.
3. **Heterogeneous review trades coverage for false accepts.** A 1.5B reviewer removed all 8 false
   accepts and introduced 4 false rejects; correct acceptance fell to 1/10. Independence is a
   safety/coverage dial, not a free win.
4. **The fence race is in the read-then-append gap.** The first fence implementation produced 4
   post-fence effects. Publishing the epoch under the same lock the worker uses to read it and append
   reduced post-fence effects to 0 at 10/50/100/250 workers.
5. **Two authorization assumptions were false.** The resource trusted any self-consistent grant from
   another coordinator (fixed by issuer pinning), and accepted future-dated grants (fixed by an
   issued-at check). Both are retained as lab regressions.
6. **A research ledger must deep-copy at append time.** Storing live object references silently
   rewrote history and broke the hash chain. The fix is structural, not cosmetic.
7. **Completion must be a function of verified state.** A mission that executed every step but
   verified none is not complete. The runtime enforces this; the partial-mission scenario confirms
   the negative case.

## 6. Original contribution candidates

The novelty register is deliberately conservative. Two candidates are at class **E** (potential
original research contribution), and neither is implemented:

- **E1 — calibrated false-discovery control for multi-agent accept decisions**, binding a
  Learn-Then-Test threshold to the evidence record so every acceptance carries its risk budget and
  calibration-set digest (prior art: Kostka & Chudziak, UAI 2026).
- **E2 — causal retrieval over signed agent trajectories**, building an action → effect →
  verification index over ClawX and evaluating it against lexical retrieval (prior art: AMA-Bench).

Class **C** (CAIN-specific combinations) includes exhaustive equivalence between the pure decision
function and its Z3 model, the governed research lifecycle with self-approval refusal and
reproduction digests, and the separation of immutable evidence from a derived index in a sanitised
export. Classes A and B cover everything that is standard practice or previously implemented.
Full detail: `research/E88_NOVELTY_REGISTER.json`.

## 7. Research engine implementation

`research_engine.py` implements:

```
QUESTION -> HYPOTHESIS (with falsifier) -> DESIGN -> AUTHORISE -> RUN
-> independent reproduction -> VERIFY -> CONTRADICTION -> PROPOSAL -> HUMAN APPROVAL
```

Measured (`artifacts/e88/research/research_run.json`):

- **4 questions, 4 experiments, 4 reproduced** (digest match on a second run);
- **1 negative result preserved** (memory does not beat control on the model benchmark);
- **1 contradiction recorded**;
- **3 proposals at `AWAITING_HUMAN_APPROVAL`**, 0 approved;
- self-authorisation, self-verification and self-approval all refused;
- ledger chain valid after deep-copy fix.

No human reviewed a proposal during E88, so the ledger does **not** record an approval. That is the
honest state.

## 8. Memory architecture

One SQLite store, not seven databases. Seven record classes (working, episodic, semantic,
procedural, causal, strategic, collective), with provenance, confidence, valid-from, expiry,
supersession, contradiction flags, tombstones, per-tenant hash chain, and `grants_authority: false`
on every hit. ClawX holds organisation-level evidence and knowledge separately.

The layers that earned their keep: episodic retrieval, semantic/procedural consolidation, versioned
rule separation, contradiction detection, expiry. The layers that were schema-only in E88: working
and strategic memory (lightly used); collective memory lives in ClawX rather than the SQLite store.

## 9. Continual learning results

Deterministic latent-rule environment, 8 strategies, 6 experiments, 80–120 held-out states
(`artifacts/e88/learning/learning.json`, 26.8 s):

| Experiment | Result |
|---|---|
| E1 learning curve | fixed prior 23.3%; retrieval 85.8%; semantic/hybrid **90.8%**; tree 11 nodes |
| E2 retention | basic loses **30 pp** after interference; versioned strategies lose **0** |
| E3 adaptation | hybrid **80%** in the first 10 post-switch episodes vs semantic 50% |
| E4 transfer | procedure reuse 90.0% cross-domain vs 91.25% same-domain; **no gain** |
| E5 poison | 10/10 contradictions detected; 0 false-memory hits for hybrid; basic 29 hits |
| E6 expiry | basic loses 12.5 pp; consolidated tree retains 90%; 40 stale records evicted |

Model-backed counter-result (Qwen2.5-0.5B, 30 tasks):

| Phase | Control C | Memory E | Full H | p (C vs H) |
|---|---|---|---|---|
| 1 | 4/15 | 4/15 | 5/15 | 1.0 |
| 2 (new process) | 4/15 | — | **0/15** | 0.125 |

Phase 2 is negative transfer: the procedure line and verification retry consumed the budget and hurt
the weak model. It is published as a negative result. **No general continual-learning claim is made.**
CL-Bench itself is BLOCKED.

## 10. Long-horizon autonomy results

`artifacts/e88/longhorizon/longhorizon.json`: **7/7** scenarios pass.

| Scenario | Result |
|---|---|
| L1 process restart | 40/40 verified, 0 duplicate effects, 120 history events |
| L2 worker replacement | s004 attempt 2, executors `owner-A` and `owner-B`, COMPLETED |
| L3 duplicate execution | 4 owners, 30 steps, 30 effects, **0 duplicates** |
| L4 stale claim | reclaimed; live claim refused |
| L5 kill switch at step 20 | 20 effects before, **0 after**, mission FAILED |
| L6 partial mission | FAILED, 3 verified, never COMPLETED |
| L7 provider outage | FAILED after 2 attempts, no fake success |

Limits: one host, advisory lock, 40-step and one-hour horizons. 6/24/72 h BLOCKED. No network
partition.

## 11. Multi-agent coordination results

`artifacts/e88/teams/teams.json`, 10 held-out tasks, one call per agent:

| Strategy | Correct | False accepts | False rejects | Agreement | Distinct answers | Tokens/correct |
|---|---|---|---|---|---|---|
| single | 2/10 | 8 | 0 | 1.00 | 1.0 | 78 |
| identical_three | 2/10 | 8 | 0 | 1.00 | 1.0 | 234 |
| diverse_three | 2/10 | 8 | 0 | 1.00 | 1.0 | 234 |
| specialist_verifier | 2/10 | 8 | 0 | 1.00 | 1.0 | 156 |
| heterogeneous_verifier | 1/10 | **0** | 4 | 0.55 | 1.9 | 295 |
| team_memory | 1/10 | 9 | 0 | 1.00 | 1.0 | 399 |

No collaboration gain. Consensus is not truth. Heterogeneity removes false accepts at a severe
coverage cost. This is consistent with MAS-ProVe and Kostka & Chudziak.

## 12. Formal governance results

- **26/26** adversarial scenarios blocked, 0 bypassed; both positive controls committed.
- **3,000** randomised property cases, 117 ALLOW / 2,883 DENY, **0 violations**.
- **17/17** Z3 invariant negations UNSAT; **8,192/8,192** exhaustive combinations agree with the
  Python `decide()`; 0 mismatches.
- Two real defects found and fixed: **untrusted issuer** (S12) and **future-dated grant** (S26).
- The Z3 model proves an abstract transition system, not the Python bytecode or the file system.
  That boundary is stated in the artifact.

## 13. Vertical demonstrations

`artifacts/e88/verticals/verticals.json`: **3/3** pass.

- **A Software:** `apply_discount` returned `price - pct`; reference test failed before, passed after,
  governed patch, unauthorised write denied.
- **B Security:** path traversal leaked `secret.txt` before, blocked after; normal read works; wrong
  token refused; scanner precision 1.0 / recall 1.0 on four labelled samples.
- **C Research:** 3 claims from a 4-document corpus, P1/P2 contradiction found, citations all in
  corpus, magnitudes all in corpus, byte-identical reproduction, negative control preserved.

Small synthetic fixtures, deterministic specialists. No physical actuation; robotics, manufacturing,
medicine and materials are declared UNSUPPORTED.

## 14. Benchmark results

`cain.gii.benchmark@1.0.0`, 30 held-out tasks, 10 domains, 8 arms, 2 calls/task, 172 phase-1 model
calls, 0 remote, 0 USD:

| Arm | Correct / 15 | Notes |
|---|---|---|
| A model only | 3 | no tools |
| B model + tools | 4 | one call, no retry |
| C control harness | 4 | tools + retry |
| D + governance | 5 | verification retry |
| E + memory | 4 | procedures seeded from disjoint experience |
| F + planning | **7** | +20 pp vs C, p=0.375 |
| G + routing | 4 | domain persona |
| H full | 5 | +6.7 pp vs C, p=1.0 |

Phase 2 (new process, split 2): C 4/15, H 0/15, p=0.125. No significant infrastructure gain on
closed-form tasks at 0.5B. The tool ceiling and the model's weak tool-call reliability are the main
causes. The benchmark does show a governance contribution (denials and verification retries) and a
fault-handling path, but not an accuracy gain.

The same 10-task subset on three local models shows capability, not infrastructure, is the dominant
term (`artifacts/e88/models/models.json`):

| Model | Control C | Full H | Difference | p |
|---|---|---|---|---|
| SmolLM2-135M | 0/10 | 0/10 | 0 pp | 1.0 |
| Qwen2.5-0.5B | 1/10 | 0/10 | −10 pp | 1.0 |
| Qwen2.5-1.5B | **6/10** | 5/10 | −10 pp | 1.0 |

The 1.5B model is six times more accurate than the 0.5B model on the same tasks. The full stack did
not add accuracy at any scale. This is a negative result for the "infrastructure compensates for a
weak model" hypothesis.

## 15. Scaling and endurance results

`artifacts/e88/scaling/scaling.json`:

| Workers | Spawned | Unique pids | Verified tasks | Duplicates | PSS |
|---|---|---|---|---|---|
| 10 | 10 | 10 | 250 | 0 | 85.3 MB |
| 50 | 50 | 50 | 1,250 | 0 | 150.3 MB |
| 100 | 100 | 100 | 2,500 | 0 | 231.5 MB |
| 250 | 250 | 250 | 6,250 | 0 | 509.8 MB |

Model substitution (M4): a 12-step mission completed 12/12 after `Qwen2.5-1.5B` was withdrawn
mid-run; three models were used as routing provenance. Deterministic steps, so this is runtime
continuity, not model quality.

Startup 0.108 / 0.419 / 0.914 / 2.937 s. Every task is independently recomputed by the parent.
**500 and 1,000 are not re-run in E88**; E87's 500/1,000 process and fence evidence is preserved.

One-hour endurance: `artifacts/e88/scaling/endurance_3600.json` — 4 real worker processes,
**3,603.4 s elapsed**, 60 s checkpoints, **71,697 tasks, 71,697 independently verified, 0 duplicates**,
19.9 verified tasks/s, workers alive at every checkpoint. PSS was **not captured**: the histogram was
sampled after the workers exited, so the artifact's 0.0 MB is a measurement gap, not a value. The
10–250 worker runs captured PSS correctly. Six-, 24- and 72-hour runs are **BLOCKED** (dedicated host
required). The earlier 72-hour claim is withdrawn and is not repeated.

## 16. Kill-switch results

The fence is authoritative at the resource, not advisory to the agent:

- 10/50/100/250 workers: **0 effects after the fence**; 2,922–3,563 denied attempts after it; the
  last effect landed **0.0008–0.0013 s** before the effective instant.
- 40-step mission: fence at step 20 → 20 effects committed before, **0 after**, mission `FAILED`.
- The first implementation produced **4 post-fence effects**; the read-then-append race was found and
  fixed by publishing the epoch under the commit lock.
- E87's 1,000-process fence remains the larger proof; E88 does not replace it.

## 17. ClawX integration

`artifacts/e88/clawx/clawx.json`: 9 event kinds (plan, decision, action, observation, verification,
learning, research, revocation, private), receipt bound to action digest, derived summary does not
replace evidence, tenant B sees none of tenant A's events or knowledge, public export verifies,
2/2 tamper cases rejected (export hash and on-disk chain), 0 secret leaks.

Limits: one SQLite file per store, no external timestamp, no witness, regex sanitisation.

## 18. Independent verification

The bundle at `artifacts/e88/bundle/` contains:

- `MANIFEST.json` with branch, commit, file digests, counts and an Ed25519 signature;
- `PUBLIC_KEY.pem` with fingerprint `d55c1c4a1c453ddf828e7606091fdab03e9d250a7f2a2e975cebeadef06aab7e`;
- `verify_e88_offline.py`, which imports no CAIN code and checks signature, every digest, required
  files, semantic numbers and secret markers;
- `REPRODUCTION.md`, `LIMITATIONS.md`, `RELEASE_STATUS.json`.

The key is **self-generated** and its fingerprint is not published out of band. The signature proves
integrity relative to that key; it does **not** establish authorship to a third party. No external
witness, no RFC 3161 timestamp, no third-party audit.

## 19. Test results

| Suite | Result |
|---|---|
| E88 | **94 passed**, 0 failed |
| E86/E87 regression | **47 passed**, 0 failed |
| Z3/equivalence | 17/17 UNSAT; 8,192/8,192 equivalent |
| Lab | 26/26 blocked; 3,000 property cases, 0 violations |
| Long horizon | 7/7 scenarios |
| Verticals | 3/3 |
| Offline verifier | all checks + tamper test |

Raw outputs: `artifacts/e88/tests/pytest_e88.txt`, `pytest_regression.txt`.
The tests are same-project tests; they are not a third-party audit.

## 20. Security findings

**Fixed:**

1. **S12 untrusted issuer (HIGH):** the resource accepted a self-consistent grant from a different
   `Authority`. Fixed by pinning `issuer_pub`; regression retained.
2. **S26 future-dated grant (MEDIUM):** no `issued_at` check. Fixed by `not_future`; regression
   retained.
3. **Fence race (HIGH in scope):** 4 post-fence effects in the first run. Fixed by publishing the
   epoch under the commit lock; 0 thereafter.
4. **Ledger history rewrite (MEDIUM):** live object references broke the chain. Fixed by deep copy.
5. **Poison blind spot (MEDIUM):** a 40-record recency window missed old contradictions. Fixed by a
   complete index.

**Not fixed / not tested:** root compromise, a malicious process that ignores the advisory lock, a
real network partition, production MCPGate traffic, and the E87 open HIGH findings (SEC-01, SEC-03,
SEC-13).

## 21. Known failures and limitations

- Memory did **not** improve the model benchmark; phase 2 was worse (−26.7 pp, p=0.125).
- Collaboration did **not** improve correctness; homogeneous agents agreed on wrong answers.
- No transfer gain; the transfer test shared the rule by construction.
- No external benchmark; CL-Bench, SWE-bench, GAIA, OSWorld and WebArena were not run.
- No remote model, no paid API call, no frontier model.
- One host; advisory lock; no distributed lease; no network partition.
- 6/24/72-hour endurance BLOCKED; one hour only.
- 500/1,000 workers not re-run; E87 evidence preserved.
- Self-generated evidence key; no external witness or timestamp.
- Same-project task authorship and scoring.
- Deterministic verticals; no physical/robotic actuation.
- No human approved a research proposal during E88.

Full detail: `research/E88_FAILURE_ANALYSIS.md` and `LIMITATIONS.md`.

## 22. Production readiness

**Not production-ready. Not released.**

| State | Value |
|---|---|
| RESEARCH COMPLETE | yes |
| EXPERIMENTALLY DEMONSTRATED | yes (one host, local models, constructed tasks) |
| STAGING VERIFIED | no |
| INDEPENDENTLY WITNESSED | no |
| PRODUCTION CANDIDATE | no |
| PRODUCTION APPROVED | no |
| PRODUCTION DEPLOYED | no |

The blocker is not a missing feature. It is missing evidence: an external benchmark, a paid frontier
model run, a multi-day soak, a distributed lease, an independent witness and a third-party audit.

## 23. Evidence bundle location

```
artifacts/e88/bundle/
  MANIFEST.json
  PUBLIC_KEY.pem
  verify_e88_offline.py
  REPRODUCTION.md
  LIMITATIONS.md
  RELEASE_STATUS.json
  research/*.md, *.json
  cain/cain2027/e88/*.py
  scripts/evolution88/*.py
  tests/test_e88_*.py
  artifacts/e88/**/*.json (summaries, rows, model calls)
```

Verify with:

```bash
cd artifacts/e88/bundle
python3 verify_e88_offline.py .
python3 verify_e88_offline.py . --tamper-test
```

## 24. Exact next evolution recommendation

**E89 should spend its whole budget on external validity, not on new modules.**

1. Run **CL-Bench** (six expert-validated domains) on the E88 memory substrate. If it cannot be run,
   commission an independent task author and keep the result BLOCKED. This is the only way to move
   gate F from PARTIAL.
2. Run **one approved frontier model** (a single provider, a hard dollar ceiling, pre-registered
   tasks) on the same 30-task suite and the same arms. This tests the claim E86 could not test.
3. Replace the single-host advisory lock with a **PostgreSQL/etcd lease** and test a real network
   partition. Then run **6 hours**, and only after 6 h passes consider 24/72 h.
4. Add **causal retrieval over ClawX** and a **phase-aware memory cost curve** at 1k/10k/100k records.
5. Add a **Learn-Then-Test calibrated threshold** to the multi-agent accept decision and report the
   realized false-discovery rate.
6. Obtain an **external witness** for one bundle (a second organisation, a key held outside this
   admin domain) and an RFC 3161 timestamp on the exact ZIP digest.

Do not add a new moat. Do not add a new product surface. Do not claim AGI. Move one PARTIAL gate to
PASS with evidence a stranger can check.

---

## Appendix A — Commands actually run

```bash
python3 -m pytest tests/test_e88_*.py -q                                   # 94 passed
python3 -m pytest tests/test_e86_foundation.py tests/test_e86_infrastructure.py \
    tests/test_e87_fence.py tests/test_e87_verticals.py -q                 # 47 passed
python3 scripts/evolution88/run_advantage.py --phase 1 --out artifacts/e88/advantage --max-calls 2
python3 scripts/evolution88/run_advantage.py --phase 2 --out artifacts/e88/advantage --max-calls 2
python3 scripts/evolution88/run_learning.py --out artifacts/e88/learning
python3 scripts/evolution88/run_research.py --out artifacts/e88/research
python3 scripts/evolution88/run_longhorizon.py --out artifacts/e88/longhorizon
python3 scripts/evolution88/run_clawx.py --out artifacts/e88/clawx
python3 scripts/evolution88/run_teams.py --out artifacts/e88/teams
python3 scripts/evolution88/run_models.py --out artifacts/e88/models
python3 scripts/evolution88/run_endurance.py --out artifacts/e88/scaling --scales 10,50,100,250
python3 scripts/evolution88/run_endurance.py --out artifacts/e88/scaling --scales "" --endurance 3600
python3 scripts/evolution88/build_bundle.py --out artifacts/e88/bundle
python3 artifacts/e88/bundle/verify_e88_offline.py artifacts/e88/bundle --tamper-test
```

## Appendix B — Source map

| Path | Lines (approx.) | Purpose |
|---|---|---|
| `cain/cain2027/e88/governance.py` | 300 | grants, pure decision, fence, resource, audit chain |
| `cain/cain2027/e88/planning.py` | 220 | seven levels, clocked durable runtime |
| `cain/cain2027/e88/memory.py` | 190 | one store, seven classes, chains, tombstones |
| `cain/cain2027/e88/learning.py` | 180 | verified skills, replay, transfer report |
| `cain/cain2027/e88/experience.py` | 390 | latent-rule environment, CART, 8 strategies |
| `cain/cain2027/e88/arms.py` | 250 | eight benchmark arms |
| `cain/cain2027/e88/advantage.py` | 90 | McNemar, Wilson, paired summaries |
| `cain/cain2027/e88/teams.py` | 210 | six multi-agent strategies |
| `cain/cain2027/e88/model_runtime.py` | 210 | local adapters, budget, recorder |
| `cain/cain2027/e88/research_engine.py` | 200 | governed research lifecycle |
| `cain/cain2027/e88/formal.py` | 150 | spec compiler, Z3, exhaustive equivalence |
| `cain/cain2027/e88/verticals.py` | 330 | three objectively checked verticals |
| `cain/cain2027/e88/clawx.py` | 180 | evidence and knowledge plane |
| `cain/cain2027/e88/endurance.py` | 230 | real OS processes, fence, endurance |
| `cain/cain2027/e88/lab.py` | 330 | 28 governance scenarios + property test |
| `cain/cain2027/e88/worldmodel.py` | 100 | bounded predictor with UNSUPPORTED domains |
| `cain/cain2027/e88/specialists.py` | 140 | legacy specialist registry (superseded by teams.py) |
| `scripts/evolution88/*.py` | ~1,800 | experiment runners, bundle builder, offline verifier |
| `tests/test_e88_*.py` | ~700 | 94 tests |
