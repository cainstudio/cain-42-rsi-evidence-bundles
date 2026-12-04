# E116 Memory Report

- Records carry world, rule, support hash, source, validation and order.
- Serialization/reload retained **0.989** on a second sealed set.
- Poisoned rule used: **False**; rejected: **True**.
- Within-world memory improves ambiguous families; no cross-world leakage is observed because keys are worlds.
- Original support evidence is kept; an unverified rule cannot overwrite a validated one.
