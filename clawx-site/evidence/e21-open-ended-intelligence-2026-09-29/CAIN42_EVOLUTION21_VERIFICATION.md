# CAIN-42 Evolution 21 — Verification

| What | Where | How |
|---|---|---|
| ≥150 D-invariants (D1–D100 constitutional set + extensions) | `INVARIANTS.json` | executed against the real fabric |
| ≥250 distinct adversarial scenarios | `ATTACK_MANIFEST.json` | each asserts a specific refusal; aliases reported, never counted distinct |
| research demonstration (17 stages) | `DISCOVERY_RESULTS.json` | deterministic; replayed twice in D96 |
| self-evolution demonstration | `SELF_EVOLUTION_RESULTS.json` | |
| mutation self-test | `MUTATION_RESULTS.json` | 7 defenses removed one at a time; the bench and invariants must drop for each |
| tamper test | `TAMPER_RESULTS.json` | 16 mutations on copies of the finished bundle, 15 of them re-hashed and re-signed with a fresh key; the untouched copy must verify INTACT first (control) |
| clean-room verifier | `verify_e21.py.txt`, `CLEAN_ROOM_VERIFIER.json` | ≥125 checks; stdlib + `cryptography`; imports nothing from CAIN |
| scale | `SCALE_RESULTS.json` | **SIMULATION**: up to 100,000 virtual agents and 100,000 simulated hypotheses on one host |
| performance | `PERFORMANCE.json` | p50/p95/p99/throughput, CPU model, Python, RSS, dataset size; single process |

The verifier independently re-derives the following: charter digest and quorum; research authority (charter ∩ role)
and its disjointness from execution authority; every evidence digest and producer signature; class labels and
environment kinds; replication independence; per-hypothesis confidence, groups and quality; the discovery digest,
lifecycle and lineage chain; experiment approval signature and scope; reviewer and adversary independence; knowledge
versions; the capability promotion signature, scope-as-intersection and a quorum excluding researchers; the E21 and
E20 execution digests; the refusals; the loophole disclosure; the invalidation cascade; the memory chain; causal,
counterfactual, information-gain, regression, competition, benchmark and novelty records.

## Status vocabulary

* **IMPLEMENTED / TESTED:** the fabric, bench, invariants, demonstrations and verifier.
* **SIMULATED:** scale runs and research bounties.
* **UNKNOWN:** scientific truth of any hypothesis; collusion off-system; recall of the structural audits.
* **UNVERIFIED:** multi-host behaviour; novelty beyond the supplied corpus; the build key is ephemeral.
* **NOT IMPLEMENTED:** a hosted E21 service; a real laboratory or scientific model; real money.
* **NOT PERFORMED:** third-party review; real-world adversarial validation.

E21 is COMPLETE only when every completion gate holds, including the full regression and the public-truth audit. The
bundle's own status field is gated. The full-regression result is recorded in the changelog.
