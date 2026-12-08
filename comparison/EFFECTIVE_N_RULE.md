# The effective-n rule and the ban on percentages for excluded groups

**This file sits next to the data deliberately.** Without it a colleague would recompute
a share from our counts and publish it citing us.

## The rule

| Condition | Threshold |
|---|---|
| assignments in the group | ≥ 30 |
| independent units (`effective_n`) | ≥ 30 |
| share of the largest contribution | < 50% |

## What is ALLOWED

- publishing counts for any group;
- publishing percentages only for the 25 groups that passed all three conditions.

## What is FORBIDDEN

> **Publishing percentages for excluded groups, even recomputed from our counts.**
> Counts are public, but the share of a group that failed effective-n is not a property
> of the group.

## Excluded groups (19) — counts only

| Group | assign. | effective_n | largest share | why excluded |
|---|---:|---:|---:|---|
| Convex & Discrete Geometry | 1786 | 504 | 61.0% | concentration ≥ 50% |
| Manifolds | 113 | 8 | 81.4% | effective_n < 30, concentration ≥ 50% |
| Sequences & Series | 42 | 14 | 30.9% | effective_n < 30 |
| Game Theory & Economics | 34 | 13 | 52.9% | effective_n < 30, concentration ≥ 50% |
| Quantum Theory | 28 | 26 | 10.7% | assign. < 30, effective_n < 30 |
| Information & Communication | 26 | 14 | 19.2% | assign. < 30, effective_n < 30 |
| Optics | 25 | 8 | 36.0% | assign. < 30, effective_n < 30 |
| Potential Theory | 25 | 8 | 36.0% | assign. < 30, effective_n < 30 |
| Special Functions | 25 | 19 | 12.0% | assign. < 30, effective_n < 30 |
| PDEs | 22 | 16 | 18.2% | assign. < 30, effective_n < 30 |
| Topological Groups | 17 | 3 | 76.5% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| K-Theory | 15 | 3 | 86.7% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| Category Theory | 7 | 5 | 42.9% | assign. < 30, effective_n < 30 |
| Order & Lattices | 4 | 2 | 75.0% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| Global Analysis | 3 | 1 | 100.0% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| Calculus of Variations | 1 | 1 | 100.0% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| Iterative Methods | 1 | 1 | 100.0% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| Mechanics | 1 | 1 | 100.0% | assign. < 30, effective_n < 30, concentration ≥ 50% |
| Several Complex Variables | 1 | 1 | 100.0% | assign. < 30, effective_n < 30, concentration ≥ 50% |

## Two cases a colleague will trip over first

**Manifolds** — 113 assignments, but **8 independent cards**; a single problem (the
Poincaré conjecture) carries 81% of the weight. "96% of Manifolds are reductions" is not a
property of the area but of one problem.

**Convex & Discrete Geometry** — 1,786 assignments (the threshold is passed with room to
spare), but one card, `Erdos101.erdos_101`, carries **61%**. A large n does not protect
against concentration.

## Where these numbers come from

The effective-n filter was applied before percentages were computed
(`applied_before_percentages: true`), not after; the filter parameters are reproducible
from the published dataset.
