#!/usr/bin/env python3
"""stances.py: the "existing program stance" row type of the account record (ledger WS-044, `DEC-2026-12-11-07`).

Role: reads `models/data/budget/accounts/program-stances.csv`, where every outcome-bearing program the plan does not
replace states its position, and prices each position from the account ledger. Status: the row type, added December 17,
2026; six stances decided (`DEC-2026-12-01-18`), and the eight unstated ones decided from the stage I sheet
(`DEC-2026-12-19-01`). It books nothing: a stance that costs money is booked by its own plan row (`plan_row`, for example RST-HS),
and a new costly stance is a commitment under the debt-first rule (`DEC-2026-12-04-27`).

A row names the program by an explorer selector (`group:PRG-...` from `groups.csv`, or `acct:<federal account>:<BEA
category>`) and one stance:

| Stance | Means | Cost, each year (budget authority, against CBO's account baseline) |
| --- | --- | --- |
| `keep` | Keep at CBO's baseline | Zero, stated |
| `restore` | Restore to the real funding of `base_year` (FY2024 by `DEC-2026-12-01-15`) | The gap to that real level, never below zero: nothing is cut (as `models/bookings/restorations.py` books it) |
| `gdp_share` | Hold the share of GDP the program had in `base_year` | That share of each year's GDP less the baseline; may be negative (a saving) |
| `fold_in` | Fold into a plan program (`into`, a provision ID) | Carried by that program's own line; zero here |
| `redirect` | Redirect the money to a plan program (`into`) | Carried by that program's own line; zero here |
| `unstated` | No position yet (status `for_espen`) | None: the row makes the silence visible. `--options` prints what `keep`, `restore` and `gdp_share` would cost |

Costs run over the ledger's projection years FY2030-2036 in $ billion; years after FY2036 belong to the plan row that
books a stance (`restorations.py` carries them). The level is budget authority, what Congress provides, as the explorer
and the insights note read "funding"; real terms use the explorer's GDP price index.

Outlays, what is spent in the year, can move differently from budget authority (CDC's and EOIR's authority stays above
FY2024 in real terms while their outlays fall, as earlier supplementals finish spending out). `--measure out` prices
the same stances on outlays, for comparison only: a stance is set, and booked, on budget authority. `--estimates` adds,
for each priced option of an unstated row, the quick estimate the decision sheet carries (`goal_cost.py --estimate`):
the option's FY2030-36 average share of GDP, held every year from FY2030, with FY2056 debt to two decimals, since the
sheet's shelf line is 0.05 point.

    python3 models/tools/budget/accounts/stances.py                          # each stance and its cost, FY2030-36
    python3 models/tools/budget/accounts/stances.py --options                # also keep, restore and gdp_share for the unstated rows
    python3 models/tools/budget/accounts/stances.py --options --measure out  # the same, priced on outlays
    python3 models/tools/budget/accounts/stances.py --estimates              # each option's goal_cost.py --estimate line
"""
import argparse
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
STANCES = os.path.join(ROOT, "models", "data", "budget", "accounts", "program-stances.csv")
KINDS = ("keep", "restore", "gdp_share", "fold_in", "redirect", "unstated")
STATUSES = ("decided", "for_espen")
FIELDS = ("stance_id", "program", "selector", "outcome_id", "stance", "base_year", "into", "plan_row", "status",
          "decision", "basis")
YEARS = list(range(2030, 2037))
OPTIONS = ("keep", "restore", "gdp_share")
MEASURES = ("ba", "out")


def rows(path=STANCES):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        if tuple(r.fieldnames) != FIELDS:
            raise ValueError("program-stances.csv: columns %s, expected %s" % (r.fieldnames, FIELDS))
        return list(r)


def selector(row):
    """The row's selector as the explorer's `Data.series` takes it."""
    kind, _, rest = row["selector"].partition(":")
    if kind == "group":
        return ("group", rest)
    if kind == "acct":
        return ("acct", rest)
    raise ValueError("%s: selector %r is neither group: nor acct:" % (row["stance_id"], row["selector"]))


def data():
    sys.path.insert(0, HERE)
    import insights
    return insights.Data()


def cost(row, X, stance=None, base_year=None, measure="ba"):
    """{fiscal year: $ billion} FY2030-36 for the row's stance (or `stance`, to price an option), against CBO's baseline;
    None for an unstated row. `measure` is budget authority ("ba", the stance's own measure) or outlays ("out", for
    comparison)."""
    s = stance or row["stance"]
    if s == "unstated":
        return None
    if s in ("keep", "fold_in", "redirect"):
        return {y: 0.0 for y in YEARS}
    if measure not in MEASURES:
        raise ValueError("measure %r is neither ba nor out" % measure)
    by = int(base_year or row["base_year"])
    ba = X.series([selector(row)], measure)
    if s == "restore":
        r = X.real(ba, by)
        return {y: max(r * X.defl[X.I[y]] - ba[X.I[y]], 0.0) / 1000 for y in YEARS}
    if s == "gdp_share":
        sh = ba[X.I[by]] / X.gdp[X.I[by]]
        return {y: (sh * X.gdp[X.I[y]] - ba[X.I[y]]) / 1000 for y in YEARS}
    raise ValueError("%s: unknown stance %r" % (row["stance_id"], s))


def option_label(opt):
    return opt + (" 2024" if opt in ("restore", "gdp_share") else "")


def table(X, options=False, measure="ba"):
    L = ["| Stance | Program | Position | Status | FY2030-36, $B | FY2036, $B |", "| --- | --- | --- | --- | ---: | ---: |"]
    for r in rows():
        c = cost(r, X, measure=measure)
        pos = r["stance"] + (" %s" % r["base_year"] if r["base_year"] else "") + (" into %s" % r["into"] if r["into"] else "")
        L.append("| %s | %s | %s | %s | %s | %s |" % (r["stance_id"], r["program"], pos, r["status"],
                                                     "—" if c is None else "%.1f" % sum(c.values()),
                                                     "—" if c is None else "%.2f" % c[2036]))
        if options and c is None:
            for opt in OPTIONS:
                o = cost(r, X, opt, 2024, measure)
                L.append("| | | option: %s | | %.1f | %.2f |" % (option_label(opt), sum(o.values()), o[2036]))
    return "\n".join(L)


def gdp_share_avg(c, X):
    """The FY2030-36 average of a cost path as a percent of GDP: the amount `goal_cost.py --estimate yearly:2030:...`
    takes."""
    return sum(100.0 * c[y] * 1000 / X.gdp[X.I[y]] for y in YEARS) / len(YEARS)


def estimates(X, measure="ba", rs=None):
    """[(stance_id, option, average % of GDP, FY2056 points, FY2040 points, goal_cost.py's line)] for every priced option
    of every unstated row (of `rs`, default the file's rows); a zero-cost option has no line."""
    sys.path.insert(0, os.path.join(ROOT, "models", "tools"))
    import goal_cost as G
    rules = list(csv.DictReader(open(os.path.join(ROOT, G.RULES), encoding="utf-8")))
    out = []
    for r in (rows() if rs is None else rs):
        if r["stance"] != "unstated":
            continue
        for opt in OPTIONS:
            c = cost(r, X, opt, 2024, measure)
            share = gdp_share_avg(c, X)
            if abs(share) < 5e-5:
                out.append((r["stance_id"], opt, 0.0, 0.0, 0.0, None))
                continue
            spec = "yearly:2030:%.4f" % share
            p56, p40, _ = G.estimate([spec], rules)
            out.append((r["stance_id"], opt, share, p56, p40, spec))
    return out


def estimates_table(X, measure="ba"):
    L = ["| Stance | Option | FY2030-36 average, % of GDP | Quick estimate | FY2056 debt, points | FY2040 debt, points |",
         "| --- | --- | ---: | --- | ---: | ---: |"]
    for sid, opt, share, p56, p40, spec in estimates(X, measure):
        L.append("| %s | %s | %.4f | %s | %+.2f | %+.2f |" % (sid, option_label(opt), share,
                                                            "none (costs nothing)" if spec is None else
                                                            "`goal_cost.py --estimate %s`" % spec, p56, p40))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--options", action="store_true",
                    help="also price keep, restore and gdp_share (FY2024) for unstated rows")
    ap.add_argument("--measure", choices=MEASURES, default="ba",
                    help="budget authority (ba, the stances' own measure) or outlays (out, for comparison)")
    ap.add_argument("--estimates", action="store_true",
                    help="each priced option's quick estimate for the decision sheet (goal_cost.py --estimate)")
    a = ap.parse_args()
    X = data()
    print(estimates_table(X, a.measure) if a.estimates else table(X, a.options, a.measure))


if __name__ == "__main__":
    main()
