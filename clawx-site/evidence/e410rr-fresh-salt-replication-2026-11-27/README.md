# E410-RR — fresh-salt replication of E408-R

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

I ran the E408-R engine again with **new blind salts**, not the published ones. It completed after **1,213.21 s** on a loaded host.

- Verdict: **GOVERNED_SHARED_MEMORY_RSI_SUPPORTED**
- Primary governed: **99.72%** (2,872/2,880)
- Replication governed: **99.20%** (2,857/2,880)
- Ungoverned: **51.88%**; isolated: **63.51%**; no-counterexample ablation: **84.51%**
- Governed poison admitted: **0**; ungoverned: **48 per salt (96 total)**
- Security probes: **16/16**
- H1–H6: **SUPPORTED**; H7 external review: **BLOCKED**
- Wrap verifier: **8/8**

This confirms the E408-R direction on fresh salts. It is **not** an external reviewer and **not** a third-party audit. Same host, same design, deterministic agents, 0 model calls. The published E408-R verifier separately passed **21/21** with **28,800** sealed AST re-executions.

Files: `E410RR_INDEPENDENT_REPLICATION.json`, `E408-R_RUN_REPORT.json`, `E408-R_PREREGISTRATION.json`, `E408-R_SALT_REVEALED.json`, `verify_e410rr_offline.py`, `VERIFY_OUTPUT.txt`.
