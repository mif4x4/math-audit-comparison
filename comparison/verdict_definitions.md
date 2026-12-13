# Class definitions — in terms of the object

**The rule every item is written to.** A definition is usable if a person with someone
else's instrument (or with no instrument) can apply it having only the object. If applying
it requires knowing how our instrument is built, the definition was rewritten rather than
dropped.

**The test applied to every class:** "can I, without access to the audit's author, check
this statement against the object itself and public sources?" The result for each class is
recorded in the table of §9.

---

## 1. Classes on the `claim` object (pairs "claim ↔ real work")

Object: a pair from `objects.jsonl` with `unit_type = "claim"`: the text of a claim from a
manuscript and the text of the target work (a real publication or a formal-library
declaration).

### ECHO — "the manuscript rewrites what it itself cites"

**Observed:** the DOI (or another identifier) of the target work is present in the
bibliography of the manuscript the claim was taken from.

**Checked by:** opening the manuscript's bibliography and finding the target identifier
there. No instrument is needed — only the two texts.

**Refusal:** no. If the identifier is found it is ECHO, if not it is INDEPENDENT. The field
`in_bibliography` in the object shows our value, but a colleague checks it themselves.

### SELF — a special case of ECHO

**Observed:** the bibliography entry that matched the target is the title of the manuscript
itself.

**Checked by:** comparing the manuscript title with the bibliography entry found.

**Refusal:** no. SELF is a subset of ECHO, not a separate class in the denominator.

### INDEPENDENT — "looks like a real work, but it is not cited"

**Observed:** the target work exists and is textually close to the claim, but its
identifier is absent from the manuscript's bibliography.

**Checked by:** the same as ECHO, with the opposite outcome.

**Refusal:** no.

### FORMAL_LIBRARY — the target is not a publication

**Observed:** the target is a formal-library declaration (it has no DOI), so the DOI echo
test does not apply.

**Checked by:** the type of the target (the field `target_type` = `mathlib`).

**Refusal:** this is **not a refusal** but a separate class: the question "is it cited" has
no meaning for a library declaration. Such pairs may not be moved into INDEPENDENT — that
would produce a false "independent coincidence" where the question does not exist.

### THEME_ONLY / EXTENSION / NEEDS_FULLTEXT / CONFIRMED_MATCH

These are verdicts of the **individual review** of 153 pairs, not of an automatic pass.

| Class | Observed | Checked by | Refusal? |
|---|---|---|---|
| `THEME_ONLY` | the same area, a different statement | comparing the object and the conditions of the two statements | no |
| `EXTENSION` | the manuscript's statement is strictly stronger than the target | comparing quantifiers, conditions, bounds | no |
| `NEEDS_FULLTEXT` | the abstract does not settle it, the full text is needed | opening the full text of the target | **yes** — refusal for lack of material |
| `CONFIRMED_MATCH` | object, conditions and strength coincide | a full article-by-article comparison | no |

**Important:** `NEEDS_FULLTEXT` is a refusal, not a "weak match". A colleague without access
to the full text is obliged to record a refusal, not to guess.

---

## 2. Classes on the `record` object (Erdős census records)

Object: one census record (`unit_type = "record"`): a problem number and the bibliographic
column.

### RESOLVED — "the named work exists and was found"

**Observed:** for a bibliography string, a publication was found with a verifiable external
identifier (DOI, zbMATH, arXiv).

**Checked by:** finding the work in any bibliographic source and presenting the identifier.
Any instrument or manual search works.

**Refusal:** no.

### UNRESOLVED — "the work was not found, but the question is meaningful"

**Observed:** the bibliography string looks like the title of a work, but it could not be
found in any available source.

**Checked by:** the same search with a negative result.

**Refusal:** **yes.** This is a refusal of the instrument/source, not the statement "the
work does not exist". The difference from NOT_A_WORK is fundamental and is explained below.

### NOT_A_WORK — "the literature column does not hold a publication"

**Observed:** the string is not a publication: the name of a person from a thanks block, a
network handle, a model identifier.

**Checked by:** looking at the string itself and at the page's "Additional thanks to" block;
if the name coincides with a thanks entry, it is a personal mention, not a work.

**Refusal:** no. This is a substantive verdict about the nature of the string, not about a
failed search.

### NO_REFERENCE — outside the denominator

**Observed:** the record's bibliographic column holds nothing.

**Checked by:** opening the record and looking.

**Refusal:** no, but it also does not enter the resolvability denominator: there is nothing
to measure.

### EXCLUDED_1B

**Observed:** the record had already been accounted for in a previous phase; counting it
again would double-count.

**Checked by:** the phase log (published).

**Refusal:** no; this is a denominator rule, not a verdict about the literature.

---

## 3. Classes on the `outcome` object (platform outcomes)

Object: one outcome (`unit_type = "outcome"`): a problem identifier, a declared polarity, a
pull request link.

### KNOWN / OPEN / PENDING / MISSTATED / WARMUP — the type of the outcome

**Observed:** the type of contribution declared by the outcome itself (the outcome field in
the public API and in the pull request). The values are public and do not depend on our
instrument.

**Checked by:** opening the outcome and reading the declared type and polarity.

**Refusal:** no.

### STEP (in our tables — `reduction`) — an intermediate step

**Observed:** the outcome identifier carries a step suffix (`.R<n>`, `.H<n>`) or
`.variants.`; the outcome is one reduction step, not a standalone proof.

**Checked by:** the identifier itself; the normalisation rule is published
(`denominators.md` §2, deterministic, without an LLM). Any person applies it identically
because it is purely string-based.

**Refusal:** no. But such records belong to the same cluster as the parent problem, and
this is taken into account in effective-n.

---

## 4. Refusal classes — summary

A refusal is the statement "I cannot give a verdict on this object", not "the object is
bad".

| Refusal code | What it means | What makes it a refusal rather than a verdict |
|---|---|---|
| `UNRESOLVED` | the search gave no result | a negative search result is not equal to a statement of non-existence |
| `NEEDS_FULLTEXT` | the abstract is insufficient | a verdict is impossible without material that is absent |
| `NOT_A_WORK` | the string is not a publication | **not a refusal**: a substantive verdict about the nature of the string |
| `NONCOMPUTABLE` | the target constant is not computable | a computational check is in principle inapplicable |
| `NEEDS_MATHLIB` | a library absent from the environment is required | a boundary of the environment, not a property of the object |
| `ABSTAIN` | a deliberate refusal without a cause from the list | the instrument was not applied |

**The difference between `NOT_A_WORK` and a refusal:** if the string is a handle, then the
question "does a publication exist" has a definite answer, "no, this is not a publication".
That is a verdict. If instead the string looks like a work but the search failed, there is
no answer — that is `UNRESOLVED`, a refusal.

**Why the distinction is critical for comparison:** an instrument that never refuses must
not gain an advantage. Our refusals are not counted as errors but placed in a separate row
of the matrix (`comparison_protocol.md` §3.2).

---

## 5. A class on the executive layer

### PROVED — the statement was proved by the kernel in our run

**Observed:** for a record of the form `entity (n) = value`, all checkable terms matched the
published data of the source (OEIS) when executed in Lean.

**Checked by:** independently — take the published definition, the published reference
values and run them yourself. None of our code is needed for this: the definition and the
reference values are published.

**Refusal:** `NONCOMPUTABLE`, `NEEDS_MATHLIB`, `ANCHOR_MISMATCH`, `EXEC_FAIL`.

**The axiomatic base was re-checked in the target environment:** `#print axioms` in core
Lean 4.34.1 and in **Mathlib 4.34.1** returned no axioms for all three records; the output
coincided byte for byte. The sensitivity of the method was confirmed by four injections
(`sorry` → `sorryAx`, an explicit `axiom` → its name, `Classical.choice`, `native_decide`)
in each environment. There is no version gap.

**How a colleague checks it:** the public `statements/` and OEIS terms, `by decide`.

---

## 6. What is deliberately absent from the definitions

- The word "threshold" appears only where the threshold belongs to the **source** (for
  example, the identifier normalisation rule — published in full).
- There is no requirement to reproduce our scale: comparison runs on order and top-k
  (`comparison_protocol.md` §3.3).
- There are no references to how the reference layer is built. Where a number was obtained
  with it, the text says "obtained by the instrument" and gives the number itself.

---

## 7. How a colleague applies it

1. Takes `objects.jsonl`, reads `payload_pointer` — obtains the material.
2. Applies **their own** classes; maps them to ours by the table of
   `comparison_protocol.md` §3.1, or sends their own mapping.
3. Writes a file in `our_format` with the fields of `our_verdicts.jsonl` (see the §template).
4. Runs `score_comparison.py` — offline, without our instrument.

## 8. Template of a colleague's verdict file

```json
{"object_id": "...", "verdict": "...", "verdict_layer": "structural|semantic|bibliographic|execution",
 "score": 0.87, "refusal": false, "refusal_code": null, "instrument_version": "my-tool-v1",
 "caveats": []}
```

The `evidence_pointer` field is not mandatory for a colleague — they are not obliged to
publish their artifacts. Required: `object_id`, `verdict`, `refusal`. `score` is needed for
comparing ranking; without it the script reports that ROC and Spearman cannot be computed
and continues with the agreement matrix.

---

## 9. Result of the Principle 1 test for each class (R-B)

| Class | Applicable without our instrument | Checked by | Outcome |
|---|---|---|---|
| ECHO | yes | the manuscript bibliography | **passed** |
| SELF | yes | manuscript title vs the entry | **passed** |
| INDEPENDENT | yes | absence of the identifier in the bibliography | **passed** |
| FORMAL_LIBRARY | yes | the type of the target | **passed** |
| THEME_ONLY | yes | comparing two texts | **passed** |
| EXTENSION | yes | comparing the strength of statements | **passed** |
| NEEDS_FULLTEXT | yes | availability of the full text | **passed** (refusal class) |
| CONFIRMED_MATCH | yes | article-by-article comparison | **passed** |
| RESOLVED | yes | an external bibliographic identifier | **passed** |
| UNRESOLVED | yes | a negative search result | **passed** (refusal class) |
| NOT_A_WORK | yes | the string vs the thanks block | **passed** |
| NO_REFERENCE | yes | an empty column | **passed** |
| EXCLUDED_1B | yes | the phase log | **passed** |
| KNOWN/OPEN/PENDING/MISSTATED/WARMUP | yes | the declared outcome type | **passed** |
| STEP / reduction | yes | the string normalisation rule for ids | **passed** |
| NONCOMPUTABLE | yes | the type of the constant | **passed** (refusal class) |
| NEEDS_MATHLIB | yes | the library requirement | **passed** (refusal class) |
| ABSTAIN | yes | absence of application | **passed** (refusal class) |
| PROVED | yes | the definition + reference values are public | **passed**; axiom recheck performed in both environments (§5) |

**R-B outcome: 19 of 19 classes passed. Excluded by the stop line: 0.**

---

## 10. Classes that are defined but not populated

**23** classes are defined (including refusals and classes outside the harness), **14** are
populated. **9** are empty. Of these, **5 apply to harness objects** and **4 lie outside it**.

A colleague must know which branches are untested: agreement with us on an empty class
confirms nothing.

### Five empty classes ON HARNESS OBJECTS

These are classes that could have occurred on `claim`/`record`/`outcome`, but the instrument
never produced them. 14 populated + 5 empty = **19 applicable** to harness objects.

| Class | Why empty on the harness |
|---|---|
| `SELF` | a subset of `ECHO` (26 pairs with a title coincidence). Stored as the flag `self_title_coincidence` in `caveats`, not as a separate verdict. |
| `THEME_ONLY` | a verdict of the individual review of 153 pairs, not of an automatic pass. Only automatic classes entered `objects.jsonl`. |
| `EXTENSION` | the same: a review verdict, not an automatic pass. |
| `NEEDS_FULLTEXT` | the same: a review refusal for lack of the full text. |
| `CONFIRMED_MATCH` | the same: after coordinator review 0 confirmed remained. |

**Consequence:** if a colleague produces any of these five, we will have nothing to compare
against. Such rows go into the matrix as `our=—` and do not enter accuracy.

### Four classes OUTSIDE the harness

| Class | Where it is defined | Why not on harness objects |
|---|---|---|
| `PROVED` | the executive layer | the three records `a071284/6/8` are not `claim`/`record`/`outcome` and do not enter `objects.jsonl` |
| `NONCOMPUTABLE` | the executive layer, a refusal | the same |
| `NEEDS_MATHLIB` | the executive layer, a refusal | the same |
| `ABSTAIN` | a general refusal | the instrument never refused without a cause from the list |

These four classes exist in the definitions because the executive layer is published
separately (three records with `#print axioms`), but by construction they take no part in the
harness statistics.
