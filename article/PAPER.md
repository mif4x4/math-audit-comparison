# Codity: Projection Stability as a Measure of Semantic Content in Machine-Generated and Machine-Curated Mathematics

**Mikhail Dyachkov (mif4x4)** · Framework: Codity v1.0.0, DOI 10.5281/zenodo.23681953

---

## Abstract

We define Codity, a measure of the semantic content of mathematical corpora, and report three pre-registered applications plus a comparison instrument. Codity separates a declarative projection P_D (what a corpus asserts) from material projections P_M (what is externally verifiable) and reports an inseparable pair: conservation S (invariants preserved across independent projections of intact material) and discrimination D (deliberately injected, type-preserving errors detected). Either metric alone is trivially optimizable; we show this failure mode in a public corpus, in a crowd platform, and — twice — in our own instrument. Objects: 751 laboratory-generated manuscripts (98,017 Lean 4 formalizations); 32,519 outcomes of a crowd verification platform; 405 records of a human-curated bibliographic catalog. Across all three the machine-checkable layer is genuine while the declared layer around it is not independently verified; the pattern is structural, not a distinction between machine and human authorship. Two self-refutations are reported as primary results: our verdict layer achieved agreement equal to a constant baseline (62.5%) with zero discriminative power, and 80.4% of the objects in our comparison harness turned out to carry their answers in public source fields, leaving 200 blind-labelled records, of which **163 carry a non-refusal verdict**, for blind comparison against an **84.05% constant baseline (137/163)**; the 68.5% modal share of the 200-label set is a distribution statistic, not an accuracy gate. All numbers are arithmetically recomputable from public per-record artifacts; the instrument implementation is not disclosed.

---

## 1. The problem is old; the scale is new

The gap between formal correctness and semantic adequacy is not a discovery of the LLM era. Formal methods distinguish a program that typechecks from one meeting its specification; autoformalization research names the failure misformalization [16,18,19]; bibliometrics studies citation integrity [22,23]. What changed is scale and the default trust signal: public releases now deliver hundreds of machine-written manuscripts with machine-checked proofs, and "it compiles" has become the community's proxy for correctness.

We measure what that proxy omits. On one corpus, 99.998% compilation coexists with 6/100 claims consistent across independent semantic channels and zero confirmed independent discoveries in a full-corpus search [2]. On a crowd platform, a real Lean verifier is wrapped in a provenance layer that cannot be checked against any external record [3]. On a human-curated catalog, personal acknowledgements occupy the bibliographic column [4].

This paper is not a claim that any problem is solved or unsolved, that any model cannot do mathematics, or that any party acted in bad faith. It defines a quantity, specifies an instrument, reports measurements, and publishes the instrument's own failures in a form that lets a reader locate them.

## 2. Genealogy

The distinction originated on 26 July 2026 from a typographic accident — one substituted character turning a word for quantity into a neologism for code-quantity. The resulting manifesto fixed one durable opposition, volume of carrier versus density of executable structure, alongside physical analogies that were never operationalized and remain archived [1]. We state the lineage because it explains the choice of cut: the surviving opposition is exactly the one a compiler cannot see.

What survived and became measurable: the P_D/P_M split [4, §2]; the echo test [2]; denominator discipline [2–4]; and the instrument as a black box with open metrics — query → top-k → similarity → threshold → verdict, construction undisclosed, every number recomputable [2].

## 3. The framework

### 3.1 Projections and invariants

A projection πᵢ(s) of a claim s is a material carrier in which s can be checked: a Lean type; computed values of a definable function; a resolvable bibliographic identifier; a dependency signature; a natural-language formulation.

An invariant ι ∈ I(s) must survive translation between projections: strength (neither weakened nor strengthened); objects and their types; quantifier structure and implication direction; values of computable functions on finite prefixes.

S(s) = |invariants preserved across independent projection pairs| / |pairs × invariants tested|

### 3.2 The (S, D) pair

Conservation alone is uninformative: an instrument always answering "consistent" scores S = 1. Codity therefore reports S on intact material together with D on material carrying deliberately injected, type-preserving errors (§7.4). Publishing S without D is the observed failure mode of the field: a corpus reporting 99.998% compilation with an unmeasured discrimination axis [2].

### 3.3 Independence of failure mechanisms

Projections are independent iff their failure mechanisms differ (a Shannon–Mirror condition [24]). A Lean kernel and an OEIS record are independent; a kernel and an LLM judge sharing weights with the generator are not. Verdicts carrying evidentiary weight require ≥2 independent projections; agreement among dependent projections is recorded with weight zero.

### 3.4 The echo test

For any high-similarity pair (claim, real result), test whether the target lies in the claim's own bibliography. A positive answer classifies the match as ECHO, not discovery. Mandatory before any novelty claim.

### 3.5 Denominators and effective sample size

Three nested denominators are tracked and never conflated: assignments → records → independent units. Multi-label fields make assignments exceed records; clustering makes records exceed independent units. Percentages are published only when the effective count passes a pre-registered threshold, with the largest contributor's share stated.

### 3.6 The versioned instrument

Within a run, projections, invariants and the aggregation rule are frozen and hashed. Between runs they evolve — new projections added where queries and disagreements concentrate. Runs are comparable only at equal configuration hash; a change is a new version requiring fresh null and negative controls.

### 3.7 The review loop

Review emits a verdict on a projection pair: agreement strengthens the edge and marks the invariant confirmed; disagreement retires the edge — the link, never the record; records are append-only and retired links carry superseded_by with a reason. Two conditions prevent an echo chamber: strengthening requires independent projections and at least one external anchor; retirement removes links, not data, keeping the instrument's error history auditable.

## 4. Case I — a laboratory-generated corpus

**Object.** OpenAI Math Release, autumn 2026: 751 manuscripts, 1,751 atomized claims [2,5].

**Denominator ledger.** Pool 98,017 → not launched 150 → launched 97,867 → infrastructure failures 381 (353 ENOSPC + 28 OOM) → clean denominator 97,486 → 97,484 successes + 2 genuine failures. Compilation 97,484/97,486 = 99.99795%. The distinction launched versus compiled is load-bearing: an earlier internal report labelled 97,867 as compiled, which the ledger corrects.

**Protocol.** Four layers per manuscript (text → atomic claims → Lean → external review) against two external axes: 173,386 formal-library declarations and indexed real-publication abstracts (5,226 DOIs, 2,894 abstracts extracted). T_para = 0.9798, T_dup = 0.9882 fixed on control pairs before the run. Null model: 100 random pairs, median 0.0045, max 0.14 (p ≈ 0.005). Negative control: 100 fabricated results → 0 hits.

| Quantity | Value |
|---|---|
| Compilation | 99.99795% (97,484/97,486) |
| Triangulation channel, 100-claim sample | 6/100 CONSISTENT |
| Formal-translation channel, same sample | 2/100 AGREE |
| Combined verified fact, same sample | 1/100 (`…/SubexponentialSAT/SqrtLog/AsymptoticSchedule`) |
| Candidate pairs re-ranked | 70,032 (from 70,040 after cos ≥ 0.35) |
| Above paraphrase line | 1,154 = ECHO 578 + INDEPENDENT 508 + FORMAL_LIBRARY 68 |
| Individually reviewed | 153 → 0 independent discoveries |
| Bibliography liveness | DOI 93.7%, arXiv 86.9% |

The three sample figures are parallel channels on one sample, not a funnel. FORMAL_LIBRARY is a third outcome class (target is a formal-library declaration; echo test inapplicable), not a subset of ECHO; SELF = 26 lies inside ECHO.

Review of the 153: THEME_ONLY 124 (81%), EXTENSION 9 (6%), NEEDS_FULLTEXT 17 (11%), CONFIRMED_MATCH 3 (2%). Manual check of the three CONFIRMED_MATCH yielded zero nuggets. Auto-labelling had produced STRONGER 158, WEAKER 197, EQUAL 109, UNCLEAR 44; EQUAL proved unreliable — it compared topic, not strength.

Worked examples (verbatim pairs in [2, results/examples/]):

**E1 — topic collision.** Manuscript: a finitely generated torsion group of order p⁴ over a field K with ab = 1, ba ≠ 1 in K[G]. Real paper: a 2021 counterexample to the unit conjecture for torsion-free virtually abelian groups over a field of order 2. Both are "Kaplansky counterexamples"; different conjectures, different group classes, different fields. A 32B classifier labelled them EQUAL on the shared surname.

**E2 — citation of a classic.** Manuscript claims the Friedgut–Kalai sharp-threshold theorem for permutation-invariant increasing graph properties; the 1999 paper states the same theorem under the same conditions. Verbatim agreement in strength and conditions is precisely why it is not a discovery.

**E3 — trivial consequence.** Manuscript: R(f) = O((1+Q(f))⁴). Real result (STOC 2021): D(f) = O(Q(f)⁴). Since R(f) ≤ D(f), the claim is strictly weaker.

**E4 — SOTA++ on open problems.** Nine EXTENSION pairs claim one notch above the proved record: Ryser's covering conjecture (τ = r claimed where τ ≤ r−1 is proved); Mahler's conjecture (general case claimed where local minimality of the cube is proved); Birkhoff polynomial integrability (all smooth convex billiards claimed where a neighbourhood of almost every ellipse is proved); an unconditional version of a conditional spectral-gap theorem in which the manuscript "proves" the assumption the real paper declares open.

**E5 — echo without a bibliographic trace.** One EXTENSION pair reproduces a 2015 abstract nearly verbatim while omitting its DOI from the bibliography.

**Positive control.** A genuine public artifact (VP ≠ VNP over every field; 70 pages, 73k lines of Lean 4) passed the same channels at 6/6 CONSISTENT across five invariant checks, one of which (3b) is an auxiliary signal [2]. Honest caveat retained: the artifact's own README states no human mathematician has reviewed its proof. We audit the artifact and the measurement, not the theorem.

## 5. Case II — a crowd verification platform

**Object.** lefttosolve / open-math-agents: 32,519 outcomes; catalog of 62,711 problem cards [3,6,20].

| Quantity | Value |
|---|---|
| Outcome structure | reduction 13,557 (41.7%) · known 7,520 (23.1%) · pending 6,940 (21.3%) · open 2,616 (8.0%) · misstated 1,804 (5.5%) · warmup 82 (0.3%) |
| Completed solutions | 31.1% |
| Verification | real: CI compiles against a pinned checkout, rejects sorryAx; ≥2,500 check-proof runs observed (API-capped lower bound), 67 batch runs × 64 files |
| Attribution of execution | of 28,785 outcomes carrying a non-empty, non-"unknown" model string, 19,188 (66.7%) fall on six names matching no public release; 1,785 "unknown", 1,949 empty |
| Attribution of review | 89/100 review-file commits under one automated account; no per-verdict author field → independence not confirmed |
| Object grounding | 110/548 = 20.07% |

**Kernel execution and the axiom check.** On a 20-record pilot: 3 PROVED, 1 anchor-semantic, 7 noncomputable, 9 requiring Mathlib. The three proved records (a071284/6/8, anchor denominatorAt K) matched OEIS exactly, median 0.68 s. Independent re-verification in both core Lean 4.34.1 and a Mathlib v4.34.1 environment returned `does not depend on any axioms` for all three, byte-identical across environments. Method sensitivity was established by four injections in each environment — sorry → sorryAx, an explicit axiom → its name, Classical.choice, and native_decide → a per-invocation bespoke axiom (`inj_native._native.native_decide.ax_1_1`). The last is decisive: a blacklist of known axiom names would miss it; the empty-axiom-set check catches it [12,13].

Zero axioms is stricter than the registry standard, which permits propext, Classical.choice, Quot.sound [9]. This is a fact about a subclass — pure Nat definitions over an inductive type — and does not generalize: 7 of the 20 pilot records are noncomputable.

**Worked example — the derived anchor.** For oeis-a008749 the anchor named in main's signature is bSeq. The kernel disproved bSeq i = a(i) (bSeq 0 = 0 ≠ 1) and then proved bSeq k = a(k+1) − a(k) for k = 0..18. The formal object is correct and is a derived quantity: a machine-certified detection of a violated values-invariant, invisible to compilation.

**Per-field census and effective n.** Full 314-page catalog walk; join 99.98% (32,513/32,519; all 6 misses are reduction steps, all completed solutions matched exactly); 36,432 field assignments. Area accounting: 50 taxonomy entries → 44 with ≥1 assignment → 29 with ≥30 assignments → 25 passing effective-n (independent units ≥30 and largest card <50%). Excluded among others: Manifolds (8 cards, one gives 81%), Convex & Discrete Geometry (n = 1,786 but one card carries 61%), Game Theory (53%). Nominal n ≥ 30 is necessary, not sufficient.

**Architectural note.** The platform separates statements/ from proofs/ and compiles proofs against a pinned statement via type_of%, making weakening the target impossible. The proof file therefore deliberately does not contain the object; extracting objects from proofs is a category error, and human verification certifies the proof, not the extractability of data [3,6].

## 6. Case III — a human-curated catalog

**Object.** Erdős Problems census, 405 records, full census, snapshot frozen 30 June 2026 [4,7,26].

| Quantity | Value |
|---|---|
| Citing literature / not | 232 / 173 |
| Resolvable denominator | 212 (= 232 − 20 carried from an earlier phase) |
| RESOLVED / UNRESOLVED / NOT_A_WORK | 145 (68.4%) / 39 (18.4%) / 28 (13.2%) |
| Bibliographic subset | 145/184 = 78.8% |
| Segment adjudication (distinct unit) | 14 + 44 + 13 = 71 |
| Knowledge branch | 79 = prior_art 25 + census_defect 45 + audit_finding 9 |

**The finding.** The dominant defect is non-literature presented as literature: names in the bibliographic column that also appear in the site's "Additional thanks to" block — personal acknowledgements, not publications (45 records). Thirteen adjudicated segments resolve to no publication at all, carrying model identifiers and online handles. The detection rule is deterministic and transferable: a name in the bibliography column that also occurs in the acknowledgements block is not a publication.

OpenAlex returned HTTP 429 throughout; resolution ran on zbMATH, the site bibliography and targeted Crossref. Coded COVERAGE_GAP — a limit of measurement, not a finding about the catalog.

## 7. Cross-cutting findings

### 7.1 The gap is structural

A laboratory corpus, a crowd platform and a human-curated catalog show the same profile. The operative distinction is which layer has a verification mechanism, not who authored the object.

### 7.2 First self-refutation: S without D

On the census, our echo instrument's verdict layer returned CONFIRMED 0 times over 33 tasks, with agreement 10/16 = 62.5% — exactly the constant-baseline rate, discriminative_power = 0 in the artifact [4]. Read as "62.5% against an 80% gate", this suggests a working instrument that underperformed. The paired metric shows an instrument carrying no information at verdict level. Its ranking layer worked: where ground truth existed it placed it first of 18 in 3/3 cases (p ≈ 1.7·10⁻⁴). Two causes are separated, not merged: threshold mismatch (best score 0.7852 vs T_para 0.9798, deficit 0.1946) and a base lacking positives in 4 of 6 ECHO tasks. The NO-GO is published as a NO-GO.

### 7.3 Second self-refutation: blindness of the comparison instrument

To let others compare their own automatic audits against ours, we built a harness of 2,064 objects with per-record verdicts, object-level class definitions, an offline scorer and a sealed-verdict protocol [27]. A pre-publication test asked, per object: can our verdict be computed from public source fields alone?

| Quantity | Value |
|---|---|
| Objects | 2,064 |
| Non-blind by nature of source | 1,659 (80.4%) = lefttosolve 505 + math-openai 1,154 |
| Open by design (demo_slice_50 overlap, erdos) | 16 — excluded from blind statistics; verdict is our annotation, not a source field |
| Blind-eligible | 389 (= 405 erdos − 16) |
| Comparable by definition | 369 (= 389 − 20 EXCLUDED_1B, whose class encodes our own processing history) |
| Blind label set | 200 (= 369 − 169 NO_REFERENCE) |
| Protocol verdict denominator | 163 (= 200 − 37 UNRESOLVED refusals) — see §7.3 headline |

On 505 platform records our verdict is literally the platform's published outcome (0 discrepancies); on 1,154 corpus pairs the class follows deterministically from in_bibliography + target_type in the same public file (0 ambiguous combinations). On those objects, agreement measures a colleague's independence from a public field, not independence of judgement. The scorer now refuses blind agreement over such objects (rc=2).

Two consequences. First, stripping the answer from our payload copy does not restore blindness while it remains public at the source; we reverted 505 truncated payloads to verbatim form, preserving byte identity and declaring non-blindness instead of masking it. Second, the honest headline for the harness is **163 blind verdicts against an 84.05% constant baseline (137/163)**, not 2,064 objects. The 200-record label set has modal share 68.5% (137/200); it includes 37 `UNRESOLVED` refusals and is therefore not a protocol-consistent accuracy denominator.

### 7.4 Robustness to deliberate error injection

D is measured by type-preserving semantic mutations: ∀→∃ in a proposition; dropping or adding a hypothesis; reversing an implication; tightening a bound; substituting a neighbouring object. All compile; all change meaning. Compilation passes while an invariant is violated — the operational form of the declarative–material gap. Existing controls (100 fabricated results → 0 hits; an honest-refusal detector at 90% over 123 probes) are seeds, not yet a systematic per-class table. native_decide-style tactics, which trust the compiler rather than the kernel, are excluded from any D measurement claiming kernel authority — and §5 shows the exclusion verified by injection rather than assumed [12,13,15].

### 7.5 Threshold portability fails; ranking transfers

A threshold frozen on one domain did not transfer to another; ranking did. Design rule: transfer ranks, re-derive thresholds per domain on that domain's own controls, never by lowering a frozen number post hoc.

## 8. Self-improvement from queries to projectivity

The structure improves where it is queried: review verdicts strengthen confirmed edges and retire false ones (§3.7); projections are added at sites of frequent queries and large disagreements; open-disagreement priority is frequency × magnitude. Because retirement removes links rather than records, error history stays auditable; because strengthening requires an external anchor, agreement among dependent projections cannot self-amplify.

## 9. Limitations

| Claim | Status |
|---|---|
| Declarative–material gap on three objects of different provenance | measured |
| Echo phenomenon (34/34; 578 of 1,154) | measured |
| Threshold non-portability (deficit 0.1946); ranking portability (3/3) | measured |
| Null and negative controls (0/100; 0/20) | measured |
| Values-invariant violation caught by kernel (derived anchor) | measured, one case |
| Zero-axiom status of three executed records, both environments | measured |
| Non-blindness of 80.4% of harness objects | measured |
| S as a single corpus-level number | construction |
| Per-class D benchmark | construction; seeds exist |
| Review loop (strengthen / retire) | construction; not run |

Further limits: frozen snapshots (census 30 Jun 2026; platform catalog 5 Dec vs outcomes 2 Dec — temporal skew, 15 objects removed after 404/410); oracle coverage gaps coded as measurement limits; no human peer review of any audited object including our positive control; corpus-specific conclusions with no cross-model transfer established; 17 NEEDS_FULLTEXT pairs and 355 auto-labelled strength pairs outside individual review; effective-n filtering removed 19 of 44 non-empty areas from percentage reporting.

## 10. Reproducibility and disclosure

Reproducibility is arithmetic: every number recomputes from per-record data via offline checkers. Per-record verdicts with object identifiers let any reader check a single claim with their own instrument; §7.3 states where that comparison is blind and where it is not. The instrument implementation — reference-layer construction, embedding pipeline, atomization and strength-comparison prompts, reranker, threshold derivation — is not disclosed; undisclosed components are marked [commercial component] with a pointer to raw data and the metric obtained [2]. Method weaknesses are disclosed in full; infrastructure and commercial components are not.

## 11. Conclusion

Codity contributes no impossibility theorem and no new corpus. It contributes a measure — projection stability of meaning, reported as the inseparable pair (S, D) — and evidence that the declarative–material gap is a structural property of current mathematical information systems regardless of authorship. Two of our own instruments failed their gates and are reported as such. "It compiles" ceases to be a trust signal once the semantic layer is measured; the measurement should always carry its own discrimination score.

---

## References

1. Codity v1.0.0 — base specification. DOI 10.5281/zenodo.23681953.
2. Dyachkov M. Measuring the Gap: Formal vs Semantic Validity in AI-Generated Mathematics. DOI 10.5281/zenodo.24555576; github.com/mif4x4/math-openai-audit.
3. Dyachkov M. Formal Verification Meets Synthetic Attribution: Multi-Layer Audit of lefttosolve / open-math-agents. github.com/mif4x4/lefttosolve-audit.
4. Dyachkov M. Measuring the Gap in Declarative Math Catalogs: Audit of the Erdős Problems Census. DOI 10.5281/zenodo.24860711; github.com/mif4x4/erdos-census-audit.
5. OpenAI. math repository, October 2026. github.com/openai/math.
6. lefttosolve2. open-math-agents. github.com/lefttosolve2/open-math-agents.
7. teorth. AI contributions to Erdős problems (wiki, frozen 30 Jun 2026).
8. Bloom T. Changes to the Erdős problems web site. 6 Oct 2026.
9. Avigad J. et al. Palomar: a registry of Lean-verified mathematics. 18 Aug 2026. palomar-registry.org.
10. Kakaes K. Why the Legendary Erdős Problems Are Falling to AI. Quanta, 3 Aug 2026.
11. MLQ.ai. AI agents on Left to Solve settle 1,941 open problems, mostly OEIS. 28 Nov 2026.
12. Lean Language Reference. Axioms.
13. Lean Language Reference. Validating a Lean Proof.
14. ProofVMM: A Maturity Model for Auditing Lean Proofs. arXiv:2611.37742.
15. TCB-Expansion Attacks on Lean 4 and the LLM Proof Reviewers That (Mostly) Miss Them. 2026.
16. Yang K. et al. LeanDojo. arXiv:2306.15626; NeurIPS 2023.
17. Zheng K. et al. MiniF2F. arXiv:2109.00110; ICLR 2022.
18. Jiang A. et al. Draft, Sketch, and Prove. arXiv:2210.12283; ICLR 2023.
19. Xin H. et al. DeepSeek-Prover. arXiv:2405.14333.
20. Firsching M. et al. Formal Conjectures. arXiv:2605.13171.
21. MathVet. math.vet.
22. Shi J. math-lineage. github.com/jnshi/math-lineage.
23. mathcommunity. oai-math-revised.
24. Shannon C.E. A Mathematical Theory of Communication. BSTJ 27 (1948) 379–423.
25. OEIS Foundation. oeis.org.
26. Bloom T. Erdős Problems. erdosproblems.com.
27. Dyachkov M. Comparing Automatic Audits of AI-Generated Mathematics. github.com/mif4x4/math-audit-comparison — DOI 10.5281/zenodo.25220776. 2026.
