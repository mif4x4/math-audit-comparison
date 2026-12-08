# N6. The uncommitted removal of `year` in math-openai

## State

| | |
|---|---|
| Recorded baseline | `bc422d4d659aedbca7315d0d1db9df9dc0283c25` |
| Actual state of the tree | **differs**: `CITATION.cff` carries an uncommitted removal of `year: 2026` |
| Cause | edit R4 (removal of the root `year`) was started in a previous session and not committed |

## Decision

The repository is frozen pending a separate decision by the owner, so **neither a commit
nor a rollback is performed**. Both options are an edit of the published repository, which
is forbidden without confirmation.

## What is recorded

- baseline SHA `bc422d4` refers to the **published HEAD**, not to the working tree;
- the working tree carries 1 uncommitted change (removal of `year`);
- that change **is part of release `v1.0.2`** and must be committed together with the rest
  of the CITATION edits, not separately.

## Required from the owner

Choose one:
1. **commit** the edit together with the full set of CITATION edits (release `v1.0.2`);
2. **roll back** (`git checkout -- CITATION.cff`), in which case baseline `bc422d4` again
   matches the working tree.

Until that decision the tree stays dirty, and this is recorded in `BASELINE_SHA.md`.
