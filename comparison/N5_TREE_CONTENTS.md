# N5. What is inside the `comparison/` tree

## Checked

| Question | Answer |
|---|---|
| Are `prereg/PREREG_lts*.md` from the published repository included? | **No.** There is not a single `PREREG_lts*` file in the `comparison/` tree. |
| Is `prereg_fields.md` included? | **Yes**, if present — it is the area taxonomy needed for N4/effective-n. |
| Does it carry the caveat about the 33 disclosures? | **No.** The file is a working taxonomy, not a prereg journal. The caveat about the 33 disclosures belongs to `lefttosolve-audit/prereg/PREREG_lts*.md` and stays there. |

## Consequence

The harness tree **does not inherit** the disclosure history from the release prereg
files: those files are not in it. The procedure D scan confirmed this (0 real findings,
`DISCLOSURE_SCAN.md`).

If `prereg_fields.md` is nevertheless included in the publication, it must carry the line:
"the 33 disclosures in `PREREG_lts*.md` of the published `lefttosolve-audit` are fixed by
the owner's decision and are not repaired retroactively; they do not apply to this file".
