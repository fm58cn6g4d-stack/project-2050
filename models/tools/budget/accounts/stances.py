#!/usr/bin/env python3
"""stances.py: the "existing program stance" row type of the account record (ledger WS-044, `DEC-2026-12-11-07`).

Role: reads `models/data/budget/accounts/program-stances.csv`, where every outcome-bearing program the plan does not
replace states its position, and prices each position from the account ledger. Status: the row type, added December 17,
2026; six stances decided (`DEC-2026-12-01-18`), eight unstated and to come to Espen on one sheet in stage I, each with
its cost. It books nothing: a stance that costs money is booked by its own plan row (`plan_row`, for example RST-HS),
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
| `unstated` | No position yet (status `for_espen`) | None: the row makes the silence visible. `--options` prints what `keep` and `restore` would cost |

Costs run over the ledger's projection years FY2030-2036 in $ billion; years after FY2036 belong to the plan row that
books a stance (`restorations.py` carries them). The level is budget authority, what Congress provides, as the explorer
and the insights note read "funding"; real terms use the explorer's GDP price index.

    python3 models/tools/budget/accounts/stances.py             # each stance and its cost, FY2030-36
    python3 models/tools/budget/accounts/stances.py --options   # also what keep and restore would cost the unstated rows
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


def cost(row, X, stance=None, base_year=None):
    """{fiscal year: $ billion} FY2030-36 for the row's stance (or `stance`, to price an option), against CBO's baseline;
    None for an unstated row."""
    s = stance or row["stance"]
    if s == "unstated":
        return None
    if s in ("keep", "fold_in", "redirect"):
        return {y: 0.0 for y in YEARS}
    by = int(base_year or row["base_year"])
    ba = X.series([selector(row)], "ba")
    if s == "restore":
        r = X.real(ba, by)
        return {y: max(r * X.defl[X.I[y]] - ba[X.I[y]], 0.0) / 1000 for y in YEARS}
    if s == "gdp_share":
        sh = ba[X.I[by]] / X.gdp[X.I[by]]
        return {y: (sh * X.gdp[X.I[y]] - ba[X.I[y]]) / 1000 for y in YEARS}
    raise ValueError("%s: unknown stance %r" % (row["stance_id"], s))


def table(X, options=False):
    L = ["| Stance | Program | Position | Status | FY2030-36, $B | FY2036, $B |", "| --- | --- | --- | --- | ---: | ---: |"]
    for r in rows():
        c = cost(r, X)
        pos = r["stance"] + (" %s" % r["base_year"] if r["base_year"] else "") + (" into %s" % r["into"] if r["into"] else "")
        L.append("| %s | %s | %s | %s | %s | %s |" % (r["stance_id"], r["program"], pos, r["status"],
                                                     "—" if c is None else "%.1f" % sum(c.values()),
                                                     "—" if c is None else "%.2f" % c[2036]))
        if options and c is None:
            for opt in ("keep", "restore"):
                o = cost(r, X, opt, 2024)
                L.append("| | | option: %s%s | | %.1f | %.2f |" % (opt, " 2024" if opt == "restore" else "",
                                                                  sum(o.values()), o[2036]))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--options", action="store_true", help="also price keep and restore-to-FY2024 for unstated rows")
    a = ap.parse_args()
    print(table(data(), a.options))


if __name__ == "__main__":
    main()
