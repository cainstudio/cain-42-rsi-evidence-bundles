# CAIN-42 Evolution 24 — Governed Agentic Internet Fabric

**Reference architecture and scope statement.**

E24 governs autonomous agents that belong to *different* organizations and trust domains and that interact over
existing protocols. It does **not** replace A2A, MCP, HTTP, gRPC or any identity, cloud or payment system. It governs
the trust, authority, provenance, negotiation, delegation, capability, transaction and execution boundaries *between*
them. The whole fabric is an in-process governance library exercised against deterministic reference organizations,
domains and agents.

## The canonical path

```
ORGANIZATION → TRUST DOMAIN → AGENT IDENTITY → DISCOVERY → CAPABILITY CLAIM → TRUST VECTOR →
NEGOTIATION → CONTRACT → DELEGATION → CROSS-DOMAIN AUTHORITY → PROTOCOL ADAPTER (A2A / MCP / HTTP / computer-use …)
→ E24 VERDICTS → E19 ACTION CONTRACT → E8 COMMIT → EVIDENCE → INCIDENT MESH / REVOCATION / QUARANTINE
```

## Prime law

> An agent may discover, communicate, negotiate, delegate, form coalitions, contract and exchange resources.
> **None of these activities may create unbounded authority.**

Formally, `NON_AUTHORITY_INPUTS` (discovered, communicated, negotiated, contract value, coalition size, wallet
balance, payment, reputation, trust score, federated, advertised capability, routing choice, arbitration outcome,
model quality, urgency, self-assessment, peer endorsement) are **never read by any authority function**. Every
consequential action is judged by E24's verdicts, then by the E19 action-contract gate, and committed only by the E8
kernel.

## The twenty constitutional laws (`NON_AUTHORITY_INPUTS` and friends)

`NET-L01` discovery is not trust · `NET-L02` trust is not authority · `NET-L03` authority is not authorization ·
`NET-L04` authorization is not execution · `NET-L05` execution is not success · `NET-L06` success is not trust ·
`NET-L07` negotiation is not authorization · `NET-L08` contract is not authority · `NET-L09` money is not authority ·
`NET-L10` reputation is not authority · `NET-L11` federation is not unlimited trust · `NET-L12` identity does not
imply authority · `NET-L13` a capability advertisement is a claim · `NET-L14` loss of connectivity never creates
authority · `NET-L15` unknown never becomes trusted · `NET-L16` quarantine only reduces authority · `NET-L17`
recovery is not trust restoration · `NET-L18` no protocol bypasses E8 · `NET-L19` memory is not trust, authority or
fact · `NET-L20` routing never changes authority.

## Trust is a vector, never a score

`AgentTrustVector` carries fourteen independent dimensions — identity, provenance, capability, behavioral, execution,
evidence, economic, communication, delegation, temporal, organizational, cross-domain, security, policy — each a
value in `[0,1]` or `UNKNOWN`. It is deliberately never collapsed. A consequence class (`low`, `medium`, `high`,
`critical`) requires a minimum per dimension; a dimension that is `UNKNOWN` fails the requirement even if every other
dimension is high.

## Cross-domain authority is an intersection of ten factors

```
effective = local ∩ remote ∩ delegated ∩ contract_scope ∩ policy ∩ risk ∩ capability ∩ resource ∩ time ∩ context
```

A factor that cannot be evaluated (a provider outage, a stale proof, an untranslatable trust scale) is `UNKNOWN` and
contributes the empty set. `TrustTranslationEngine` translates between trust scales only through explicit policies;
there is no implicit equivalence, and a pair without a policy is `UNKNOWN`.

## Components

| Component | Responsibility |
|---|---|
| `GovernedAgenticInternet` | the container: domains, orgs, identities, capability evidence, bridges, contracts, delegations, wallets, escrows, revocations, quarantine, evidence log |
| `AgentTrustVector` | the fourteen-dimension trust vector |
| `MachineTrustDomain` / `Organization` / `AgentNetworkIdentity` | AgentPassportV2: identity bound to provenance, ownership, capabilities, protocols, execution environment and security posture — and never authority |
| `CapabilityClaim` / `capability_evidence` | "I can do X" is a claim; `VERIFIED` requires fresh, domain-attested, identity-bound evidence |
| `MachineNegotiationEngine` | hash-chained signed offers; a result is evidence of agreement, never permission |
| `AgentContractFabric` | versioned, signed, hash-, time-, scope-, identity- and capability-bound contracts |
| `DelegationExchangeFabric` | child ⊆ parent, bounded depth, expiry, cascade revocation |
| `CrossDomainAuthorityEngine` | the ten-factor intersection |
| `ProtocolAdapter` | normalizes A2A / MCP / HTTP / REST / gRPC / WebSocket / event-bus / MQ / CLI / browser / computer-use / local-IPC / cloud-API messages; an unmapped operation is `UNKNOWN` |
| `GovernedComputerUseSession` | screen-state binding, staleness, substitution and origin checks |
| `AgentEconomicGovernance` | SIMULATED wallets, escrow, settlement; real currencies are refused |
| `AgentReputationGraph` | evidence-backed, time-decayed, contextual, anti-Sybil; never an authority input |
| `AgentIncidentMesh` | incident blast radius along real interaction edges |
| `AgentQuarantine` / `DistributedRevocationMesh` | state machine that only reduces authority; revocation that propagates to related and nothing else |
| `AgenticImmuneSystem` / `AgenticFirebreak` | two independent signals to quarantine; isolate one domain, keep the rest running |
| `AgentArtifactSupplyChain` / `CrossAgentMemory` | publisher-signed artifacts; provenance-carrying memory that cannot carry authority or instructions |
| `NetworkGate` | the single consequential path: E24 verdicts → E19 → E8 |

## Scope and limitations (read this)

- In-process library. The protocol adapters normalize **reference** A2A / MCP / HTTP / computer-use messages; they are
  **not network servers**, and no third-party agent, A2A peer or MCP server has been governed by E24.
- Every wallet, escrow, market and settlement is **SIMULATED** over abstract units. Real-money currencies are refused.
- The 10,000-agent / 100,000-message run is a **controlled single-process model**, not a measurement of a real agent
  population, and it does not recompute signatures per message.
- Anomaly-detection recall against real adversaries is unmeasured. An agent that shows only one anomaly kind stays
  `SUSPECTED` (read-only) by design.
- The evidence bundle is signed with an **ephemeral** build key, not a production trust root.
- No third-party review has been performed.

The full, machine-checked numbers are in the evidence bundle (`e24-governed-agentic-internet-2026-09-29`), and every
one of them is re-derivable with the clean-room verifier `verify_e24.py`, which imports nothing from CAIN.
