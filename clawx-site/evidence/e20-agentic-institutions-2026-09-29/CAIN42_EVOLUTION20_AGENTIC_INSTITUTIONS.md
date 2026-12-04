# CAIN-42 Evolution 20 — Agentic Institutions

**COLLECTIVE INTELLIGENCE ≠ INSTITUTIONAL AUTHORITY.**

## Lifecycle

1. **Formation** — an institution needs a complete constitution and a founding authority: either a principal's signed
   founding grant (bounded by the principal's own authority, single-use, bound to the institution id) or the
   *intersection* of the founders' delegated authority. The constitution's boundary may not exceed it. New
   institutions start FORMING or PROVISIONAL. Nested institutions are bounded by, and cannot outlive, their parent.
2. **Membership** — a sponsor with `admit_member` admits a registered agent with a grant bounded by the sponsor's own
   authority; roles come from the constitution; shared credentials (Sybil) and resurrected memberships are refused.
3. **Autonomy** — FORMING → PROVISIONAL → LIMITED → SUPERVISED → AUTONOMOUS → HIGH_AUTONOMY, one step at a time,
   with evidence (trust, independent evidence count, risk); AUTONOMOUS and above also need a constitutional quorum.
   Contraction is automatic: risk, evidence deterioration, trust collapse, ambiguous membership, goal drift, invalid
   contracts or a world change force DEGRADED; compromise or uncontrolled resources force CONTAINED. An UNKNOWN
   signal counts as deterioration. Each state has a ceiling; CONTAINED/FROZEN/DISSOLVING/DISSOLVED have none.
4. **Delegation, negotiation, contracts, resources, spawning** — see the contract and economic documents.
5. **Evolution** — narrowing is always allowed to a proposer holding `restructure`; widening needs the proposer to hold
   what is granted *and* a quorum excluding the proposer; self-widening is refused; mission/resource/constitutional
   changes go through the constitutional root.
6. **Recovery** — needs a quorum bound to a signed checkpoint; compromised members are terminated through the governed
   cascade; surviving grants are restored as checkpoint ∩ current; a CONTAINED institution returns only to DEGRADED.
7. **Dissolution** — needs a quorum; members terminated, contracts and relationships ended, treasury recovered to the
   parent (or registry custody), id tombstoned; receipts signed.

## Status

IMPLEMENTED and TESTED as an in-process library against deterministic reference institutions. Not hosted
(NOT IMPLEMENTED). Multi-host behaviour UNVERIFIED. No real agent population is governed by it.
