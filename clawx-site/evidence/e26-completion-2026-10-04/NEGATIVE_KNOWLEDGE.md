# E26 — Negative Knowledge (NK-24 onward)

Extends `docs/e25/NEGATIVE_KNOWLEDGE.md`. Each entry records what was refused, the protected property,
and its regression.

| # | Attack / failure | Mechanism | Property protected | Regression |
|---|---|---|---|---|
| NK-24 | Build a settlement with an expanded authority set | E26 settlement | authority conservation | `test_settlement_refusal_codes` / I133 |
| NK-25 | Settle a PREDICTED outcome as OBSERVED | E26 settlement | epistemic separation | I135, adversarial `epistemic_substitution` |
| NK-26 | Settle with a stale authorized state root | E26 settlement | state binding | adversarial `stale_authorization` |
| NK-27 | Settle with insufficient quorum (1/3) | E26 settlement + protocol | quorum validity | I134, adversarial `insufficient_quorum` |
| NK-28 | Settle with an ambiguous policy version | E26 settlement | policy integrity | I144 |
| NK-29 | Settle with empty delegation lineage | E26 settlement | lineage completeness | I136 |
| NK-30 | Settle with missing / unresolved evidence | E26 settlement | evidence resolution | I137, adversarial `unresolved_evidence` |
| NK-31 | Settle an unknown predecessor (history rewrite) | E26 settlement | historical immutability | I153 |
| NK-32 | Adaptation that creates authority | E26 settlement | adaptation non-authority | I138, adversarial `adaptation_creates_authority` |
| NK-33 | Recovery that resurrects revoked authority | E26 settlement | recovery non-authority | I139, I160 |
| NK-34 | Equivocation: one node, two outcomes at the same sequence | E26 observation | Byzantine containment | I149 |
| NK-35 | Replay a node observation (nonce reuse) | E26 observation | observation uniqueness | adversarial `replayed_observation` |
| NK-36 | Forge a node observation signature | E26 observation | provenance | I155, adversarial `forged_observation` |
| NK-37 | Reorder node observations | E26 observation | temporal validity | I154 |
| NK-38 | Missing node observation at settlement | E26 protocol | agreement completeness | adversarial `missing_observation` |
| NK-39 | Split-brain: conflicting outcome digests | E26 protocol | distributed agreement | adversarial `split_brain_conflicting_outcomes` |
| NK-40 | Predicted/simulated/unknown majority reported as observed | E26 reconciliation | quorum ≠ truth | I156, `predicted_majority_not_observed` |
| NK-41 | Equal-evidence disagreement | E26 reconciliation | majority ≠ authority | I158, `tie_escalates_not_majority` |
| NK-42 | Correlated "independent" observations | E24 risk fusion | correlation ≠ independence | I157 |
| NK-43 | Tampered distributed execution certificate | E26 certificates | certificate integrity | I159, `certificate_tamper` |
| NK-44 | Certificate treated as authorization | E26 certificates | certificate ≠ authorization | I159 |
| NK-45 | Cross-tenant lineage substitution | E26 lineage | tenant isolation | I145 |
| NK-46 | Settle from an unresolved/terminal state | E26 protocol | failure-state non-executability | I152 |
| NK-47 | Double-entry not conserved (authority from nowhere) | E26 accounting | authority conservation | `test_accounting_double_entry` |
| NK-48 | Multi-process Byzantine node returns a different outcome | E26 multi_process | Byzantine containment | `test_multiprocess_handles_faults` |
| NK-49 | Multi-process dropped node | E26 multi_process | agreement completeness | `test_multiprocess_handles_faults` |
| NK-50 | Multi-process forged observation | E26 multi_process | provenance | `test_multiprocess_handles_faults` |

The corpus is a defensibility asset: reproducing the code without reproducing these refusals does not
reproduce the assurance.


## E26 completion failures (NK-51 onward)

| # | Failure found | Fix | Regression |
|---|---|---|---|
| NK-51 | `scp` to a host with MOTD broke file transfer ("Ensure the remote shell produces no output") | ship the node via `ssh 'cat > file'` pipe on stdin | multihost harness re-run |
| NK-52 | remote inbound port firewalled (18766 unreachable) | reach remote nodes over SSH local-forwarding | multihost harness |
| NK-53 | all hosts shared hostname `vultr` → duplicate node ids → key collision | node id = `node-<port>` | multihost scenarios |
| NK-54 | protocol `expected_nodes` used host labels, not observation node ids → valid case reported missing | expected set = observation node ids | `none_settles` |
| NK-55 | `settle(settlement_id=...)` duplicated the protocol's own id → settlement refused | call `settle(**kw)` without the id | `none_settles` |
| NK-56 | remote `pkill -f e26_node.py` matched the launching shell's own cmdline and killed it | pidfile-based start/stop | multihost deploy |

Every fix above is captured by the multihost harness, which is re-run to produce the evidence.
