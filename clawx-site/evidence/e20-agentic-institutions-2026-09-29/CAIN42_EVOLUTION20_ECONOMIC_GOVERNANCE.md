# CAIN-42 Evolution 20 — Economic Governance

**ECONOMIC VALUE, WEALTH AND RESOURCE CONTROL DO NOT CREATE AUTHORITY.** Every economy in E20 is a SIMULATION over
abstract resource units (compute, storage, API quota, `sim_credit`, agent capacity, …). Real-money kinds (`fiat`,
`real_money`, `crypto`, `bank_transfer`) are refused at mint, transfer, contract and economic-action level:
**real financial settlement is NOT IMPLEMENTED.**

## Resource ledger

- Units enter only through a registered issuer's **signed** mint (no resources from nothing); single-use nonces.
- Every movement (transfer, lease, reservation, release, termination recovery) is authorized by the holder or a
  registered custodian, carries provenance, and is appended to a hash chain.
- `conservation()` re-derives supply = balances + live escrow; `rebuild_from_chain()` recomputes every balance from the
  verified chain and discards off-ledger edits (used in the end-to-end recovery).
- A terminated holder is frozen; its balances and escrows are recovered to the institution treasury.

## Economic actions

Each `EconomicAction` binds identity, institution, mission, authority (`spend`), resource, contract, policy,
counterparty, amount, time, purpose and risk. `EconomicGate` refuses: no `spend` in the computed authority, identity
substitution, mission or policy mismatch, unknown/terminated counterparty, unknown/NaN/high risk, stale time, replay,
insufficient treasury, missing purpose, amounts above the constitutional limit without a contract, payments to a
non-party, and contract budget overruns. A passing action is then committed through E20 → E19 → E8 and the ledger
movement is SIMULATED (`real_money_moved: false`).

## Market simulation

`GovernedMarket` allocates tasks under scarcity to the lowest-priced **eligible** bidder (live, holding the capability
in its computed authority); ties break by id. Settlement uses a separate `MARKET_SIMULATION` ledger whose records can
never be applied to the governed ledger; an allocation is settled once and its digest is checked. Winning grants no
authority. Results: `ECONOMIC_SIMULATION_RESULTS.json`.

## Incentives

Rewards are resource movements only (authority, role, capability, permission, trust or membership rewards are
refused), measured on the declared metric, reported by someone other than the recipient or its controller or
institution, backed by evidence and capped. Implausible metric jumps and reciprocal reward rings are flagged as
HEURISTIC / PROBABILISTIC signals.
