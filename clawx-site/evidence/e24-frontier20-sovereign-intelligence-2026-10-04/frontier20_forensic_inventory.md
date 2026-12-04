# E24 — Frontier-20 Forensic Inventory

Machine-readable registry: `cain/e24/frontier20_registry.json` (20 products, sha256 recorded).

Method: source inspection of `cain/cain_*.py`, the live `/fabric/<product>/status` routes, and the
prior forensic campaign artifacts. Reachability was measured; correctness is claimed only where
product tests exist.

| # | Product | Governance role | Authority boundary | HW class | Executor |
|---|---|---|---|---|---|
| 1 | OpenShell | kernel sandbox enforcement | MCPGate capability token | SOFTWARE_ONLY | real (in-process) |
| 2 | MemVault | governed memory | agent namespace + tenant | SOFTWARE_ONLY | real (in-process) |
| 3 | VIGIL | behavioral risk | risk signal only | SOFTWARE_ONLY | real (in-process) |
| 4 | SCITT | append-only evidence | append-only log | SOFTWARE_ONLY | real (in-process) |
| 5 | Hardware Sentry | boundary/appliance | no physical DPU (emulated) | EMULATED | conformance |
| 6 | RIG | identity + capability tokens | Ed25519 + single-use token | SOFTWARE_ONLY | real (in-process) |
| 7 | Digital Twin | counterfactual simulation | SIMULATED only | SOFTWARE_ONLY | conformance |
| 8 | Exploit Shield | static code screen | screen != authorization | SOFTWARE_ONLY | conformance |
| 9 | Epistemic Quorum | multi-model agreement | agreement != authority | SOFTWARE_ONLY | conformance |
| 10 | Steganography Firewall | egress sanitation | sanitize != authorize | SOFTWARE_ONLY | conformance |
| 11 | PCC | bounded SMT check | bounded arithmetic only | SIMULATED | conformance |
| 12 | Speculative FF | counterfactual branches | SIMULATED | SOFTWARE_ONLY | conformance |
| 13 | Cartel Detector | collusion risk | risk signal only | SOFTWARE_ONLY | conformance |
| 14 | PolicyForge | policy synthesis | proposal only | SOFTWARE_ONLY | conformance |
| 15 | Actuation Guard | physical action limits | kinematic model; no CAN bus | SIMULATED | conformance |
| 16 | zkAgent | trajectory proof | algebraic reference, not zkVM | SIMULATED | conformance |
| 17 | PathCorrection | trajectory correction | model-predictive; simulated | SOFTWARE_ONLY | conformance |
| 18 | LatentGuard | activation anomaly | caller-submitted vectors | SOFTWARE_ONLY | conformance |
| 19 | SwarmGossip | state reconciliation | gossip != authority | SOFTWARE_ONLY | conformance |
| 20 | CXL-Sentry | memory aperture protection | software range check; no CXL device | EMULATED | conformance |

**Coverage:** reachability 20/20 (`E24_CONFORMANCE_RESULTS.json`); in-process governed execution 5/20;
conformance-only 15/20 (labelled, not counted as executed).
