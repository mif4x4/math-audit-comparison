# Controls

The only part of the instrument that a colleague checks in full without access to the
implementation: the inputs are public and the expected behaviour is declared.

## 4.1 Null model — `null_model_100.jsonl`

**What it is.** 100 pairs "claim ↔ random text from another manuscript". There is no
semantic link by construction.

**Our result (expected behaviour, not a threshold):** median 0.0045, maximum 0.14.
This is not a threshold: a colleague runs the pairs through **their own** instrument and
reports **their own** median and maximum.

**What it confirms.** The instrument separates random pairs from substantive ones: on the
null model the score is close to zero, on real pairs it is not.

**What would refute it.** If the median on the null model were comparable to the median on
real pairs, the instrument does not distinguish random from substantive, and all its verdicts
on this corpus would be uninterpretable.

**The comparison is at the level of "separates / does not separate", not at the level of
scale values.** Absolute values are not compared (the scales differ).

## 4.2 Negative control — `negative_control_100_fabricated.jsonl`

**What it is.** 100 deliberately fabricated "results" assembled by template recombination of
mathematical vocabulary (the seed is published). None of them exists.

**Our result:** 0 false positives.

**What it confirms.** A direct measure of discrimination (D) without disclosing the
mechanism: the instrument does not find a "work" where there is none.

**What would refute it.** Any number > 0 means the instrument takes generated text for real
mathematics; the share of false positives shows to what extent.

**A colleague reports their own number.** That is the compared quantity.

## 4.3 Positive control — `positive_control_vp_vnp.json`

**What it is.** The public artifact *VP ≠ VNP over every field* (Anthropic `formal-math`, the
`vp-vnp` directory, commit `11b6c7e3…`): 70 pages, 324 Lean 4 files, 72,932 lines, a
bibliography of 134 entries.

**Our verdicts:** formal oracle 9,032/9,032 jobs, axioms exactly
`[propext, Classical.choice, Quot.sound]`; triangulation 6/6 against 6/100 on the corpus;
reference resolution 117/134 = 87.3%; bibliography density 137.3 refs/MB against a corpus
median of 23.3.

**Mandatory caveat.** The artifact has **not been reviewed by a human**; whether the formal
statements mean what is said was assessed only by AI readers. We measure the artifact and the
method of recognising it, **we do not claim the theorem**.

**What it confirms.** The discriminating channel fires on real mathematics.

**What would refute it.** If triangulation on the artifact gave the same share as on the
synthetic corpus, the channel would not discriminate, and the zero result on the corpus would
be uninterpretable.

## 4.4 The rule

For each control it is declared **which of our conclusions it confirms** and **which it would
refute**. A control without a refuting condition is not a control but an illustration.

## What a colleague does

1. Takes the inputs in full (both JSONL files).
2. Runs them through **their own** instrument.
3. Reports: the median and maximum on the null model; the number of false positives on the
   negative control; their own decision on the positive one.
4. We compare "separates / does not separate", not the values of the scale.
