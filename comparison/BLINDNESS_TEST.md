# Blindness test

**Criterion.** An object is blind if there **exists no** deterministic function of the
**publicly available** fields of the source that yields our verdict. That we stripped a
field from our own copy does not restore blindness: the question is about the source, not
the copy.

**All 2064 objects were tested**, not only those touched by the edit.

---

## Result: 389 blind out of 2064

| Source | Total | Blind | NOT blind (source field) | Open by design |
|---|---:|---:|---:|---:|
| `erdos-census-audit` | 405 | **389** | 0 | **16** |
| `lefttosolve-audit` | 505 | 0 | **505** | 0 |
| `math-openai-audit` | 1154 | 0 | **1154** | 0 |
| **total** | **2064** | **389** | **1659** | **16** |

Row and column checks: `389 + 0 + 0 = 389`; `0 + 505 + 1154 = 1659`; `16 + 0 + 0 = 16`;
`405 + 505 + 1154 = 2064`; `389 + 1659 + 16 = 2064`.

---

## Why 1659 objects are not blind

### `lefttosolve-audit` (505) — source field, the answer is public

Our verdict is **literally equal** to the `outcome` field of the public `/api/solved`:
`step` → `STEP`, everything else → upper case. Checked on all 505:
**0 discrepancies**.

A colleague makes one HTTP request and obtains our verdict. Removing `declared_kind` from
the payload **does not restore blindness** — this is category **(b) source field**.

### `math-openai-audit` (1154) — source field, the answer is public

`class` is **unambiguously derivable** from two public fields of the same file:

| `in_bibliography` | `target_type` | `class` | n |
|---|---|---|---:|
| `True` | `publication` | `ECHO` | 578 |
| `False` | `publication` | `INDEPENDENT` | 508 |
| `None` | `mathlib` | `FORMAL_LIBRARY` | 68 |

Ambiguous combinations: **0**. `class` is a deterministic function of public fields, not
our independent judgement. Category **(b) source field**.

### `erdos-census-audit` (405) — our annotation, blindness holds

`status` (`RESOLVED` / `UNRESOLVED` / `NOT_A_WORK` / `NO_REFERENCE` / `EXCLUDED_1B`) is
the result of our segment adjudication (14/44/13 = 71 segments, manual work). The census
wiki has **no such field**: the site shows the problem text and the bibliographic column,
but not our verdict. A colleague must go to zbMATH/Crossref themselves and decide.
Category **(a) our annotation** — removing `seg_status` preserves blindness.

---

## Classification of the edit

The brief names 212 removals. In fact **717 payloads** were changed:

| Category | What was removed | payloads | Source |
|---|---|---:|---|
| **(a) our annotation** | `seg_status` in the segments section | **212** | erdos |
| **(b) source field** | `declared_kind` | **505** | lefttosolve |
| **total** | | **717** | |

**212** equals the number of census records **carrying at least one segment**. The other
193 erdos payloads had no segments section and were not changed.

---

## What this means

| | |
|---|---|
| Set for publication | **2064** (the whole harness) |
| Set for **blind** statistics | **389** |
| Excluded from blind statistics | **1675** = 1,659 source-derived + 16 open-by-design |

On the 505 + 1154 objects our agreement with a colleague measures **the independence of
their instrument from a public field**, not independence of judgement.

**This is not a defect that can be papered over.** The three families of objects have
different natures: for erdos the verdict is our work; for the other two it is a repackaging
of a public field. They cannot be mixed into a single metric, and the harness now does not
do so.

### What the non-blind part gives

On the 1675 objects a colleague can check:

1. **format match and coverage** — whether their pipeline runs on the same objects;
2. **rule reproducibility** — whether they obtain the same `class` from
   `in_bibliography` / `target_type` (a check of reading the source, not of auditing);
3. **their own discrepancies** with the public field — where their instrument says
   something other than the source. That is **a result in itself**.

But one may not claim "our agreement = independent confirmation" on these objects.
