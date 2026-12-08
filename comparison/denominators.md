# Denominators

See `../UNIT_OF_COMPARISON.md` for the rationale. Here are the working numbers.

## Unit of comparison

A **record** (`unit_type` in `objects.jsonl`). Not an assignment, not a cluster.

## Three levels of the blind set

| Level | n | What it means |
|---|---:|---|
| **Blind set, total** | **389** | `blind_eligible = true` (erdos only) |
| **Comparable by definition** | **369** | 389 − 20 `EXCLUDED_1B` |
| **Verdict denominator** | **200** | 137 RESOLVED + 37 UNRESOLVED + 26 NOT_A_WORK |
| **Stratum outside the denominator** | **169** | `NO_REFERENCE` (no literature in the column) |

`EXCLUDED_1B` is **non-comparable**: the class is determined by our own processing
history ("accounted for in phase 1B"), and a colleague cannot reproduce it. It stays as a
label in the set but does not enter the agreement statistics.

`NO_REFERENCE` is outside the denominator: the bibliographic column of the record holds
nothing, so there is nothing to compare. Counts are published, the share is not computed.

## Two strata, outside the agreement statistics

| Stratum | n | Why outside agreement |
|---|---:|---|
| `lefttosolve-audit` | 505 | our verdict is **literally equal** to the platform declaration (`/api/solved.outcome`); there is no independent judgement |
| `math-openai-audit` | 1154 | `class` is **unambiguously derivable** from `in_bibliography` + `target_type` of the public file |

These strata give a check of format, coverage and rule reproducibility, but **not** an
independent confirmation: the colleague reads the same field.

## Levels that are never mixed

| Level | Published | Why |
|---|---|---|
| assignment | **no** | the sum ≠ the number of records; multi-label |
| record | **yes** | the unit of comparison |
| cluster | only for effective-n | a measure of independence, not of agreement |

## Outcome identifier normalisation rule

Deterministic, string-based, without an LLM:

1. cut everything from the first `.variants.` (inclusive) to the end;
2. repeatedly cut trailing `.R<n>` and `.H<n>` while the string keeps changing.

The result is `cluster_id`. Any person applies it identically.
