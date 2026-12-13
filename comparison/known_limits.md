# What we are obliged to warn a colleague about

Five points. Each is not a token caveat but a reason why a comparison can produce a wrong
conclusion if it is ignored.

---

## 5.1 Our census layer does NOT separate classes

**Fact.** In `phase1_nogo_1g.json`:

| Field | Value |
|---|---|
| `concordance.pct` | **62.5** |
| `concordance.constant_baseline_pct` | **62.5** |
| `concordance.discriminative_power` | **0** |

The agreement of 10/16 is exactly the agreement of a classifier that always answers the
most frequent class. The instrument did not separate the classes.

**What this means for comparison.** If a colleague compares their instrument with our
census verdict layer, they compare **with a constant**. That is not a comparison with an
instrument.

**What to do.** On the census object one should compare:
- the **ranking layer** — it worked: a true positive came first out of 18 in **3 of 3**
  cases (probability under randomness 1.7·10⁻⁴); that is a separate result, not part of
  the agreement;
- or **other objects** of the harness (`claim`, `outcome`).

**Protection in the script.** `score_comparison.py` always prints `constant_baseline_pct`
next to `concordance`, and when that printing is suppressed on the census layer it
**refuses** (exit 2). A comparison with the constant must be visible automatically, not
recalled from memory.

---

## 5.2 Executive layer: axioms re-checked in the target environment

Three records (`oeis-a071284`, `oeis-a071286`, `oeis-a071288`) were executed:
`denominatorAt k i = <OEIS term>` for 20 terms was proved `by decide`.

**`#print axioms` was run in two environments, both Lean 4.34.1:**

| Environment | Lean | Mathlib | Result |
|---|---|---|---|
| core | 4.34.1 | none | `does not depend on any axioms` (all three) |
| full | 4.34.1 | **v4.34.1** | `does not depend on any axioms` (all three) |

The output **coincided byte for byte**. Not a single axiom: no `Lean.ofReduceBool`, no
`Lean.trustCompiler`, no `sorryAx`.

**The sensitivity of the method was confirmed by four injections in each environment:**
`sorry` → `sorryAx`; an explicit `axiom` → its name; `Classical.choice` → `Classical.choice`;
`native_decide` → a native axiom. All four fired, including the run under Mathlib 4.34.1.

**There is no version gap.** Mathlib 4.34.1 was built in a separate local project
(a ~6.7 GB cache); no unrelated pre-existing Lean environment was modified.

**For a colleague:** the check is reproducible from the public `statements/` and OEIS
terms, `by decide`, without our code. The expected result is `does not depend on any axioms`.

---

## 5.3 Temporal skew

**Fact.** The sources are live; the snapshots are not simultaneous.

| Object | Snapshot | What changes |
|---|---|---|
| lefttosolve catalog | 05.12.2026 20:54–21:19 (62,711 cards) | **by 07.12 the catalog was already 62,714** — 3 cards added |
| lefttosolve outcomes | 02.12.2026 16:28 UTC (32,519) | the number of outcomes grows |
| Erdős census | frozen 30.06.2026 | does not change |
| math-openai corpus | autumn 2026 release, audit date 25.11.2026 | does not change |

**Verified factually while assembling the harness:** the catalog `total` is now 62,714
against 62,711 in the snapshot. That is direct evidence of drift, not a supposition.

**What this means.** If a colleague takes the **current** state of the source, the objects
may differ from ours: added problems have no verdicts from us, removed ones will be absent
for them.

**What to do.** Take objects from `objects.jsonl` (which records `source_commit` and
`source_path`), not "everything currently in the source". A colleague who takes the current
state obtains a different sample and must say so.

---

## 5.4 Oracle coverage gaps

**Fact.** External bibliographic sources were unavailable part of the time:

| Source | What happened | Consequence |
|---|---|---|
| OpenAlex | HTTP 429 (daily budget on a shared address), the whole run | resolution ran via zbMATH + the site + Crossref |
| GitHub Actions logs | HTTP 403 | timings were taken from `/jobs` |

**What this means.** Some of our refusals (`UNRESOLVED`) follow from the unavailability of
a source, not from a property of the object. If a colleague has access to OpenAlex and
finds a work we did not find, that is **not a disagreement of instruments** but a difference
in coverage.

**Marking.** Such records carry `caveats: ["oracle_coverage_gap_openalex_429"]`. A
colleague must see them separately rather than count them as an error of our verdict.

---

## 5.5 What we did NOT measure

An explicit list, so that a colleague does not attribute to us claims we did not make.

| Not measured | Why it matters |
|---|---|
| **Mathematical novelty** | none of our oracles can say "this result is new". A zero output is about the absence of matches, not about novelty. |
| **Truth of statements** | Lean compilation speaks about syntax and types, not meaning. Semantic triangulation measures agreement of channels, not truth. |
| **Intentions of authors** | "the attribution is not verifiable" is an observation, not an accusation. We do not allege fabrication. |
| **The share of outcomes without CI** | the numerator is capped from above by the API (2,500 is the ceiling); the share is not measured. |
| **Authorship of verdicts** | there is no author field in the structure; 89/100 commits are under one account, and that is all that is visible. |
| **The complete axiom set** | see §5.2. |
| **Causality** | anomalies (4,447 forks against 286 stars) are published as observations, without explaining causes. |
| **State after 30.06.2026** for the census | the snapshot is frozen; there are no later claims. |

---

## Summary: three numbers that may not be published alone

| Number | What it must stand next to |
|---|---|
| `concordance` | `constant_baseline_pct` and `discriminative_power` |
| `accuracy` | coverage (how many objects were assessed) and the refusal counts of both sides |
| "proved by the kernel" | `axiom_recheck_performed_in_target_environment` (§5.2) |

---

## 5.6 Identity of the copies: two different cases

**Status: state BEFORE the rollback, superseded by §5.8.**

The identity anchor from N2 (`payload_sha256`) distinguishes two situations that must not
be confused.

### Case A — OUR annotation was removed (erdos, 212 payloads)

Before: a `## Segments` section with our `status` (the result of manual adjudication).
After: the segments are listed without a status.

**The copy became CLOSER to the source.** We removed our own judgement, not data of the
source. `payload_sha256` matches the edited bytes and certifies a copy that now reflects
the public record more accurately.

### Case B — a SOURCE FIELD was removed (lefttosolve, 505 payloads)

Before: `declared_kind: step|known|pending|...` — a value from the public `/api/solved`.
After: the line is gone.

**Our copy is NOT byte-identical to the source.** We removed a public field in order to make
the verdict harder to derive, but:

- the field remains available to a colleague in `/api/solved`;
- blindness is **not restored** by this (`BLINDNESS_TEST.md`);
- the copy is now **poorer** than the source, not closer to it.

### What a colleague must know

| | erdos (212) | lefttosolve (505) |
|---|---|---|
| What was removed | our annotation | a source field |
| Copy vs source | **closer** | **poorer** |
| Blindness | preserved | **not restored** |
| `payload_sha256` | correct | correct, but the copy ≠ the source |

**No `payload_sha256` was substituted or left stale** — all were recomputed over the edited
bytes (`objects.jsonl`, 2064 records). But the hash certifies **our copy**, not identity with
the source.

### Objects whose copy is not byte-identical to the source

All **505** `lefttosolve-audit` objects (the `lts:*` series). Their `payload_sha256` in
`objects.jsonl` is the hash of our truncated copy.

---

## 5.7 What does not enter the agreement statistics (one table)

| Stratum | n | Status | Why |
|---|---:|---|---|
| Blind-eligible set, total | **389** | erdos | `blind_eligible = true` |
| − `EXCLUDED_1B` | −20 | **non-comparable** | the class = our processing history ("accounted for in phase 1B"), a colleague cannot reproduce it |
| = comparable | **369** | | |
| − `NO_REFERENCE` | −169 | outside the denominator | the literature column is empty, nothing to compare |
| = **blind label set** | **200** | labelled | 137 RESOLVED + 37 UNRESOLVED + 26 NOT_A_WORK |
| = **protocol verdict denominator** | **163** | **compared** | 200 − 37 `UNRESOLVED` refusals; refusals are reported separately under §2 |
| `lefttosolve-audit` | 505 | **a stratum, not a verdict** | our verdict is literally equal to `outcome` of the public API; there is no independent judgement |
| `math-openai-audit` | 1154 | **a stratum, not a verdict** | `class` = a deterministic function of `in_bibliography` + `target_type` of the public file |

**Protocol agreement is computed only over the 163 non-refusal records.** The 200-label
set, including 37 `UNRESOLVED` refusals, is a distribution statistic, not an accuracy
denominator. On the 505 and 1154 objects what is compared is the reading of a public
field, not an audit.

## 5.8 Identity of the copies after the rollback

**0 lefttosolve copies differ from the source**: all 505 lts copies are verbatim, byte
for byte. The 212 erdos copies are our rendering with our annotation removed and are not
byte-comparable to a wiki page; they contain nothing that is not in the source.
