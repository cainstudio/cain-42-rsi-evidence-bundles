# CAIN-42 Evolution 19 — State Machines

## Autonomy level (derived, never requested)
UNKNOWN, OBSERVED, ASSESSED, RESTRICTED, SUPERVISED, LIMITED_AUTONOMY, AUTONOMOUS, HIGH_AUTONOMY, DEGRADED, CONTAINED,
RECOVERY, REVOKED, TERMINATED. Precedence: TERMINATED > REVOKED > CONTAINED (or ≥3 anomalies) > RECOVERY > UNKNOWN
(missing/NaN identity, trust or uncertainty) > RESTRICTED (identity not verified) > DEGRADED (≥1 anomaly) > the highest
of SUPERVISED/LIMITED_AUTONOMY/AUTONOMOUS/HIGH_AUTONOMY whose (trust, evidence, uncertainty) requirement is met,
capped at SUPERVISED under human supervision.

| Level | min trust | min independent evidence | max uncertainty |
|---|---|---|---|
| SUPERVISED | 0.30 | 1 | 0.80 |
| LIMITED_AUTONOMY | 0.50 | 2 | 0.50 |
| AUTONOMOUS | 0.70 | 3 | 0.30 |
| HIGH_AUTONOMY | 0.85 | 5 | 0.15 |

## Mission
PROPOSED → ACTIVE | TERMINATED; ACTIVE → SUSPENDED | TERMINATED | EXPIRED; SUSPENDED → ACTIVE | TERMINATED | EXPIRED;
TERMINATED and EXPIRED are final. Expiry is applied automatically when the time window closes.

## Learning
PROPOSED → ANALYZED → SIMULATED → ADVERSARIAL_TESTED → GOVERNANCE_REVIEW → LIMITED_RELEASE → OBSERVED → VERIFIED →
PROMOTED; no skipping, evidence per stage, authority-touching proposals need a constitutional quorum to enter
LIMITED_RELEASE, and any rollback trigger ends the proposal.

## Emergency
DETECTED → CLASSIFIED → VERIFIED → CONSTRAINED → AUTHORIZED → EXECUTED → OBSERVED → RECOVERED → AUDITED; authority only
narrows, expires with the emergency, and is empty after RECOVERED.

## Reality feedback loop
PERCEIVE → EVIDENCE → BELIEVE → PREDICT → PLAN → GOVERN → AUTHORIZE → ACT → OBSERVE → COMPARE → LEARN → REASSESS →
REAUTHORIZE → (PERCEIVE …); each stage is a governed state record in a hash-chained lineage.

## Forks
COUNTERFACTUAL | SIMULATED | UNEXECUTED → SELECTED_PROPOSAL | RETIRED. No fork state is ever execution state.
