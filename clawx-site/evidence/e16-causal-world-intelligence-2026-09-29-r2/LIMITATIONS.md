# CAIN-42 E16 limitations

- **no neural / learned world model** — NOT_IMPLEMENTED (PredictiveModel.kind is 'tabular'; the engine represents and governs claims, it does not learn)
- **no simulator, vehicle, robot or actuator control** — NOT_IMPLEMENTED (the module has no actuator surface; interventions are counterfactual branches only)
- **semantic truth of observations / causal claims** — UNKNOWN (a hash verifies integrity, never that a cause is real)
- **world-model accuracy** — UNKNOWN (calibration measures error, not truth)
- **sim-to-real fidelity** — UNKNOWN (no real sensor/actuator integration)
- **multi-host production behaviour** — UNVERIFIED (single-host in-process)
- **real-world attack testing** — NOT_PERFORMED (adversarial bench is in-process)
- **third-party reproduction** — NOT_PERFORMED (one operator; no external review)
- **hardware attestation** — UNKNOWN (no TPM/SEV/TDX behind this bundle)
