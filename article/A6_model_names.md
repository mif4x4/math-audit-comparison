# A6. Model names: denominator and numerator

## Formulation for the paper (approved by the owner)

> Of **28,785** outputs with a model name specified, **19,188 (66.7%)** are
> attributed to six names that do not correspond to public releases.

## Denominator breakdown

| Component | Outputs | What it is |
|---|---:|---|
| Total outputs | **32,519** | full snapshot of `/api/solved` |
| − `unknown` | −1,785 | name not specified, marked "unknown" |
| − empty | −1,949 | field absent |
| = **with a name specified** | **28,785** | **denominator** |

Check: 28,785 + 1,785 + 1,949 = **32,519** ✓

## Numerator

| | |
|---|---|
| Six names not corresponding to public releases | **19,188** |
| Share | **19,188 / 28,785 = 66.66 %** |

The six names from the published list:
`claude-opus-5-5`, `claude-fable-5-2`, `gpt-6.2-astra`, `gpt-6.2-sol`,
`gemini-4-neon-xhigh`, `Gemini 4 Neon`.

## About the number 22,922

22,922 can be obtained, but it is neither the numerator nor the denominator of
a correct ratio: it is a denominator contaminated with the excluded categories.

```
19,188 + 1,785 (unknown) + 1,949 (empty) = 22,922
32,519 − 9,597 (other names)              = 22,922
```

Both records are the same error: the unknown and empty categories, which are
excluded from the denominator, are added to the "six names" numerator. The
correct pair is 19,188 / 28,785 = 66.7%; 28,785 − 19,188 = 9,597 — outputs with
other names. Denominator check: 28,785 + 1,785 + 1,949 = 32,519.

## What to publish

Only the pair **19,188 / 28,785 = 66.7%**, stating explicitly that the
denominator is outputs **with a specified** model name, and that `unknown` and
empty are excluded. The counters are verifiable on this base. Whether the names
correspond to public releases is checked against an external release registry
and is not documented in this package.
