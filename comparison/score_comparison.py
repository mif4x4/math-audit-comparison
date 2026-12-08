#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""score_comparison.py — comparison of a colleague's audit with ours.

Runs OFFLINE, without network, without our instrument. The only inputs:
  --ours       our our_verdicts.jsonl
  --theirs     the colleague's file in our format
  --objects    objects.jsonl (for unit_type and cluster_id)
  --mapping    (optional) JSON {their_class: our_class}
  --topk       10,50,100 (default)

Prints:
  coverage · the agreement matrix · accuracy on non-refusals ·
  kappa (kappa, Pe, Pc) with an imbalance warning ·
  concordance + constant_baseline_pct + discriminative_power (always) ·
  Spearman + top-k · the cluster breakdown with effective-n.

Refuses (exit 2) if:
  * a unit_type mismatch;
  * the census verdict layer is requested while constant_baseline printing is off.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from collections import Counter, defaultdict

# ---------------------------------------------------------------- helpers


def load_jsonl(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for i, ln in enumerate(fh, 1):
            ln = ln.strip()
            if not ln:
                continue
            try:
                rows.append(json.loads(ln))
            except json.JSONDecodeError as e:
                raise SystemExit("JSONL error in %s line %d: %s" % (path, i, e))
    return rows


def spearman(xs, ys):
    """Spearman without scipy: ranks + Pearson over ranks."""
    n = len(xs)
    if n < 3:
        return None

    def ranks(v):
        order = sorted(range(n), key=lambda i: v[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r

    rx, ry = ranks(xs), ranks(ys)
    mx = sum(rx) / n
    my = sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    dy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if dx == 0 or dy == 0:
        return None
    return num / (dx * dy)


def kappa_cohen(pairs):
    """pairs = [(a,b)]; returns (kappa, Pe, Pc) or (None,None,None)."""
    n = len(pairs)
    if n == 0:
        return None, None, None
    agree = sum(1 for a, b in pairs if a == b) / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    expected = sum((ca[k] / n) * (cb[k] / n) for k in set(ca) | set(cb))
    if expected >= 1.0:
        return None, agree, expected
    return (agree - expected) / (1 - expected), agree, expected


def constant_baseline(ours_verdicts, pair_objects):
    """The share a classifier always answering the most frequent class would give.

    Computed on the same objects as agreement: for each object the
    prediction is the most frequent of OUR classes in this sample.
    """
    if not pair_objects:
        return None, None
    cnt = Counter(ours_verdicts[o] for o in pair_objects if o in ours_verdicts)
    if not cnt:
        return None, None
    top_cls, top_n = cnt.most_common(1)[0]
    return top_n / len(pair_objects), top_cls


# ---------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description="Comparison of a colleague's audit with ours (offline).")
    ap.add_argument("--ours", default=None)
    ap.add_argument("--theirs", required=True)
    ap.add_argument("--objects", required=True)
    ap.add_argument("--mapping", default=None)
    ap.add_argument("--topk", default="10,50,100")
    ap.add_argument("--no-baseline", action="store_true",
                    help="DANGEROUS: disables printing of constant_baseline (will refuse)")
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--blind-only", action="store_true",
                    help="count only over blind_eligible=true")
    ap.add_argument("--allow-nonblind", action="store_true",
                    help="allow a non-blind cross-check (flagged in the report)")
    ap.add_argument("--validate-only", action="store_true",
                    help="Phase 1 (before unseal): format check and coverage only")
    a = ap.parse_args(argv)

    theirs_rows = load_jsonl(a.theirs)
    objects = load_jsonl(a.objects)

    # ---------- PHASE 1: --validate-only (our verdicts are still sealed)
    if a.validate_only or not a.ours:
        print("=" * 72)
        print("MODE: validate-only (our verdicts are not used)")
        print("=" * 72)
        unit = {o["object_id"]: o.get("unit_type") for o in objects}
        known = set(unit)
        seen = set()
        dup = 0
        no_class = 0
        bad_unit = 0
        refusal_n = 0
        cls = Counter()
        for r in theirs_rows:
            oid = r.get("object_id")
            if oid in seen:
                dup += 1
            seen.add(oid)
            if not r.get("verdict"):
                no_class += 1
            if r.get("refusal"):
                refusal_n += 1
            else:
                cls[r.get("verdict")] += 1
            tu = r.get("unit_type", unit.get(oid))
            if tu and oid in unit and tu != unit[oid]:
                bad_unit += 1
        unknown = seen - known
        print("records in the foreign file : %d" % len(theirs_rows))
        print("unique object_id          : %d" % len(seen))
        print("duplicate object_id       : %d" % dup)
        print("object_id outside harness : %d" % len(unknown))
        print("without a class           : %d" % no_class)
        print("unit_type mismatch        : %d" % bad_unit)
        print("harness coverage          : %d/%d (%.1f %%)"
              % (len(seen & known), len(known), 100.0 * len(seen & known) / max(1, len(known))))
        print("refusals on their side    : %d (%.1f %%)"
              % (refusal_n, 100.0 * refusal_n / max(1, len(theirs_rows))))
        print()
        print("distribution of their classes (non-refusals):")
        for k, v in cls.most_common():
            print("  %-22s %d" % (k, v))
        print()
        print()
        print("constant_baseline of the blind set : 0.6850  (68.5%, class RESOLVED)")
        print("  Agreement below the baseline on the blind set does NOT mean that")
        print("  the instrument does not work: on this layer it does not separate classes.")
        print("Agreement is NOT computed: our verdicts are not revealed.")
        print("After unseal run without --validate-only.")
        rc = 0
        if bad_unit:
            print("\nREFUSAL: unit_mix — units do not match, the file cannot be compared.")
            rc = 2
        if unknown:
            print("\nNOTE: %d object_id are not in the harness — they will not be comparable." % len(unknown))
        if a.json_out:
            payload = {"mode": "validate_only", "n_theirs": len(theirs_rows),
                       "n_unique": len(seen), "duplicates": dup,
                       "unknown_ids": len(unknown), "no_class": no_class,
                       "unit_mismatch": bad_unit, "refusals": refusal_n,
                       "coverage": len(seen & known), "classes": dict(cls)}
            with open(a.json_out, "w", encoding="utf-8", newline="\n") as fh:
                json.dump(payload, fh, ensure_ascii=False, indent=1)
                fh.write("\n")
        return rc

    ours_rows = load_jsonl(a.ours)

    ours = {r["object_id"]: r for r in ours_rows}
    theirs = {r["object_id"]: r for r in theirs_rows}
    unit = {o["object_id"]: o.get("unit_type") for o in objects}
    cluster = {o["object_id"]: o.get("cluster_id") for o in objects}

    print("=" * 72)
    print("AUDIT COMPARISON")
    print("=" * 72)
    print("our verdicts         : %d" % len(ours))
    print("their verdicts       : %d" % len(theirs))
    print("objects in harness   : %d" % len(objects))

    # ---------- check of the unit of comparison
    thesis_units = Counter()
    for oid, r in theirs.items():
        thesis_units[r.get("unit_type", unit.get(oid, "?"))] += 1
    ours_units = Counter(unit.get(oid, "?") for oid in ours)
    print("our unit_type        : %s" % dict(ours_units))
    print("their unit_type      : %s" % dict(thesis_units))
    # Unit mixing: the harness is itself multi-unit (claim/record/outcome).
    # Refuse only if the foreign file mixes units WITHIN one class of
    # objects, or if the harness is single-unit and the foreign file is not.
    if len(thesis_units) > 1 and len(ours_units) == 1:
        print("\nREFUSAL: unit_mix — the harness holds one unit (%s), the foreign file %d."
              % (list(ours_units), len(thesis_units)))
        return 2
    # mixing within a family: one object_id with different unit_type
    per_obj_units = {}
    for oid, r in theirs.items():
        tu = r.get("unit_type", unit.get(oid))
        if tu:
            per_obj_units.setdefault(oid, set()).add(tu)
    bad_obj = [o for o, s in per_obj_units.items() if len(s) > 1]
    if bad_obj:
        print("\nREFUSAL: unit_mix — %d object_id carry different unit_type" % len(bad_obj))
        return 2
    if len(thesis_units) > 1:
        print("unit mixing          : allowed (harness is multi-unit: %s)"
              % sorted(ours_units))
        print("                        counted per group below")

    if set(thesis_units) - set(ours_units):
        print("\nREFUSAL: level_mismatch — the foreign file contains a unit_type absent"
              " from the harness (%s)." % (set(thesis_units) - set(ours_units)))
        print("No comparison at another level is performed, so as not to give the number"
              " a semblance of comparability.")
        return 2

    common = sorted(set(ours) & set(theirs))
    if getattr(a, "blind_only", False):
        _bf = {o["object_id"]: o.get("blind_eligible") for o in objects}
        common = [o for o in common if _bf.get(o) is True]
        print("--blind-only mode    : %d objects" % len(common))
    print("common objects       : %d" % len(common))

    # ---------- guard: blind agreement only over blind_eligible
    blind_flag = {o["object_id"]: o.get("blind_eligible") for o in objects}
    n_not_blind = sum(1 for oid in common if blind_flag.get(oid) is not True)
    n_blind = len(common) - n_not_blind
    print("blind in the overlap : %d" % n_blind)
    print("NOT blind            : %d" % n_not_blind)
    if n_not_blind and not getattr(a, "allow_nonblind", False):
        print()
        print("REFUSAL: nonblind_in_blind — the overlap holds %d objects with"
              " blind_eligible != true." % n_not_blind)
        print("Blind agreement over them is not computed: their verdict is derivable from"
              " a public source field.")
        print("Run with --blind-only (blind only) or --allow-nonblind"
              " (non-blind cross-check, flag it in the report).")
        return 3
    if not common:
        print("REFUSAL: no common object_id at all.")
        return 2

    # ---------- mapping
    mapping_mode = "identity"
    mp = {}
    if a.mapping:
        mp = json.load(open(a.mapping, encoding="utf-8"))
        mapping_mode = "caller_supplied"
        print("mapping              : %s (%d rules)" % (a.mapping, len(mp)))

    def norm_their(oid, r):
        v = r.get("verdict")
        if mapping_mode == "caller_supplied":
            return mp.get(v, "UNMAPPED")
        return v

    # ---------- the three situations
    both, we_refused, they_refused, both_refused = [], [], [], []
    for oid in common:
        o, t = ours[oid], theirs[oid]
        ro = bool(o.get("refusal"))
        rt = bool(t.get("refusal"))
        if ro and rt:
            both_refused.append(oid)
        elif ro and not rt:
            we_refused.append(oid)
        elif rt and not ro:
            they_refused.append(oid)
        else:
            both.append(oid)

    print()
    print("-" * 72)
    print("COVERAGE (published separately from accuracy)")
    print("-" * 72)
    n = len(common)
    print("  (a) both gave a verdict   : %4d  (%.1f %%)" % (len(both), 100 * len(both) / n))
    print("  (b) our refusal / theirs  : %4d  (%.1f %%)" % (len(we_refused), 100 * len(we_refused) / n))
    print("  (c) their refusal / ours  : %4d  (%.1f %%)" % (len(they_refused), 100 * len(they_refused) / n))
    print("  (d) both refused          : %4d  (%.1f %%)" % (len(both_refused), 100 * len(both_refused) / n))
    print()
    print("  NOTE: (b) and (c) are a difference of permitted outputs, NOT a disagreement")
    print("  of instruments. They enter neither accuracy nor the agreement denominator.")

    # ---------- breakdown by unit
    if len(ours_units) > 1:
        print()
        print("-" * 72)
        print("BREAKDOWN BY UNIT")
        print("-" * 72)
        for u in sorted(ours_units):
            sub = [o for o in both if unit.get(o) == u]
            if not sub:
                print("  %-10s no common non-refusals" % u)
                continue
            ag = sum(1 for o in sub if ours[o]["verdict"] == norm_their(o, theirs[o]))
            print("  %-10s %4d common, agreement %.4f" % (u, len(sub), ag / len(sub)))

    # ---------- agreement matrix over (a)
    if not both:
        print("\nREFUSAL: no objects with a verdict on both sides — the matrix is not built.")
        return 2

    pairs = [(ours[o]["verdict"], norm_their(o, theirs[o])) for o in both]
    labels_a = sorted({x for x, _ in pairs})
    labels_b = sorted({y for _, y in pairs})

    print()
    print("-" * 72)
    print("AGREEMENT MATRIX  (our class x their class, (a) only)")
    print("-" * 72)
    w = max(12, max(len(x) for x in labels_a) + 1)
    hdr = "%-*s" % (w, "ours \\ theirs")
    for b in labels_b:
        hdr += " %10s" % b[:10]
    print(hdr)
    mat = Counter(pairs)
    for x in labels_a:
        line = "%-*s" % (w, x[:w - 1])
        for b in labels_b:
            line += " %10d" % mat.get((x, b), 0)
        print(line)

    # ---------- agreement and the three mandatory numbers
    agree = sum(1 for x, y in pairs if x == y)
    concordance = agree / len(pairs)
    baseline, top_cls = constant_baseline({o: ours[o]["verdict"] for o in ours}, both)
    disc = (concordance - baseline) if baseline is not None else None

    print()
    print("-" * 72)
    print("AGREEMENT (over (a): both gave a verdict)")
    print("-" * 72)
    print("  accuracy                  : %.4f  (%d/%d)" % (concordance, agree, len(pairs)))
    print("  concordance               : %.4f" % concordance)
    print("  constant_baseline_pct     : %s  (class '%s')"
          % ("%.4f" % baseline if baseline is not None else "n/a", top_cls))
    print("  discriminative_power      : %s"
          % ("%.4f" % disc if disc is not None else "n/a"))
    print("  reference_baseline (blind set): 0.6850")
    if disc is not None and abs(disc) < 0.02:
        print()
        print("  !! WARNING: discriminative_power ~ 0. This layer does NOT separate classes:")
        print("  agreement equals the constant baseline. Comparing with it is meaningless —")
        print("  a colleague would compare with a constant. See known_limits.md §5.1.")

    # ---------- kappa
    k, pe, pc = kappa_cohen(pairs)
    print()
    print("-" * 72)
    print("COHEN KAPPA")
    print("-" * 72)
    print("  kappa                     : %s" % ("%.4f" % k if k is not None else "n/a"))
    print("  Pe (observed agreement)   : %s" % ("%.4f" % pe if pe is not None else "n/a"))
    print("  Pc (expected by marginals): %s" % ("%.4f" % pc if pc is not None else "n/a"))
    if k is not None and abs(k) < 0.3 and pe is not None and pe > 0.7:
        print("  !! IMBALANCE PARADOX: high Pe with low kappa — classes are strongly")
        print("  imbalanced; kappa underestimates the real agreement. Read together")
        print("  with accuracy, not instead of it.")

    # ---------- scores
    print()
    print("-" * 72)
    print("SCORES (order, not absolute values)")
    print("-" * 72)
    sc = [(ours[o].get("score"), theirs[o].get("score"))
          for o in both
          if isinstance(ours[o].get("score"), (int, float))
          and isinstance(theirs[o].get("score"), (int, float))]
    if len(sc) < 3:
        print("  score_comparison: unavailable — fewer than 3 numeric scores on one side.")
        print("  This is not an error: the comparison is simply weaker (no ROC, no Spearman).")
        rho = None
    else:
        rho = spearman([x for x, _ in sc], [y for _, y in sc])
        print("  pairs scored on both sides: %d" % len(sc))
        print("  Spearman rho              : %s" % ("%.4f" % rho if rho is not None else "n/a"))
        ks = [int(x) for x in a.topk.split(",") if x.strip().isdigit()]
        for kk in ks:
            if kk > len(sc):
                continue
            top_ours = {o for o in sorted(both, key=lambda z: -(
                ours[z].get("score") or 0))[:kk]}
            top_theirs = {o for o in sorted(both, key=lambda z: -(
                theirs[z].get("score") or 0))[:kk]}
            ov = len(top_ours & top_theirs) / kk
            print("  top-%d agreement          : %.4f" % (kk, ov))
        print()
        print("  Absolute scores are NOT compared: the scales differ. Only")
        print("  order (Spearman) and the overlap of the top k are compared.")

    # ---------- clusters
    print()
    print("-" * 72)
    print("BREAKDOWN BY CLUSTERS (effective-n)")
    print("-" * 72)
    groups = defaultdict(list)
    for o in common:
        groups[cluster.get(o) or o].append(o)
    rows = []
    for cid, members in groups.items():
        top = max(Counter(cluster.get(o) or o for o in members).values()) if members else 0
        rows.append({
            "cluster_id": cid,
            "nominal_n": len(members),
            "top_share": top / len(members) if members else 0.0,
        })
    eff_n = len(groups)
    print("  nominal records           : %d" % len(common))
    print("  independent clusters      : %d" % eff_n)
    print("  effective_n >= 30         : %s" % ("yes" if eff_n >= 30 else "NO"))
    if rows:
        biggest = max(rows, key=lambda r: r["nominal_n"])
        share = biggest["nominal_n"] / len(common)
        print("  largest cluster           : %.4f (%.1f %%)" % (share, 100 * share))
        passed = eff_n >= 30 and share < 0.5
        print("  rule (eff_n>=30 and top<50%%): %s"
              % ("PASSED" if passed else "NOT PASSED — shares suppressed, counts only"))
        print()
        for r in sorted(rows, key=lambda r: -r["nominal_n"])[:10]:
            print("    %-46s %5d" % (r["cluster_id"][:46], r["nominal_n"]))

    # ---------- refusal on the census layer
    layers = Counter(ours[o].get("verdict_layer") for o in common)
    if layers.get("bibliographic") and a.no_baseline:
        print("\nREFUSAL: the census verdict layer was requested with suppressed printing of")
        print("constant_baseline. A comparison with the constant must be visible.")
        return 2

    # ---------- json
    if a.json_out:
        payload = {
            "n_common": len(common),
            "situations": {"both": len(both), "we_refused": len(we_refused),
                           "they_refused": len(they_refused),
                           "both_refused": len(both_refused)},
            "accuracy": concordance,
            "concordance": concordance,
            "constant_baseline_pct": baseline,
            "discriminative_power": disc,
            "kappa": k, "pe": pe, "pc": pc,
            "spearman": rho,
            "effective_n": eff_n,
            "mapping_mode": mapping_mode,
            "layers": dict(layers),
        }
        with open(a.json_out, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print("\njson -> %s" % a.json_out)

    print()
    print("=" * 72)
    print("DONE. Coverage and accuracy are published separately.")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    sys.exit(main())