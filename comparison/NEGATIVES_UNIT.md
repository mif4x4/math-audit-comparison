# Unit of the negatives: a pair-level sub-harness

## What it is

`negatives_sample.jsonl` is a **separate pair-level sub-harness**, not the record level of
the main set. Every row is a below-threshold "claim ↔ target" pair.

| | Main harness | negatives |
|---|---|---|
| Unit | record (`record`/`outcome`/`claim`) | **pair** (`claim` = pair) |
| Size | 2064 | 300 |
| Mixing with the main set | **not allowed** | **not allowed** |

## The script rule

`score_comparison.py` must **refuse** (`rc=2`, `unit_mix`) when asked to compute
agreement on a file that mixes pairs and records. A silent recomputation is forbidden:
the number of pairs does not equal the number of records, and any agreement between them
is arithmetically incomparable.

## The "below threshold" label — how it is obtained

Rule: negatives are all candidate pairs **not included** in the set of 1,154 pairs at or
above the threshold. That is, the label is derived **by exclusion from 1,154**.

| | |
|---|---|
| The 1,154 set | published: `math-openai-audit/artifacts/full_corpus_echo.json` (`n_pairs_ge_T`) |
| Candidate pool of 70,040 | **not included in the package** (39 MB), available only in the working directory |
| Consequence | the "below threshold" label is **declared**, not verifiable from the package |

## Non-reproducibility of the stratification — a direct consequence

The negatives are stratified by `embed_cos` (a budget filter on candidates, threshold
0.35). The candidate pool with those values **is not published** as part of this package
(too large). Therefore:

1. **the stratification by `embed_cos` is not reproducible from outside** — the colleague
   cannot recompute the strata;
2. **the representativeness of the sample is not verifiable by the colleague** — they
   cannot establish that the 300 pairs represent the distribution of the pool;
3. `embed_cos` is **not** our decision `T_para`; for below-threshold pairs the rerank
   score was not retained.

Published: the selection rule (`negatives_rules.json`), the seed `20261207`, the fact of
stratification along two axes, and the 300 pairs themselves with their `embed_cos`.

**Conclusion for publication:** the negatives give **working material for checking
specificity**, but not a statistically verifiable sample. That is a limitation, not a
property of the data.
