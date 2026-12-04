# E21 — Byzantine Autonomous Economic Coordination (core report)

**Status: PILOT.** In-process library; not bound to the hosted gateway or MCPGate; no real financial
settlement. Distinct from the repository's earlier `cain/e21` lineage (governed state intelligence);
tests use the `e21c` suffix.

## What this implements

A governed economic coordination core in `cain/goveconomy/`:

- **Objects**: EconomicIntent (a request, not authority), signed EconomicOffer, EconomicContract with
  obligations, ResourceCommitment (expiring), signed performance Observations, DisputeClaim, settlement
  request/decision.
- **Provider trust** (`selection.ProviderTrust`): evidence-derived, multi-dimensional; it can influence
  soft ranking but **never** a hard constraint or authority.
- **BidIntegrityEngine** (`selection.bid_integrity`): detects duplicate (Sybil) provider keys, fake/
  unverified capability, unknown/expired/unauthorized offers, and colluding (correlated) providers.
- **GovernedProviderSelector**: hard constraints (capability verified, quality floor, risk tolerance,
  budget, evidence present, epoch, offer signature/expiry, revocation) then a deterministic soft rule
  (min price → min risk → max trust → provider id). Cheap+risky, cheap+low-quality and cheap+fake are
  rejected before ranking.
- **PerformanceVerificationFabric** (`performance.py`): merges correlated evidence sources into one
  independence group and requires an independence-aware quorum per obligation. Single-source or
  correlated-only evidence is `UNRESOLVED`, never `APPROVED`.
- **GovernedSettlementEngine** (`settlement.py`): settlement requires authority **and** an APPROVED
  performance quorum; irreversible/large settlement above policy threshold requires elevated authority
  (`HOLD` otherwise). Reversal is governed and references the prior decision.
- **EconomicGovernanceProof**: binds intent → selection → contract → commitment → performance →
  settlement; `grants_authority: false`.
- **Dispute/appeal**: append-only; never erases the original.

## Evidence

| Check | Result | Artifact |
|---|---|---|
| E21 tests | **39 passed** | `tests/test_cain42_e21c_economy.py` |
| Invariants E1–E30 | **30/30 hold** | `E21_INVARIANTS.json` |
| Attack lab | **18/18 contained** | `E21_ATTACKS.json` |
| Clean-room verifier (zero CAIN imports) | **VALID (27 checks)**; rejects contract/observation tamper and settlement-without-authority | `exchange_bundle.json` |

Reproduce: `python3 scripts/goveconomy/build_e21_bundle.py`
Clean room: `python3 verification/goveconomy/cleanroom/verify_e21.py artifacts/goveconomy/.../exchange_bundle.json`

## Honest limits

No real payment/settlement rails · no marketplace, no negotiation protocol beyond governed selection ·
no federation (E10) integration · no autonomous procurement pipeline · no large-scale simulation ·
clean room is same-project, not third-party · invariants are TESTED, not formally verified.
