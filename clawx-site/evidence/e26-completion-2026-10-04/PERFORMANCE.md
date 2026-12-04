# E26 Performance (measured)

Source: `artifacts/e26/E26_PERFORMANCE_RESULTS.json` (in-process control-plane microbenchmarks).
Values are milliseconds.

| Plane | Operation | p50 | p95 | p99 |
|---|---|---|---|---|
| CONTROL | settlement build | see artifact | | |
| CONTROL | invariants (all 30) | | | |
| AUTHORIZATION | binding verify | | | |
| EXECUTION | observation add+verify | | | |
| SETTLEMENT | quorum→reconcile→settle | | | |
| SETTLEMENT | reconciliation | | | |
| REPLAY | settlement replay | | | |
| VERIFICATION | certificate sign+verify | | | |

(Exact p50/p95/p99/max are in the artifact.)

## What is NOT measured
Multi-host consensus/settlement latency under load, throughput under concurrency, network overhead,
CPU/memory under a sustained soak. The 20-second soak in `E26_SOAK_RESULTS.json` reports a bounded
throughput and RSS delta but is **not** a performance benchmark.
