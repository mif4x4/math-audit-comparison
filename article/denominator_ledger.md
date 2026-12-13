# A1. Compilation denominator ledger

**Conclusion: the three "incompatible" figures are the same quantity computed on
three different denominators. The formula `98,017 − 353 − 28 = 97,636` is wrong:
it omits the subtraction of the 150 modules that were never launched.**

## Chain

| Step | Value | What it is |
|---|---:|---|
| Module pool | **98,017** | all modules in the corpus |
| − not launched | −150 | build was interrupted by ENOSPC at marker 97,867/98,017 |
| = **processed** | **97,867** | **progress marker, including ✖** — this is NOT "compiled" |
| − infrastructure failures | −381 | 353 ENOSPC + 28 OOM |
| = **clean denominator** | **97,486** | processed − infrastructure |
| − true FAILs | −2 | `Schoenflies/Subarc.lean`, `FixedPointTheorems/cubical_sperner_prep.lean` |
| = **compiled** | **97,484** | numerator |

Share: **97,484 / 97,486 = 99.99795 %** (rounded to 99.998 % in the text).

## Identities (all verified programmatically)

```
97,484 + 383 + 150 = 98,017          ← full pool
383 = 381 (infra) + 2 (true)
97,867 − 381 = 97,486                ← clean denominator
98,017 − 353 − 28 − 150 = 97,486     ← same thing
97,486 − 2 = 97,484                  ← numerator
```

## Where the framing went wrong

`98,017 − 353 − 28 = 97,636`. This is not a denominator, because **150 modules
were never launched at all** — they can be counted neither as compiled nor as
FAIL. Correct: `98,017 − 353 − 28 − 150 = 97,486`.

## Why 97,867 is not "compiled"

97,867 is a **processing progress marker**: how many modules the build managed
to touch before the disk-space interruption. Inside it there are 383 modules
with ✖ (381 infrastructure + 2 true failures). Therefore:

- `97,867` ≠ compiled;
- `97,867 − 383 = 97,484` — compiled;
- `97,867 − 381 = 97,486` — clean denominator.

## What to publish

| Quantity | Value | Denominator |
|---|---:|---|
| Compilation share | **99.998 %** | 97,484 / 97,486 |
| Of the full pool | 99.46 % | 97,484 / 98,017 (150 never launched — not a compilation estimate) |

**Recommendation:** in the paper state `97,484 / 97,486 = 99.998 %` with a
footnote that 150 modules were never launched due to the interrupted build, and
381 failures were infrastructure-related. The three figures from different
parts of the paper must be replaced by this table.

## Semantics: 97,867 is LAUNCHED, not "compiles"

In the 13.11 passport the number 97,867 is called "progress until the ENOSPC
interruption", and it is easy to read it as "this many compile". That is wrong.
Explicit chain:

```
pool                       98,017
  − not launched              150   (build interrupted at marker 97,867)
  = LAUNCHED                97,867   ← number of LAUNCHED modules
  − infrastructure failures   381   (353 ENOSPC + 28 OOM)
  = clean denominator       97,486
  = success                 97,484
  + true FAILs                  2
```

**97,867 is how many modules the build managed to touch**, including 383
failures (381 infrastructure + 2 true). The errors are already inside this number.

Therefore:

- **do not** write "97,867 compiled";
- **do not** write "98,017 − 353 − 28 = 97,636" — the 150 unlaunched are missing;
- **correct**: `97,484 / 97,486 = 99.99795 %`.

A reviewer who adds the numbers will see `97,484 + 383 + 150 = 98,017` and
`97,867 − 381 = 97,486`. Both checks must reconcile in the text of the paper,
not only in the json.
