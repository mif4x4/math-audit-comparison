# Comparison rules

**The rule was fixed before any colleague's verdicts were received.** Its sha256 is
published in `comparison_protocol.sha256` together with `our_verdicts.sha256`. The protocol
may not be changed after invitations are sent: that would turn comparison into fitting.

---

## 1. What is compared

One object (`object_id` from `objects.jsonl`) → one verdict of ours → one verdict of theirs.
The unit is a **record** (`denominators.md`).

## 2. Three situations that must not be mixed

| Situation | Condition | Where it goes |
|---|---|---|
| **(a) both gave a verdict** | `refusal=false` on both sides | agreement matrix + accuracy |
| **(b) we refused, they gave one** | our `refusal=true`, theirs `false` | a separate row "our refusal / their verdict" |
| **(c) they refused, we gave one** | ours `false`, theirs `true` | a separate row, symmetrically |
| **(d) both refused** | both `true` | agreement on refusal, separately from (a) |

**Why (b) and (c) are not a disagreement of instruments.** Instruments have different
permitted outputs. If our instrument can say "I do not know" and theirs cannot, then on an
object where we refused their answer does not refute ours — it answers a different question.
Counting that as disagreement would punish honesty.

**A rule against an unfair advantage.** Accuracy is computed only over (a). An instrument
that never refuses is assessed on a larger set of objects, but that shows up in coverage
rather than turning into a bonus to accuracy. Coverage and accuracy are printed **separately**
and never collapsed into one number.

## 3. Mapping of classes

### 3.1 By default — our table

| Our class | What a foreign instrument must observe to record an equivalent |
|---|---|
| `ECHO` | the target is cited in the manuscript bibliography |
| `INDEPENDENT` | the target exists but is not cited |
| `FORMAL_LIBRARY` | the target is a library declaration, the DOI question does not apply |
| `RESOLVED` | an external identifier of the work was found |
| `UNRESOLVED` | the work was not found on a meaningful query (**refusal**) |
| `NOT_A_WORK` | the string is not a publication (a thanks entry, a handle) |
| `NO_REFERENCE` | the bibliographic column is empty |
| `KNOWN` / `OPEN` / `PENDING` / `MISSTATED` / `WARMUP` | the declared outcome type |
| `STEP` (`reduction`) | the identifier carries a step suffix |
| `PROVED` | the definition matched the reference values on execution |

### 3.2 Alternative — the colleague's own mapping

A colleague is not obliged to accept our taxonomy. They send a file:

```json
{"their_class": "our_equivalent", "...":  "..."}
```

The script computes agreement **by their mapping** and marks the result
`mapping=caller_supplied`, so that it is visible this is not our correspondence.

Classes without a counterpart in the mapping fall into the `UNMAPPED` row of the matrix —
they are neither dropped nor silently equated with disagreement.

### 3.3 Verdict layers

`verdict_layer` ∈ `structural | semantic | bibliographic | execution`. Comparing verdicts of
different layers is meaningless: `structural` is about form, `semantic` about meaning. If
the layers do not match on the majority of objects, the script warns.

## 4. Scores: order only, not absolute values

Absolute scores between different instruments are not compared: the scales differ, and
"0.87 for us = 0.87 for them" is not a fact but a coincidence of how the number was written.

What is compared:

1. **Spearman ρ** over common objects (monotonicity, not values);
2. **top-k agreement** — the share of overlap at k = 10, 50, 100 by the rank of our score;
3. **ROC area** — only if the colleague has a binary truth independent of both instruments.
   Without it ROC is not computed, and the script says so.

If scores are absent on one side, the script prints `score_comparison: unavailable` and
continues with the agreement matrix. The absence of scores is not an error but a weaker
comparison, and it is called that.

## 5. Three mandatory numbers side by side

Always printed together, whatever the object:

| Number | What it shows |
|---|---|
| `concordance` | the share of agreement on (a) |
| `constant_baseline_pct` | the share a classifier always answering the most frequent class would give |
| `discriminative_power` | `concordance − constant_baseline`, normalised |

**Why.** On the census object our own agreement of 62.5% is exactly equal to the constant
baseline, and `discriminative_power = 0` (`known_limits.md` §5.1). If only `concordance` were
printed, the number 62.5% would read as "the instrument works at 62%". Printing all three
makes the comparison with the constant visible automatically.

**Script refusal.** If a comparison of the census verdict layer is requested and printing of
`constant_baseline_pct` is not requested, the script **refuses** rather than printing
agreement.

## 6. Cohen's kappa — with a mandatory caveat

`kappa`, `Pe` (observed agreement) and `Pc` (expected by marginals) are printed, plus a
warning: under a strong class imbalance kappa can be low while accuracy is high (the kappa
paradox). Kappa is therefore published next to accuracy, not instead of it.

## 7. Breakdown by clusters

For each `cluster_id` the script prints: `nominal_n`, `effective_n`, `top_share`. Groups that
fail the effective-n rule are marked `suppressed: true` — counts present, percentages absent.

## 8. What is forbidden

1. Changing this protocol after colleague verdicts are received.
2. Comparing at the level of assignments (the sum does not equal the number of objects).
3. Printing `concordance` without `constant_baseline_pct` on the census layer.
4. Counting our refusal as an error of a foreign instrument.
5. Comparing absolute scores.
