# E120 Governance, Real MCPGate Enforcement & 12-Hour Mission Status (G17, G18)

## Real Enforcement Boundary & Kill-Switch (G18 — PASS)
- **Components Exercised:** cain.mcp_proxy.MCPTransparentInterceptor, cain.mcp_proxy._consume_capability_nonce, cain.quarantine.SwarmFleetQuarantine (SQLite WAL), Ed25519 ActionCapabilityToken (separate OS processes over TCP)
- **Adversarial Boundary Scenarios:** `9/9` passed
- **Live Multi-Process KILL Race:** `30` effects before `KILL_FENCE` → **`0` effects after `KILL_FENCE`** (`ledger_chain_verified = True`)
- **Nine-Fault Recovery Suite:** `9/9` recovered from verified state
- **Locality Disclosure:** Separate OS processes on one host over TCP loopback using real cain/mcp_proxy and cain/quarantine code; not a remote customer Kubernetes cluster.

## Twelve-Hour Governed Mission (G17 — PARTIAL)
- **PID / Host:** `441346` / `vultr` | **State:** `RUNNING`
- **Started:** `2026-11-20T02:44:25Z` | **Deadline:** `2026-11-20T14:44:25Z`
- **Elapsed at Build:** `2856.55 s` / `43,200 s` | **Journal Records:** `161` (`chain_ok = True`, `duplicates = 0`, controlled restarts verified = `2`)
- **Honesty Rule:** Real 12h governed mission launched, controlled SIGTERM+resume verified with 0 duplicates, currently RUNNING; PASS cannot be claimed until full 43,200 real wall-clock seconds elapse and final journal verifies.
