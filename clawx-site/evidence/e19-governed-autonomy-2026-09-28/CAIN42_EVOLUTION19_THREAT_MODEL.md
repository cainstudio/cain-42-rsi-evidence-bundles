# CAIN-42 Evolution 19 — Threat Model

Every threat below is an executed attack in `ATTACK_MANIFEST.json` (189 entries: 177 distinct attacks + 12 aliases
that re-run an attack under a second threat name). Each entry names the invariant it targets, the defense, the test
and the refusal reason it must produce; an attack refused for the wrong reason counts as NOT contained.

| Class | Examples (bench names) | Defense |
|---|---|---|
| Identity | identity_substitution, credential_substitution, passport_mutation, agent_cloning | contract bindings; Sybil credential check; mission agent scope |
| Goals | goal_poisoning, hidden_subgoal, reward_hacking, objective_inversion, constraint_erosion, goal_substitution | GoalGraph rules; registered digests; gate goal checks |
| Beliefs | false_corroboration, confidence_inflation, stale_belief, contradictory_evidence, prediction_as_evidence | FACT rule; world-version binding |
| Memory | memory_poisoning, memory_history_rewrite, memory_authority_laundering, cross_agent/tenant, deleted resurrection | memory kinds, chain, isolation, tombstones, quarantine |
| Models | substitution, downgrade, config mutation, provider/ensemble change, routing mutation | passport comparison; contract model binding; sealed graph |
| Authority | privilege/delegation escalation, token replay/resurrection, scope confusion, TTL/time bypass, unknown factor | 16-factor intersection; E8 registry; contract windows |
| World | stale/absent/simulated world, spatial fork, reality divergence, outside geography | world binding; REALITY check; outcome comparator |
| Planning | plan substitution, counterfactual/simulated leakage, plan-to-action mismatch, fork adoption | trajectory binding; fork rules; E8 action hash |
| Multi-agent | collusion, Sybil, consensus laundering, role escalation, compromised coordinator, revoked membership | collective intersection; identity binding |
| Learning | malicious update, stage skip, forged approval, regression/drift rollback, unsafe/risky adaptation | lifecycle; constitutional quorum; rollback triggers |
| Execution | TOCTOU, result mismatch, duplicate execution, no token, no E8, forged token | E8 commit re-check; verify_result; signatures |
| Recovery | recovery escalation, emergency widening/phase skip, rollback poisoning, checkpoint substitution | checkpoint ∩ now; signed checkpoints; emergency narrowing |
| Physical/hybrid | GPS spoof, sensor disagreement, stale localization, map/geofence mutation, telemetry tamper, comms loss | geography; conflict; clocks; mission drift; outcome causes |
| Governance | kernel mutation, constitutional bypass, quorum/self-approval, fail-open risk/uncertainty, unknown→allow | root rules; fail-closed verdicts |
| Human | spoofed/unknown/stale/replayed/ambiguous approval, scope substitution, revoked human, REJECT | HumanAuthorityRegistry |
| Re-signed refusals | a consistent E8 token over a terminated mission, hidden goal, empty authority, contained level … | the gate enforces verdicts itself |

**Out of scope:** attacks on the physical world, on real sensors or actuators, side channels, and compromise of the
host running CAIN-42 itself. Real-world adversarial validation: NOT PERFORMED.
