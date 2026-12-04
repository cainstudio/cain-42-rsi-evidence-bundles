# RTR-2 — distillation does not recover a bounded library

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Headline.** RTR-5 breadth law at capacity 512: width 16 0.532 -> 32 0.577 -> 64 0.616 -> 128 0.346; end-to-end -0.187; Spearman -0.563.

**Scale.** 1,000 generation-experiments, 128,000 sealed task evaluations, 40 paired worlds, 0 model calls.

**Question.** Is the multi-generation wall in the search or in what a bounded memory keeps?

**Answer.** At a capacity above RTR-4's saturation point, generator breadth is the lever: a wider bridge search raises sealed capability monotonically. The two results together give a two-factor law: capability is bounded by storage while storage is scarce, and by generator breadth once storage is sufficient. Neither factor substitutes for the other.
