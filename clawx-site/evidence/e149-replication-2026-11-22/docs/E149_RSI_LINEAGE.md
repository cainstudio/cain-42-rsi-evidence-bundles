# E149 RSI Lineage

CAIN-42 · FIRME AI CORPORATION · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Chronology is not ancestry. Two separate codebases carry CAIN's RSI experiments, and only some evolutions
produced an object that a later evolution actually inherits.

## Actual source-parent relations

| Object | Codebase | Source parent | Produced by | Status |
|---|---|---|---|---|
| G132 → G135 → G136 → G137 | self-written integer-DSL program library (`cain/cain2027/e129…e137`) | each from the previous library engine | library compression / branching | E135 POSITIVE_BOUNDED; E136, E137 PARTIAL |
| E145 G0 | active-identification agent (`unified/e145`), **new codebase, no ancestry from G137** | — (new baseline) | written by the team | baseline |
| G147-G0 | same agent | bit-for-bit identical to E145/E146 G0 | — | frozen parent of E148 and E149 |
| E145/E146/E147 promoted candidates | same agent | G0 | E145/E146/E147 proposers | none survived (E145 −0.029; E146 1/96 false positive; E147 1/128, p 0.175) |
| **G148-AUTONOMOUS-01** | same agent; config only (`cb6571bf…`) | **G147-G0** (`0659a610…`) | E148 diagnostic proposer, dev tasks only, seed 14802026 | E148 INCONCLUSIVE / NOT_PROMOTED (replication G11 FAIL) |
| E149 | no new candidate | — | — | replication + mechanism study of G148 vs G147 |

## What changed between G147-G0 and G148-AUTONOMOUS-01

`noise_mode fixed → tempered` (likelihood tempering with `eta 0.606245`), `stop 0.95 → 0.967591`,
`eps 0.05 → 0.075056`, `w_ig 1.0 → 1.082909`; `eb_prior`, `repeat_k`, `voi_scale` changed but are inert under
`tempered` + `uniform`. No agent source changed. Diff: `artifacts/e148/source_diffs/g147_to_g148_config.diff`.

## Is this recursive?

Not yet. G148 is one generation from G147; no evolution has used an improved proposer to produce a further
verified improvement. The E135-line library RSI (self-written macros reused by the next generation) is the only
compounding loop CAIN has published, and it lives in a different codebase. Track B (E150) is where a recursive
claim for the active-identification line would have to be earned.
