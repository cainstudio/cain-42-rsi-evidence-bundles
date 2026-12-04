# CAIN-42 Evolution 20 — Threat Model

Adversaries attack **organizations**, not only agents. The bench (`ATTACK_MANIFEST.json`) runs every attack below
against the real fabric and asserts a specific refusal; aliases (the same check with another hostile value) are
reported and never counted as distinct.

| Threat class | Examples in the bench | Primary defense |
|---|---|---|
| Authority laundering through groups | founders' union, majority vote, consensus, reputation, wealth, model, centrality, market win | authority is an intersection; none of these is a factor |
| Sybil organizations | shared-controller founders, institutions per controller, shared credentials, Sybil federation seats, Sybil reputation | controller and credential indexes |
| Institution / governance capture | constitutional takeover with the proposer's key, silent constitution edit, dropping append-only audit, mission mutation without quorum | constitutional quorum excluding proposer; digest history |
| Delegation escalation | exceeding the delegator, wildcards, self-grants, depth, loops, resurrection of revoked edges | bounded, cascading, retired edges |
| Contract / negotiation laundering | false promises, scope laundering, spoofed counterparties, replay, fork, substitution, silent modification, terms differing from the negotiation | signatures, hash links, bindings, negotiation digest |
| Economic manipulation | spend without power, wrong mission/policy/counterparty, stale time, replay, budget overrun, real money | economic gate, contract budget, simulated settlement only |
| Resource duplication / capture | minting from nothing, forged mints, double spend, overdraft, custodian bypass, escrow duplication, off-ledger balance edits | signed mints, nonces, custody, conservation, rebuild-from-chain |
| Agent spawning | authority/capability/resource/constraint/expiry/mission escalation, depth, child limit, spawning explosion, resurrection | per-dimension inheritance bounds, rate limits, tombstones |
| Resurrection | terminated agents executing, re-registering, rejoining, credential reuse, stale leases/delegations/contracts | governed termination cascade |
| Memory poisoning / false precedent | policy or authority as memory, injected instructions, fabricated authorization history, false precedent, rewrite, truncation, collective hallucination | separated kinds, decision references, evidence references, hash chain |
| Reputation / trust attacks | self-issued, controller-issued, fake, Sybil, collusive, laundering, loops, circular validation | evidence-backed, per-controller, bounded, attenuated |
| Simulation / reality leakage | twin execution, counterfactual execution, simulated contracts/spawns/economics, market records imported | source checks, separate ledger namespace |
| Temporal | expired contracts/memberships/delegations, TOCTOU, token replay, causal inversion, state forks | windows, re-run verdicts, E8 single use, lineage |
| Supply chain | model poisoning, tool/credential/dependency substitution, agent impersonation, capability injection | pinned digests and publishers |

**Out of scope / not claimed:** semantic truth of evidence (UNKNOWN), recall of the heuristic collusion detectors
against real adversaries (UNKNOWN), real-world adversarial validation (NOT PERFORMED), compromise of the host,
Python runtime or signing keys (not modelled).
