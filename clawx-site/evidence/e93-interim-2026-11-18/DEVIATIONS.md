# Deviations from the pre-registration (f992c8bd9)

Every change made after the pre-registration commit is logged here, with its reason, before the seed-9301 run.

1. **library.t_argmax3 arity bug** (found on dev seed 9300): for the two-argument `probe` tool the
   template emitted a one-argument call, so that instantiation always failed type-checking. Fixed so that
   two-argument tools get n ∈ {1, 2, 3}. This makes arm G *stronger* (E92's probe_argmax template
   becomes usable). No strategy was added.
2. **lang.run**: a type error now returns a failed run instead of raising. It is a failure either way, never a pass.
3. **library.t_majority3 budget** (found on dev seed 9300): the first port re-read sources (no variables
   in this language), needing up to 5 calls against reconcile's budget of 4, so G could never use it
   (reconcile G 15/30 on dev seed). Replaced by the in-budget majority `ite(eq(r0,r1), r0, r2)`.
   This makes arm G *stronger*. Note: this is behaviourally the same as the program G2 found on the dev seed.
   The dev-seed results in `dev-seed-9300/` were produced before this fix and are kept as harness-debug output only.
