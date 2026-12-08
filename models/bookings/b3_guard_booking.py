#!/usr/bin/env python3
"""b3_guard_booking.py: the B3 guard's booking in the adopted inputs, derived from the household model's rule.

Role: the one place INC-1's upper tier (the B3 guard, `DEC-2026-12-06-13`; shape and size `DEC-2026-12-08-05`,
option B; R07-R17 stage 2 batch 10) is turned into the rows that carry its cost and its incidence. Status: current.
It reads the rule (models/tools/household/rules.py, `inc1_upper_tier`, settings in `INC1_UPPER`) on the household
model's 2029 tax units and returns the numbers that models/data/inputs/ (ledger-bills.csv, fiscal-years.csv,
incidence-rows.csv, incidence-phase-in.csv, incidence-keys.csv) hold. `--check` fails if they differ, so a change to
the rule shows up rather than drifting (run-all.sh runs it).

    python3 models/bookings/b3_guard_booking.py           # the rows and the totals
    python3 models/bookings/b3_guard_booking.py --json    # the same as JSON
    python3 models/bookings/b3_guard_booking.py --write   # write them into models/data/inputs/
    python3 models/bookings/b3_guard_booking.py --check   # exit 1 if the inputs differ

What is booked:
- **Cost, by tax year:** the rule's total on the 2029 tax units at full take-up (static), grown with GDP (the band's
  dollar amounts are indexed to prices, pay grows faster; GDP is the sizing's convention, memo part 2), from tax year
  2034 (`first_tax_year`).
- **The budget line, INC-1U** (ledger-bills.csv, rail R1, general fund; outlay, as INC-1's credit): paid in the filing
  season after the tax year, as INC-1's credit is (FY2031 for tax year 2030), so FY2035-39 carry tax years 2034-38 and
  FY2040 tax year 2039. fiscal-years.csv holds the FY2030-39 path; after FY2039 the row grows with GDP
  (fiscal-profiles.csv, perm 1).
- **The household row, INC1U** (incidence-rows.csv, a package row as INC1 is): household years are tax years, so the
  row books tax years 2034-39 (FY2034-39 in D3's years), each year's amount set so that a household's credit grows with
  income per household as the B3 test's line does (`gph`, the sizing's growth); its own profile in
  incidence-phase-in.csv. The amount is the row's own estimate, not a ledger formula: the ledger counts fiscal years
  (one year later). The key, `inc1_upper`, is the rule measured on the 2029 households (keys.csv); its typed shares in
  incidence-keys.csv are the measured shares rounded.
"""
import csv
import io
import json
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
for p in ("models/bookings", "models/tools", "models/tools/financing-protection", "models/tools/household"):
    sys.path.insert(0, os.path.join(ROOT, p))
INPUTS = os.path.join(ROOT, "models", "data", "inputs")
W = list(range(2030, 2040))
LEDGER_ID, ROW_ID, KEY = "INC-1U", "INC1U", "inc1_upper"
# The ledger's range around the static, full-take-up midpoint (judgment): low, take-up and W-2 matching short of full
# (about 85%); high, pay growing faster than the price-indexed band (about 10% more)
RANGE = (0.85, 1.10)


def booking():
    import packages as K
    import health_financing as HF
    import provisions as P
    import rules as RU
    hh = K.Household()
    B = hh.B
    L = B["law"]
    first = RU.INC1_UPPER["first_tax_year"]
    v = {u["tid"]: RU.inc1_upper_tier(u, L) for u in B["units"]}
    c29 = sum(u["weight"] * v[u["tid"]] for u in B["units"]) / 1e9                      # $B, tax year 2029 law
    units_m = sum(u["weight"] for u in B["units"] if v[u["tid"]] > 0) / 1e6
    rb = json.load(open(os.path.join(ROOT, "models", "data", "recovery-budget.json")))
    gdp = {r["year"]: r["gdp_bn"] for r in rb["cases"][rb["adoption"]["selected_architecture_case"]]["rows"]}
    ty = {t: (c29 * gdp[t] / gdp[B["year"]] if t >= first else 0.0) for t in range(2030, 2041)}   # $B by tax year
    fy = {y: ty[y - 1] for y in range(2031, 2041)}                                       # paid the next fiscal year
    fy[2030] = 0.0
    years = [round(fy[y], 2) for y in W]
    mid = round(sum(years) / 1000, 4)
    # Household years: income per household grown as the B3 test grows it (household_distribution.py, the memo's
    # pricer): CBO's series to 2036, then toward the FY2040 scale of health_financing.keys()
    ig40 = HF.keys()[4]["grow"]
    gph = {y: P.per_household("gdp", y, B["year"]) for y in range(2030, 2037)}
    for y in range(2037, 2041):
        gph[y] = gph[2036] * (ig40 / gph[2036]) ** ((y - 2036) / 4)
    n29 = sum(h["weight"] for h in B["households"])
    hh_tn = {y: (c29 * gph[y] * hh.D.HH / n29 / 1000 if y >= first else 0.0) for y in W}
    amount = round(sum(hh_tn.values()), 4)
    shape = [round(hh_tn[y] / sum(hh_tn.values()), 4) for y in W]
    sh, t1 = P.micro_shares(B, "rule:inc1_upper_tier")
    q = _round100(sh)
    return dict(c29_bn=c29, units_m=units_m, tax_years_bn={t: round(x, 2) for t, x in ty.items()}, years=years,
                fy2040_bn=round(fy[2040], 2), ledger=dict(lo=round(mid * RANGE[0], 4), mid=mid, hi=round(mid * RANGE[1], 4)),
                incidence=dict(amount=amount, shape=shape, by_year_tn={y: round(x, 4) for y, x in hh_tn.items()}),
                key=dict(q=q, top1=round(t1, 1), measured=[round(x, 2) for x in sh]))


def _round100(sh):
    """Shares to one decimal that sum to 100 (largest remainder)."""
    t = [x * 10 for x in sh]
    fl = [int(x) for x in t]
    for i in sorted(range(5), key=lambda i: -(t[i] - fl[i]))[:1000 - sum(fl)]:
        fl[i] += 1
    return [f / 10 for f in fl]


def _num(v, nd):
    v = round(v + 0.0, nd) + 0.0
    t = ("%%.%df" % nd) % v
    return t.rstrip("0").rstrip(".") if "." in t else t


def _rows(name):
    return list(csv.DictReader(open(os.path.join(INPUTS, name), newline="", encoding="utf-8")))


def _edit(name, match, update):
    """Rewrite the rows of models/data/inputs/<name> that match(row) with update(row); other lines kept byte for byte."""
    path = os.path.join(INPUTS, name)
    lines = open(path, encoding="utf-8").read().split("\n")
    head = next(csv.reader([lines[0]]))
    hits = 0
    for k, line in enumerate(lines[1:], 1):
        if not line:
            continue
        row = dict(zip(head, next(csv.reader([line]))))
        if match(row):
            update(row)
            buf = io.StringIO()
            csv.writer(buf, lineterminator="").writerow([row[h] for h in head])
            lines[k] = buf.getvalue()
            hits += 1
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    return hits


def expected(b):
    """{(file, id column, id, field): text} as the inputs should hold them."""
    out = {}
    for i, y in enumerate(W):
        out[("fiscal-years.csv", "id", LEDGER_ID, "y%d" % y)] = _num(b["years"][i], 2)
        out[("incidence-phase-in.csv", "id", ROW_ID, "y%d" % y)] = _num(b["incidence"]["shape"][i], 4)
    for k in ("lo", "mid", "hi"):
        out[("ledger-bills.csv", "id", LEDGER_ID, "cost_" + k)] = _num(b["ledger"][k], 4)
    out[("incidence-rows.csv", "id", ROW_ID, "amount")] = _num(b["incidence"]["amount"], 4)
    for i, c in enumerate(("q1", "q2", "q3", "q4", "q5")):
        out[("incidence-keys.csv", "key", KEY, c)] = _num(b["key"]["q"][i], 1)
    out[("incidence-keys.csv", "key", KEY, "top1")] = _num(b["key"]["top1"], 1)
    return out


def write(b):
    for (name, col, rid, field), val in expected(b).items():
        def put(r, field=field, val=val):
            r[field] = val
        assert _edit(name, lambda r, col=col, rid=rid: r[col] == rid, put) == 1, (name, rid)


def check(b):
    bad = []
    cache = {}
    for (name, col, rid, field), val in expected(b).items():
        rows = cache.setdefault(name, {r[col]: r for r in _rows(name)})
        have = rows.get(rid, {}).get(field)
        if have is None or abs(float(have) - float(val)) > 1e-9:
            bad.append("%s %s %s: %s, the rule gives %s" % (name, rid, field, have, val))
    return bad


if __name__ == "__main__":
    b = booking()
    if "--write" in sys.argv:
        write(b)
        print("wrote INC-1U and INC1U into models/data/inputs/ (fiscal-years, ledger-bills, incidence-rows, "
              "incidence-phase-in, incidence-keys)")
    elif "--check" in sys.argv:
        bad = check(b)
        for x in bad:
            print("B3 guard booking:", x)
        print("B3 guard booking: %s" % ("the inputs equal the rule" if not bad else "%d differences; run --write" % len(bad)))
        sys.exit(1 if bad else 0)
    elif "--json" in sys.argv:
        print(json.dumps(b, indent=1))
    else:
        print("rule at 2029 law: $%.2fB, %.1fM tax units paid" % (b["c29_bn"], b["units_m"]))
        print("tax years ($B):", b["tax_years_bn"])
        print("INC-1U by fiscal year FY2030-39 ($B):", b["years"], "| FY2040 $%.1fB" % b["fy2040_bn"])
        print("ledger ($T):", b["ledger"])
        print("INC1U household row: $%.4fT, shape" % b["incidence"]["amount"], b["incidence"]["shape"])
        print("key inc1_upper:", b["key"])
