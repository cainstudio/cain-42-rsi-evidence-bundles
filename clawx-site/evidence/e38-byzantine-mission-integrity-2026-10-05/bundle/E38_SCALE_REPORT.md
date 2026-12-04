# E38 Scale Report -- SIMULATION

SIMULATION -- single host, single process; NOT a production deployment

-    100 missions (FULL_LEDGER): 22.1 missions/s, authorize+commit p50 9.858 ms / p99 214.171 ms, state 7823 B/mission, proof 7086 B, replay p50 4.73 ms
-   1000 missions (FULL_LEDGER): 10.0 missions/s, authorize+commit p50 9.253 ms / p99 389.57 ms, state 7829 B/mission, proof 7095 B, replay p50 5.462 ms
-  10000 missions (FULL_LEDGER): 16.4 missions/s, authorize+commit p50 8.15 ms / p99 264.751 ms, state 7835 B/mission, proof 7104 B, replay p50 19.416 ms
- 100000 missions (PURE_VALIDATION_ONLY (OIR + attenuation; no ledger)): 194.15 us/mission
- 1,000,000 events (hash chain, streamed): 48,102 events/s append, verify 24.026 s, head matches: True

Host was shared with other sessions (load average recorded in the JSON); latencies are inflated by contention, not tuned. peak_traced_mem only covers memory retained per iteration (ledgers are discarded), so it is not a whole-fleet memory figure. Network not measured.
