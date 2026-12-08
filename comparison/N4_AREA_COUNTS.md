# N4. Cross-check of 50 / 44 / 29: what each number means

Three numbers from different steps and different samples. They are **not required to
coincide**, which is exactly why each must be named.

| Number | What it is | Source | Sample |
|---:|---|---|---|
| **50** | **all areas** in the frozen catalog taxonomy | `prereg/prereg_fields.md`, the `TAXONOMY` block | all 62,711 catalog cards |
| **44** | areas that received **at least one** assignment among the 32,519 outcomes | `fields_crosstab_lts.json`, the table | platform outcomes |
| **29** | areas that passed the **assignment count n ≥ 30** threshold | `reports/effective_n.md` | platform outcomes |

## Why 50 ≠ 44

Six areas exist in the catalog but no outcome among the 32,519 falls on them:
`Convex Geometry`, `Ergodic Theory`, `Geometry of Numbers`, `Nonassociative Rings`,
`Order Theory`, `Topological Entropy`. They are published as zero rows rather than
dropped.

50 − 44 = **6**. It reconciles.

## Why 44 ≠ 29

29 is 44 minus 15 areas with a small number of assignments (< 30). The threshold applies
to *assignments*, so there are many areas with counts and fewer with percentages.

44 − 29 = **15**. It reconciles.

## Why 25 (effective-n) and not 29

Of the 29 areas that passed the assignment threshold, **4 did not pass** the effective-n
rule (`effective_n ≥ 30` AND largest contribution < 50%):
`Manifolds`, `Convex & Discrete Geometry`, `Sequences & Series`,
`Game Theory & Economics`.

29 − 4 = **25** — the number of areas for which percentages are published. It reconciles.

## The full chain

```
62,711 catalog cards
   ↓ taxonomy
50 areas              ← everything in the catalog
   ↓ exactly 6 with no outcome at all
44 areas              ← assignments exist
   ↓ 15 with fewer than 30 assignments
29 areas              ← counts publishable with percentages
   ↓ 4 failed effective-n (concentration or < 30 independent units)
25 areas              ← percentages are published
```

**In the harness (`comparison/`) this level is not published at all.** The unit of
comparison is a record, not an assignment (`denominators.md`). The numbers 50/44/29/25
are given here only to reconcile the reports.
