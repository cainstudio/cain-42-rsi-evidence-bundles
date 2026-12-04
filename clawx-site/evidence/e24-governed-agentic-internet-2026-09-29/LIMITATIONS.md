# CAIN-42 E24 limitations

- **NOT_IMPLEMENTED** -- In-process library; protocol adapters normalize reference messages and are not network servers; no third-party agent, A2A peer or MCP server has been governed by E24
- **SIMULATED** -- Every wallet, escrow, market and settlement is SIMULATED over abstract units; real-money currencies are refused
- **SIMULATED** -- The extreme simulation evaluates the governance rules over compact state and does not recompute signatures per message; it is a controlled model, not real-world behaviour
- **UNKNOWN** -- Anomaly detection recall against real adversaries is unmeasured; agents that show only one anomaly kind stay SUSPECTED (by design) and keep read-only authority
- **UNKNOWN** -- Trust vectors are supplied by the reference fixture; how real organizations compute them is out of scope
- **NOT_PERFORMED** -- Single-host, in-process; no multi-host partition was injected
- **UNVERIFIED** -- Proof signed with an ephemeral build key, not a production trust root
- **NOT_PERFORMED** -- Third-party review
