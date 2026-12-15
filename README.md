Comparison Harness for Automatic Audits of AI-Generated Mathematics — Codity framework v1.0.0. English documentation, canonical version.

**Frozen:** 2026-12-07 · **Framework:** Codity v1.0.0, DOI [10.5281/zenodo.23681953](https://doi.org/10.5281/zenodo.23681953)

**Paper:** ref. 27, *Comparing Automatic Audits of AI-Generated Mathematics* — DOI [10.5281/zenodo.25220776](https://doi.org/10.5281/zenodo.25220776)

**License:** code Apache-2.0 (`LICENSE`); data and derived artifacts under `LICENSE-DATA` (CC BY 4.0 for our annotations; third-party source terms apply).

**Status:** blind-eligible subset 389 objects (erdos only); 163 non-refusal records form
the protocol verdict denominator against an 84.05% constant baseline (137/163); the
68.5% modal share of the 200-label set is a distribution statistic, not an accuracy gate.

---

# Comparison harness

A package for running **your own** automatic audit over the same objects and
comparing the result numerically with ours.

## Denominators and baseline — read before any run

Two shares are reported and must not be conflated: the **census label modal share**
(a distribution statistic over all 200 labels, including 37 `UNRESOLVED` refusals)
and the **protocol constant baseline** on non-refusal records only.

| Set | Share | Denominator | What it is |
|---|---:|---|---|
| Full census | **145 / 212 = 68.4%** | all records carrying literature (212) | label modal share |
| Blind label set | **137 / 200 = 68.5%** | 200 blind labels (137 RESOLVED + 37 UNRESOLVED + 26 NOT_A_WORK) | label modal share, **not** an accuracy gate |
| Protocol verdict baseline | **137 / 163 = 84.05%** | 163 non-refusal blind records (137 RESOLVED + 26 NOT_A_WORK) | the constant-baseline gate |

**Why the numbers differ.** 16 objects that overlapped `demo_slice_50` were removed
from the blind set; a further 20 `EXCLUDED_1B` are marked non-comparable, and 169
`NO_REFERENCE` sit outside the denominator. That leaves 200 labelled records, of
which 163 carry a non-refusal verdict.

### protocol_constant_baseline = 84.05%

| | |
|---|---|
| Most frequent non-refusal class | `RESOLVED` (137 of 163) |
| **Constant classifier** | **0.8405 (84.05%)** |
| What that means | an instrument always answering `RESOLVED` agrees with us 84.05% of the time on the 163 non-refusal records |

**Agreement ≤ 84.05% on the non-refusal intersection is NOT interpreted as the
instrument working.** That is the level of the constant. It is printed in this README
before any run, in `--validate-only` and in the full script output — always, next to
`concordance`.

**Discriminative power** = `concordance − 0.8405`. To claim that an instrument
separates classes it must be **above** 84.05%, not merely "high".

### What does not enter the agreement statistics

| Stratum | n | Why |
|---|---:|---|
| blind-eligible set | **389** | erdos only |
| of which comparable | **369** | − 20 `EXCLUDED_1B` |
| blind label set | **200** | RESOLVED + UNRESOLVED + NOT_A_WORK — includes refusals |
| protocol verdict denominator | **163** | 200 − 37 `UNRESOLVED` refusals |
| `NO_REFERENCE` | 169 | outside the denominator |
| `lefttosolve` | 505 | verdict = platform declaration |
| `math-openai` | 1154 | `class` = a function of public fields |

## Two phases — read before running

Our verdicts are **sealed** until you send yours. This guards against fitting: if you
could see our answers, the comparison would no longer be blind.

| Phase | What you have | What to run | What you get |
|---|---|---|---|
| **1. Before unseal** | `objects.jsonl`, `payloads/`, `negatives`, `controls/`, `demo_slice_50.jsonl`, **`our_verdicts.sha256`** (hashes only) | `--validate-only` | format check of your file, coverage, distribution of your classes |
| **2. After unseal** | the same + **`our_verdicts.jsonl`** (revealed) | a normal run | agreement matrix, accuracy, kappa, concordance + baseline + discriminative_power, Spearman, top-k, effective-n |

### Phase 1: validate your own file

```bash
python score_comparison.py \
    --theirs  your_verdicts.jsonl \
    --objects objects.jsonl \
    --validate-only
```

Prints: record count, duplicates, `object_id` outside the harness, records without a
class, `unit_type` mismatches, harness coverage, distribution of your classes.
**Agreement is not computed** — our verdicts are not revealed yet.

### Phase 2: comparison (after we reveal the verdicts)

```bash
python score_comparison.py \
    --ours    our_verdicts.jsonl \
    --theirs  your_verdicts.jsonl \
    --objects objects.jsonl
```

## Format of your file

```json
{"object_id": "...", "verdict": "...", "verdict_layer": "structural|semantic|bibliographic|execution",
 "score": 0.87, "refusal": false, "refusal_code": null,
 "instrument_version": "my-tool-v1", "caveats": []}
```

Required: `object_id`, `verdict`, `refusal`. `score` is needed for Spearman and top-k;
without it the script reports that ROC and ranking cannot be computed and continues
with the agreement matrix.

## What is here

| File | What it is |
|---|---|
| `objects.jsonl` | objects of comparison, with `payload_sha256` |
| `payloads/` | the material of an object, within the source licence |
| `our_verdicts.sha256` | per-line hashes of our verdicts (SEALED) |
| `sealed/` | the verdicts themselves, revealed after unseal |
| `demo_slice_50.jsonl` | 50 objects with verdicts for an end-to-end run |
| `negatives_sample.jsonl` + `NEGATIVES_UNIT.md` | 300 below-threshold pairs, pair-level sub-harness |
| `verdict_definitions.md` | class definitions in terms of the object |
| `denominators.md` | unit of comparison and denominators |
| `comparison_protocol.md` + `.sha256` | comparison rules |
| `score_comparison.py` | the script (offline, stdlib) |
| `controls/` | controls reproducible without our instrument |
| `known_limits.md` | what we are obliged to warn about |
| `EFFECTIVE_N_RULE.md` | the effective-n rule and the ban on percentages for excluded groups |
| `N4_AREA_COUNTS.md` | cross-check of 50 / 44 / 29 / 25 |
| `class_histogram.json` | counts by class |
| `excluded/` | marker for excluded objects |

## Three refusals built into the script

1. **`level_mismatch`** — your `unit_type` does not match ours.
2. **`unit_mix`** — your file mixes units (pairs and records). Agreement is not computed.
3. **census layer without baseline** — if a comparison of the census verdict layer is
   requested with `constant_baseline_pct` printing suppressed, the script refuses.

All three return `rc=2`, never a silent recomputation.

## Demonstration slice

`demo_slice_50.jsonl` — 50 objects with our verdicts, so that you can run the pipeline
end to end **before** unseal. This is a **calibration** set: it is **excluded** from the
blind statistics and does not replace a full run.

## Before comparing, read `known_limits.md`

Five points that change the interpretation: the census layer does not separate classes;
the executive layer — the caveat is narrowed to the version gap; temporal skew; oracle
coverage gaps; what we did not measure.

## Licences

| Source | What you may do | What you may not |
|---|---|---|
| math-openai (Apache-2.0) | quote a fragment | redistribute the corpus whole |
| erdos-census | number, verdict, link | the problem text |
| lefttosolve | id, declared type, PR link | the problem text |

## Author / Contact

**mif4x4** — horizondevel@gmail.com · https://github.com/mif4x4
