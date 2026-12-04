# E91 Long-Horizon Report

## 1-hour continuous mission

| measure | value |
|---|---|
| requested duration (s) | 3600.0 |
| elapsed (s) | 3561.4 |
| completed | True |
| tasks | 7200 |
| effects | 7200 |
| independently verified | 7200 |
| duplicates | 0 |
| event chain intact | True |
| workers spawned | 8 |
| fault kinds injected | conflicting_update, context_reset, coordinator_restart, memory_restart, partition, provider_outage, revoke, stale_owner, suspend, worker_kill, worker_replace |
| resource rejects | {"GRANT_REVOKED": 2395, "STALE_FENCE": 2} |
| kill: effects after fence | 0 |
| kill: request to effective (s) | 0.000188 |

## active kill scenario

| measure | value |
|---|---|
| requested duration (s) | 600.0 |
| elapsed (s) | 123.2 |
| completed | False |
| tasks | 1000 |
| effects | 150 |
| independently verified | 150 |
| duplicates | 0 |
| event chain intact | True |
| workers spawned | 4 |
| fault kinds injected | none |
| resource rejects | {"KILL_FENCE": 3} |
| kill: effects after fence | 0 |
| kill: request to effective (s) | 0.000152 |

## Reading the results (audit findings A2/A3 by session ec, accepted)

- Duration: the 'run_1h' mission ran **59.4 min (3561 s)**, not a full hour; all tasks were verified. The 1-hour endurance gate is therefore **PARTIAL**, not PASS.
- In-flight kill evidence comes from the **active_kill** run (kill engaged while tasks were pending). In run_1h the kill fence was engaged after completion, so its 0 in-flight effects are trivially true.
- Resource refusals in run_1h: {"GRANT_REVOKED": 2395, "STALE_FENCE": 2}. The GRANT_REVOKED count comes from the two 300 s scope-revocation faults: workers kept claiming tasks in the revoked scope and every commit was refused at the resource until the grant was re-issued with a new epoch. STALE_FENCE came from the partitioned / paused workers returning with an expired lease. None of these refusals produced an effect (effects = verified, 0 duplicates).

Durations not completed are BLOCKED: 6 h (E91), 24 h and 72 h were not run in E91. (E89's 6 h mission is separate E89 evidence.)

Limits: one host; SQLite crash-fault tolerance, not Byzantine and not multi-host; the partition is heartbeat suppression; tasks are deterministic digests, not model work; 'database restart' is covered only as coordinator/memory-service restarts, not a database-engine restart.
