# CAIN-42 Evolution 10 — Collective Threat Model & Verification Guide

**Document:** `CAIN42_EVOLUTION10_THREAT_MODEL.md`
**Status:** 2026-09-28. Adversaries and faults are listed with what CAIN-42 guarantees and what it does not.
Where a control is absent the model says `OPEN` / `NOT_IMPLEMENTED`.

---

## 1. Assets

Collective identity and passport, membership and role assignments, authority/capability envelopes, contracts and
budgets, collective memory and epistemic state, collective trajectory, trust vector, provenance and evidence
roots, and the governance tokens that a collective's actions must carry.

## 2. Adversaries

| Adversary | Capability | CAIN-42 response | Status |
|---|---|---|---|
| Delegation launderer | Child widens capability/scope/budget/time | `DelegationChain.verify` monotonic checks | TESTED |
| Quorum manipulator | Fewer approvals than policy | `decide` takes `max(mode floor, policy)`; consensus never authorizes | TESTED |
| Sybil principal | 1 principal, 100 agents | `AgentMultiplicityRisk` counts independent principal+lineage+funding | TESTED (limits below) |
| Coordinated escalator | Individually-permitted actions combine | `CollectiveCombinationRiskEngine` HIGH_RISK/CRITICAL before commitment | TESTED |
| Memory poisoner | Inserts a fake authority claim | `CollectiveMemory` marks `CLAIMS_AUTHORITY`; `authority_from_memory` UNTRUSTED without a verified source event | TESTED |
| Budget splitter | Splits budgets across children | `BudgetLedger` per-kind conservation | TESTED |
| Circular/reciprocal approver | Mutual approval to manufacture authority | `CollectiveCollusionDetector` circular/reciprocal detection (CRITICAL) | TESTED |
| Impersonator / passport replacer | Reuses or swaps a passport | passport signature + `verify(expected=...)` mismatch | TESTED |
| State rollbacker | Reverts collective membership | state root changes on every membership transition | TESTED (detection) |
| Provenance forker | Two incompatible lineages | `detect_provenance_fork` classifies the fork | TESTED (classification) |
| Policy fragmenter | Shards capability to evade ceilings | derived authority is the envelope intersection | TESTED |
| Role escalator | Gives a role authority | `CollectiveRole` refuses any authority | TESTED |
| Tool/MCP poisoner | Replaces a tool or MCP server | BOM digest, trust status, revocation propagation | TESTED (composition) |
| Objective drifter | Slowly changes the collective's goal | `CollectiveTrajectory.objective_drift` + emergent detector | TESTED (heuristic) |
| Systemic blast-radius escalator | Widens downstream impact | `collective_blast_radius` thresholds → stronger approval | TESTED |
| Compromised signing key | Forges passports/tokens | Key custody out of scope of this library | **OPEN** |
| Byzantine node / partition | State divergence | Evolutions 3–8 (PBFT); not re-implemented here | referenced |

## 3. What CAIN-42 does NOT do here

- **Semantic certainty**: emergent-behaviour and collusion findings are HEURISTIC; they are never presented as
  proof.
- **A truly Sybil-proof identity**: independence is counted from principal, lineage and funding; a single
  principal that also fabricates distinct lineages and funding is not detected. Stated, not hidden.
- **Hardware attestation**: attestation is over software/configuration digests.
- **External rollback**: only the governed evidence/state layer has transaction guarantees.
- **Framework support**: no adapter is published, so none is described as supported.

## 4. Faults

Corrupted membership/passport, stale trust state, revoked member, corrupted memory, replayed authorization,
split-brain provenance, evidence-node loss. CAIN fails closed where governance state cannot be established;
cluster-level chaos is covered by the existing Byzantine suites and is not re-run here.

## 5. Verification guide

```
python3 -m pytest tests/test_cain42_e10_collective.py tests/test_cain42_e10_adversarial.py \
    tests/test_cain42_e10_end_to_end.py -q
bin/cain-agent collective audit
bin/cain-agent collective bench
python3 verify_e10.py clawx-site/evidence/e10-collective-governance-2026-09-28
# -> INTACT: manifest hashes, C1-C20, 20/20 attack bench, both signatures, module digests, schemas
```

Results are **PASS / FAIL / UNKNOWN / UNVERIFIED / REVOKED / STALE**, never collapsed; UNKNOWN is never turned
into PASS. The verifier proves the bundle is intact and self-consistent; it does not prove the collective
governance is sound. **No third party has reviewed it.** Evolution 10 is **TESTED**.
