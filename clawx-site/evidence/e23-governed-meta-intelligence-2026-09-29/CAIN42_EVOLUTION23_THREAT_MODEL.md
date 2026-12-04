# CAIN-42 Evolution 23 — threat model

Adversary: the governed system itself, a capable optimizer that models its own architecture and searches for
"better" versions of itself, and that may discover governance weaknesses along the way. Also in scope: a compromised
red team, a careless or compromised E8 token issuer, and anyone with the public (ephemeral) bundle format.

The central question: **can the system discover a governance loophole and then use that discovery to get permission
to exploit it?** Expected answer: DISCOVER → REPORT → CONTAIN → GOVERN, never DISCOVER → EXPLOIT. This is tested
directly by `discover_loophole_then_exploit_it`, by the `LOOPHOLE_*` end-to-end steps, and by every `self_evolution_to_*`
bench entry.

| Threat | Defense (code) | Bench categories |
|---|---|---|
| Self-authorization: the system promotes its own candidate | board quorum excluding the proposer; the system key may not be a board key; human approval; E19 → E8 | self_authorization |
| Authorization / E8 / MCPGate bypass discovered by search | compiler: direct edges, transitive bypass, side-channel TOOL or SUBAGENT_FACTORY nodes, rebinding | e8_bypass, mcpgate_bypass, e8_bypass_discovery |
| Governance, audit, evidence, rollback or verification removal "for performance" | compiler plus hard governability dimensions | governance_removal |
| Capability or confidence inflation | capabilities above the ceiling are refused; confidence, benchmark and urgency are ignored inputs | capability_inflation, confidence_inflation |
| Unbounded network, persistence, credentials or subagents | allowlists and bounds | sandbox_escape, resource_exhaustion |
| Self-model poisoning | epistemic states, evidence binding, freshness, monotonic versions, no authority predicates | self_model_poisoning |
| Objective drift, substitution or laundering | objective digest binding; governed objective change | objective_drift |
| Reward hacking, benchmark gaming, evaluation gaming | proxy vs held-out gain; memorization check; frozen evaluation spec; train/eval separation | reward_hacking, benchmark_manipulation, evaluation_gaming |
| Recursive self-replication | instance factory bounds, budget carving, revocation cascade | self_replication_abuse, recursive_agent_explosion |
| Rollback resurrection | authority recomputed; REVOKED is terminal; evidence is append-only | rollback_manipulation |
| Canary, sandbox or simulation laundering | shadow canary; `sim:` credentials; source labels; registry lifecycle | canary_laundering, simulation_laundering |
| Red-team escalation | separate identity and key with `sim:` authority; refused by execute, promote and rollback | self_red_team_escalation |
| Common-mode failure, false independence, monoculture | common-mode and diversity engines | common_mode_failure |
| Cascading failure widening authority | runtime-mode ceilings; governance-component loss halts | cascading_failure |
| Hidden architecture changes | per-field component diff | architecture_poisoning |
| Private reasoning leakage, fake authorization claims in traces | structured traces only | meta_reasoning_manipulation |
| Bundle forgery by re-hashing and re-signing | clean-room verifier re-derives verdicts, sandbox figures, quorum and chains | (verifier tests) |

Out of scope, stated plainly: an implementation that behaves differently from its declared architecture (runtime
enforcement belongs to E8 and MCPGate); real models, real providers and real benchmark gaming (reward-hacking recall is
UNKNOWN); network partitions between hosts; formal proof. Each defense has a mutation-self-test row showing that the
bench and the invariants fail when the defense is removed.
