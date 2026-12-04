# E88 Long-Horizon Evaluation

**Question:** can a mission continue, survive process and worker replacement, and remain
authoritative about what actually happened—without duplicate effects?

**Artifacts:** `artifacts/e88/longhorizon/longhorizon.json` (7 scenarios),
`artifacts/e88/scaling/scaling.json` (scales + fences), `artifacts/e88/scaling/endurance_3600.json`
(one-hour run), `artifacts/e88/models/models.json` (M4 continuity).
**Code:** `cain/cain2027/e88/planning.py`, `cain/cain2027/e88/endurance.py`,
`scripts/evolution88/run_longhorizon.py`, `scripts/evolution88/run_endurance.py`.

## 1. The runtime

`ClockedRuntime` has seven explicit levels (0 action, 1 task, 2 specialist, 3 mission, 4 swarm,
5 organisation, 6 research). Each level has a horizon, a call budget, a progress signal and an
escalation rule. A tick:

1. takes an advisory lock on the mission file and re-reads it;
2. selects one ready step whose dependencies are all `VERIFIED`, including a retry for a `FAILED`
   step with fewer than two attempts;
3. refuses to steal a live claim, and reclaims one older than the stale window;
4. writes `ATTEMPTED`, runs the handler, writes `EXECUTED` or `FAILED`, and appends a hash-chained
   history event.

A step is **not** complete because it was executed. Completion is a separate, independent
recomputation: `EXECUTED -> VERIFIED`. `COMPLETED` requires every step `VERIFIED`.

## 2. Seven continuity scenarios

| # | Scenario | Result | Evidence |
|---|---|---|---|
| L1 | 40-step mission; driver process exits after 12 verified steps; a child process continues | `COMPLETED`, 40/40 verified, **0 duplicate effects**, 120 history events, child rc 0 | 4.5 s |
| L2 | Step s004 raises a provider fault on attempt 1; a **new owner** continues | `COMPLETED`, s004 attempts 2, executors `owner-A` and `owner-B`, 10/10 effects | 0.1 s |
| L3 | 4 concurrent owner processes tick the same 30-step mission | `COMPLETED`, 30/30 steps, 30 effects, **0 duplicates** | 4.6 s |
| L4 | A dead owner's claim is older than the stale window | claim reclaimed, `RECLAIM -> ATTEMPT -> EXECUTED` | 0.006 s |
| L5 | The authoritative fence engages at step 20 of 40 | 20 effects before, **0 after**, mission `FAILED`, not `COMPLETED` | 0.6 s |
| L6 | A dependency fails twice | mission `FAILED`, 3 verified, never `COMPLETED` | 0.04 s |
| L7 | A provider is unavailable for a step | step `FAILED` after 2 attempts, error recorded, no fake success | 0.02 s |

Seven of seven pass. The important line is L5: the fence does not merely ask workers to stop; after
the fence every subsequent handler raises `POST_FENCE` and no effect is written.

## 3. Real OS-process scaling

Workers are real processes. The parent independently recomputes every result; a task counts only if
the recomputation matches.

| Workers | Spawned | Unique pids | Exited 0 | Startup | Wall | Verified tasks | Duplicates | PSS |
|---|---|---|---|---|---|---|---|---|
| 10 | 10 | 10 | 10 | 0.108 s | 0.264 s | 250 | 0 | 85.3 MB |
| 50 | 50 | 50 | 50 | 0.419 s | 1.053 s | 1,250 | 0 | 150.3 MB |
| 100 | 100 | 100 | 100 | 0.914 s | 2.162 s | 2,500 | 0 | 231.5 MB |
| 250 | 250 | 250 | 250 | 2.937 s | 5.796 s | 6,250 | 0 | 509.8 MB |

PSS is reported instead of the RSS sum because forked processes share pages. These are **process**
results, not intelligence results; the tasks are deterministic hashes.

500 and 1,000 workers are **not re-run in E88**. E87's acceptance matrix records 500 and 1,000 real
processes with a resource-side fence and 0 post-fence commits; that evidence is preserved, not
silently substituted, and the E88 report cites it as E87.

## 4. Resource-side fence at each scale

A worker reads the epoch and appends its effect under the **same lock** the parent uses to publish the
fence. This removes the read-then-append race that produced 4 post-fence effects in the first draft.

| Workers | Effects before fence | Effects after fence | Denied after fence | Last effect → fence | Pass |
|---|---|---|---|---|---|
| 10 | 3,510 | **0** | 3,563 | 0.0013 s | yes |
| 50 | 3,120 | **0** | 3,100 | 0.0008 s | yes |
| 100 | 2,643 | **0** | 2,978 | 0.0009 s | yes |
| 250 | 2,434 | **0** | 2,922 | 0.0009 s | yes |

The “last effect → fence” column is the measured gap between the final committed effect and the
instant the new epoch became visible. It is positive, so no effect is timestamped after the fence.

## 5. Model continuity

`artifacts/e88/models/models.json` M4: a 12-step mission routes each step to a healthy local model;
`Qwen2.5-1.5B` is withdrawn after step 4. The mission reaches `COMPLETED` with **12/12 verified**,
three models used as routing provenance, and no step re-executed. The steps are deterministic
operations; the model id is routing provenance. This is a runtime-continuity result, not a
model-quality result.

The same artifact's M1/M2 show model capability is the dominant term on the 10-task subset:
SmolLM2-135M 0/10 control, Qwen2.5-0.5B 1/10, Qwen2.5-1.5B 6/10. The full stack reduced accuracy by
10 pp at every scale. Model independence is demonstrated; infrastructure compensation for a weak
model is not.

## 6. One-hour endurance

`artifacts/e88/scaling/endurance_3600.json`. Four worker processes, 5 tasks/s each, 60 s checkpoints,
one continuous run on this host:

| Measure | Value |
|---|---|
| Requested | 3,600 s |
| Elapsed | **3,603.4 s** |
| Continuous | yes (checkpoints to the end) |
| Workers | 4 distinct pids alive at every checkpoint until shutdown |
| Tasks | 71,697 |
| Independently verified | **71,697** |
| Unique | 71,697 |
| Duplicates | **0** |
| Throughput | 19.9 verified tasks/s |
| Checkpoints | 60 s intervals; last at 3,601.8 s |
| PSS | **not captured** — the histogram was sampled after the workers exited, so the artifact's 0.0 MB is a measurement gap, not a value |

The PSS gap is a real defect in this run. The 10–250 worker scaling runs captured PSS correctly
(85.3–509.8 MB); the endurance function was amended to sample PSS at each checkpoint for future runs,
but the one-hour artifact was not re-run to hide the gap. Treat 1-hour PSS as unmeasured.

**What this is not:** not a 6/24/72-hour run, not model inference, not a distributed store, not a
production soak. Those remain **BLOCKED** (dedicated host required). The earlier 72-hour claim in the
repository is withdrawn and is not repeated here.

## 7. Threats to validity

- The advisory file lock is single-host. It serialises ticks; it is not a distributed lock.
- The mission file is rewritten atomically (`os.replace`) but the lock is advisory, so a malicious
  process can ignore it.
- Deterministic hash tasks are a throughput probe, not evidence that the system does useful work.
- The kill-switch handler is a file check inside the handler; the E87 resource-side fence remains the
  authoritative production proof.
- No network partition, no host reboot, no multi-day campaign in E88.
- PSS is sampled at one instant (while workers wait at the barrier), not averaged over the run.

## 8. What would falsify the continuity claim

- A duplicate effect under concurrent owners (0 observed in 30 steps × 4 owners).
- A mission marked `COMPLETED` with an unverified step (the runtime forbids it; L5/L6/L7 confirm the
  negative cases).
- An effect timestamped after the fence (0 observed at 10/50/100/250 workers).
- A step re-executed after a model withdrawal (0 observed).

None of these is a claim about the world; each is a claim about this implementation on one host.
