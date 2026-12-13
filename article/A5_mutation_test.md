# A5. Mutation test "0/10": one formulation

## What was found

Artifact: internal questionnaire on semantic verification of the formalization
(archived record of 14.11.2026), verbatim:

> Layer 1 (syntax): 99.998% compilability; mutation test 0/10
> (the compiler catches semantic distortions) — the proofs are genuine.

## How to read "0/10"

This refers to **10 introduced mutations** (intentional distortions of the
formalization). "0/10" means: **the compiler let none through** — 0 mutants
survived. That is, all 10 were caught.

This is NOT "0 out of 10 caught". The wording "0/10" is ambiguous, and the
paper must state it explicitly.

## Recommended formulation

> 10 intentional distortions of the formalization were introduced; the compiler
> rejected all 10 (surviving mutants: 0). This shows that compilation checking is
> sensitive to semantic distortions in the formal layer, and **does not** show
> that compilation verifies meaning against natural language — the latter is
> measured separately (channel 2/3).

## Limitation to preserve

The mutation test checks the **syntactic layer** (the compiler), not the
semantic one. This is exactly why compilation is called a "soundness check, not
a discriminator" in the report. The artifact's wording "the proofs are genuine"
is stronger than the measurement; in the paper write "the formal layer is robust
to distortions; meaning is checked separately".
