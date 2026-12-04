# RTR-2 — distillation does not recover a bounded library

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Headline.** RTR-4 capacity law: 16 0.005 -> 32 0.026 -> 64 0.118 -> 128 0.224 -> 256 0.567 -> 256 0.567 -> unbounded 0.567; Spearman(log2 cap) 0.886; end-to-end delta +0.562.

**Scale.** 1,680 generation-experiments, 215,040 sealed task evaluations, 48 paired worlds, 0 model calls.

**Question.** Is the multi-generation wall in the search or in what a bounded memory keeps?

**Answer.** Capacity is the independent variable and capability rises monotonically with it. The same mining policy that reaches 0.036 at 64 items reaches 0.750 unbounded over eight generations. Selection was already ruled out (RTR-1/2/3); RTR-4 shows the lever is storage itself. This is a constructed-substrate scaling law, not a claim of general intelligence.
