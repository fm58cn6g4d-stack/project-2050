#!/usr/bin/env python3
"""hs3_g6_booking.py: the HS3-G6 joint re-estimate in the adopted inputs (DEC-2026-12-17-04, "Keep it broad").

Role: the one place the re-estimate's rows are computed and written (fair financing's
`dossiers/foundations/fair-financing/notes/hs3-g6-joint.md`, parts 4-7; part 7 item 1 is this booking). Status: current.
It books the note's central figures, from `hs3-g6-joint.py` itself, so the booking and the note cannot drift apart:

- **G6, restated to its design.** Gains taxed on the decedent's last return above a per-person floor of $150,000
  (DEC-2026-12-18-01, sized as the smallest round figure that holds B3 at or under 10.5% in every year FY2030-39), beyond
  today's exclusions (the $250,000/$500,000 home exclusion and gifts to charity); family farms and closely held
  businesses deferred while the family keeps them, not forgiven (DEC-2026-12-17-04). Its dollars move to the note's own
  figure, JCT's option 51 (alternative 2) carried to FY2040, times the share of the base above the floor (the note's
  two-group curve), less the plan's larger estate-tax deduction. GX keeps its 15% of it.
- **G6D, the plan's rates on gains taxed at death, under its own label.** HS3's ordinary rate above $1M (the line falling at
  $1M of gains), C18's 2 points and H1b's 1.2 points on the deemed gains of the last return, which no row booked (G6 was
  scored at 23.8% and HS3 is net of G6): $28.8B in FY2040 (19.9-41.3), net of its own 15% overlap haircut, as GX takes
  of G6. Same profile as G6: a half year in FY2030, then individual income tax receipts' growth, GDP's after FY2039.
- **HS3L, HS3 re-estimated on gains realized in life.** With G6 in place and the plan's stack counted, HS3 raises about
  $3.0B in FY2040 (0-10), not $45.0B: this row takes off the difference, -$42.0B in FY2040, so HS3's own row (a health
  financing stream, health_booking.py) stays as written and the health package is not re-solved. The first years follow
  the scorers' timing (part 2 item 7): holders sell before the new rate starts, so the first year after it is negative,
  a quarter of the tenth year's yield (Penn Wharton, 2021: -$4B in the first year against $16B in the tenth, with
  step-up ended), the second half the steady yield (judgment), full from the third. The year before (FY2029, the
  plan's unpriced year) would gain; it is not booked.

Not settled here (DEC-2026-12-17-04): the spousal rule. Deferring the tax to the second death would lower the early years
and is not priced. The household side (D3): HS3L is on HS3's own key, `inv400k`. G6 and G6D carry the heirs' share the
floor leaves: with no floor, heirs below the top fifth pay about 15% of the tax (the capital key, a proxy;
hs3-g6-joint.md part 8); above the floor, the share of the tax on the capital key is heirs_kept / kept (the note's
script), and the rest stays on `death_gains`. The household run (hs3-g6-heirs-memo.md, "The floor") finds B3 at or
under 10.5% in every year while that share is 0.30 or less.

    python3 models/bookings/hs3_g6_booking.py           # the rows and their FY2040 figures
    python3 models/bookings/hs3_g6_booking.py --write   # patch the inputs
    python3 models/bookings/hs3_g6_booking.py --check   # exit 1 if the inputs differ from the rows
"""
import csv
import importlib.util
import json
import os
import sys

OWN = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(OWN, "..", ".."))
HERE = os.path.join(ROOT, "models", "tools")
INPUTS = os.path.join(ROOT, "models", "data", "inputs")
NOTE = os.path.join(ROOT, "dossiers", "foundations", "fair-financing", "notes", "hs3-g6-joint.py")
W = list(range(2030, 2040))
GROW = "rev_individual>gdp"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


J = _load("hs3_g6_joint", NOTE)
WB = _load("work_booking_helpers_hs3", os.path.join(HERE, "work_booking.py"))   # _patch, fiscal()
r = WB.r

# HS3's first years on the scorers' timing (part 2 item 7): FY2030 a quarter of the tenth year's yield, negative
# (Penn Wharton 2021, -$4B against $16B); FY2031 half the steady yield (judgment); full from FY2032.
FIRST_YEAR_OF_TENTH, SECOND_YEAR = -4 / 16, 0.5
LABELS = {
    "G6": ("Tax capital gains at death on the last return above a $150,000 per-person floor, beyond today's exclusions "
           "(DEC-2026-12-17-04; DEC-2026-12-18-01)"),
    "G6D": ("The plan's rates on gains taxed at death: HS3's ordinary rate above $1M, C18's 2 points and H1b's 1.2 points "
            "on the last return's deemed gains, net of a 15% overlap haircut (G6D; DEC-2026-12-17-04)"),
    "HS3L": ("HS3 re-estimated on gains realized in life, with G6 in place and the stack counted: about $3B in FY2040, "
             "not $45B; this row takes off the difference (HS3L; DEC-2026-12-17-04)"),
}
# The rows as booked before this re-estimate (ledger-revenue.csv on main, December 17), $T over FY2030-39: the restatement
# is taken from these, so writing twice gives the same inputs.
G6_BEFORE = {"lo": 0.7, "mid": 0.7, "hi": 0.7}
GX_BEFORE = {"lo": -0.555, "mid": -0.495, "hi": -0.4425}
SOURCE = "dossiers/foundations/fair-financing/notes/hs3-g6-joint.md parts 4-7; models/bookings/hs3_g6_booking.py"
# DEC-2026-12-18-01: the per-person floor, $M of gains at death (hs3-g6-heirs-memo.md, "The floor")
FLOOR_M = 0.15


def heirs_on_capital():
    """The share of G6's and G6D's tax on the capital key (heirs below the top fifth pay 15% of that part)."""
    return r(J.heirs_kept(FLOOR_M) / J.kept(FLOOR_M), 3)


def d3_parts():
    k = heirs_on_capital()
    return f"death_gains {r(1 - k, 3):g}*x; capital {k:g}*x"


def hs3_path():
    """HS3's booked shape FY2030-39 (fiscal-years.csv) and its FY2040 figure (the row's perm), $B."""
    for row in csv.DictReader(open(os.path.join(INPUTS, "fiscal-years.csv"))):
        if row["id"] == "HS3":
            return {y: float(row["y%d" % y]) for y in W}
    raise KeyError("HS3")


def booking():
    F = WB.fiscal()
    B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    g = F.growth_index(B, GROW)
    g6_mid = G6_BEFORE["mid"]
    g6_40 = J.G6_PATH40                                   # the booked G6 row in FY2040 ($91.603B, before GX)
    cases = {c: J.joint(FLOOR_M, c) for c in ("lo", "mid", "hi")}   # (G6 net of GX, rates at death net, HS3 in life)
    # G6 restated: the note's G6 at today's rates, before GX
    g6_new40 = cases["mid"][0] / (1 - J.GX)
    g6_scale = g6_new40 / g6_40
    g6 = {k: r(G6_BEFORE[k] * g6_scale, 4) for k in ("lo", "mid", "hi")}
    dg6 = g6["mid"] - g6_mid
    gx = {k: r(GX_BEFORE[k] - J.GX * dg6, 4) for k in ("lo", "mid", "hi")}
    # G6D on G6's profile: its window total in the ratio of its FY2040 figure to G6's
    g6d = {k: r(g6_mid * cases[k][1] / g6_40, 4) for k in ("lo", "mid", "hi")}
    # HS3L: life minus booked, year by year, on HS3's shape (calibration scales the shape to the ledger's mid)
    hs3 = hs3_path()
    hs3_40 = J.BOOKED["HS3"]
    perm = float([p for p in csv.DictReader(open(os.path.join(INPUTS, "fiscal-profiles.csv")))
                  if p["id"] == "HS3" and p["table"] == "base revenue"][0]["perm"])
    paths, ledger = {}, {}
    for c in ("lo", "mid", "hi"):
        life40 = cases[c][2]
        steady = {y: hs3[y] * life40 / hs3_40 for y in W}
        life = dict(steady)
        life[2030] = FIRST_YEAR_OF_TENTH * steady[2039]
        life[2031] = SECOND_YEAR * steady[2031]
        paths[c] = {y: life[y] - hs3[y] for y in W}
        ledger[c] = sum(paths[c].values()) / 1000
    hs3l_years = [r(paths["mid"][y], 2) for y in W]
    # FY2040: the life part at its FY2040 yield less HS3's FY2040; HS3's own perm gives the same ratio to FY2039
    hs3l_40 = cases["mid"][2] - hs3_40
    hs3l_perm = hs3l_40 / (hs3l_years[-1] * g[2040] / g[2039])   # row_path: FY2039 x perm x growth
    return dict(g6=g6, gx=gx, g6d=g6d, hs3l=dict(lo=r(ledger["lo"], 4), mid=r(ledger["mid"], 4), hi=r(ledger["hi"], 4)),
                hs3l_years=hs3l_years, hs3l_perm=r(hs3l_perm, 6), hs3_perm=perm,
                fy2040=dict(G6=g6_new40, G6_net=cases["mid"][0], G6D=cases["mid"][1], HS3_life=cases["mid"][2],
                            HS3L=hs3l_40, total=sum(cases["mid"]) - J.BOOKED["pair"]),
                ranges={c: sum(cases[c]) - J.BOOKED["pair"] for c in cases})


def rows(b):
    led = [dict(id="G6", option=LABELS["G6"], lo=f"{b['g6']['lo']:g}", mid=f"{b['g6']['mid']:g}", hi=f"{b['g6']['hi']:g}",
                source="Revenue tab (CBO): JCT's option 51, alternative 2, as restated by CRFB; restated to that design "
                       "and carried to FY2040 less the plan's larger estate-tax deduction (" + SOURCE + ")"),
           dict(id="GX", lo=f"{b['gx']['lo']:g}", mid=f"{b['gx']['mid']:g}", hi=f"{b['gx']['hi']:g}"),
           dict(id="G6D", option=LABELS["G6D"], channel="General fund", lo=f"{b['g6d']['lo']:g}",
                mid=f"{b['g6d']['mid']:g}", hi=f"{b['g6d']['hi']:g}", in_base="yes", legal_risk="Low",
                overlap="Net of its own 15% haircut, as GX takes of G6; the spousal rule is not settled",
                source=SOURCE, reaches_middle="no"),
           dict(id="HS3L", option=LABELS["HS3L"], channel="General fund", lo=f"{b['hs3l']['lo']:g}",
                mid=f"{b['hs3l']['mid']:g}", hi=f"{b['hs3l']['hi']:g}", in_base="yes", legal_risk="Low",
                overlap="A re-estimate of HS3, which stays as health_booking.py writes it", source=SOURCE,
                reaches_middle="no")]
    prof = [dict(table="base revenue", id="G6D", kind="", cat="rev_individual", start="", ramp="2", grow=GROW, end="",
                 perm="", fade="", unified_zero="",
                 basis="G6D (DEC-2026-12-17-04): G6's profile, its own base (hs3_g6_booking.py)"),
            dict(table="base revenue", id="HS3L", kind="", cat="rev_individual", start="", ramp="1", grow=GROW, end="",
                 perm=f"{b['hs3l_perm']:.6f}", fade="", unified_zero="",
                 basis="HS3L (DEC-2026-12-17-04): shape in fiscal-years.csv, HS3's less its lifetime yield with the "
                       "scorers' first years; perm fitted so FY2040 is the re-estimate's (hs3_g6_booking.py)")]
    yrs = [{"id": "HS3L", **{f"y{y}": f"{v:g}" for y, v in zip(W, b["hs3l_years"])},
            "note": ("HS3L, HS3 re-estimated on gains realized in life (DEC-2026-12-17-04): the lifetime yield, about $3B "
                     "in FY2040 on HS3's own shape, with FY2030 a quarter of the tenth year's yield, negative, and FY2031 "
                     "half (the scorers' timing), less HS3's booked path; hs3_g6_booking.py; $B")}]
    inc = [dict(id=i, parts=d3_parts()) for i in ("G6", "G6D")]
    return led, prof, yrs, inc


def write(b):
    led, prof, yrs, inc = rows(b)
    WB._patch(os.path.join(INPUTS, "incidence-rows.csv"), inc)
    WB._patch(os.path.join(INPUTS, "ledger-revenue.csv"), led)
    WB._patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prof, match=("table", "base revenue"))
    WB._patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)


def check(b):
    led, prof, yrs, inc = rows(b)
    bad = []
    for fn, want, match in (("incidence-rows.csv", inc, None), ("ledger-revenue.csv", led, None), ("fiscal-profiles.csv", prof, ("table", "base revenue")),
                            ("fiscal-years.csv", yrs, None)):
        have = {(d["id"], d.get(match[0]) if match else None): d for d in csv.DictReader(open(os.path.join(INPUTS, fn)))}
        for w in want:
            d = have.get((w["id"], match[1] if match else None))
            if d is None:
                bad.append(f"{fn}: no row {w['id']}")
                continue
            bad += [f"{fn} {w['id']} {k}: {d.get(k)!r} != {v!r}" for k, v in w.items() if k in d and d[k] != v]
    return bad


if __name__ == "__main__":
    b = booking()
    if "--write" in sys.argv:
        write(b)
        print("inputs patched")
    elif "--check" in sys.argv:
        bad = check(b)
        print("\n".join(bad) or "hs3_g6_booking: the inputs equal the rows")
        sys.exit(1 if bad else 0)
    else:
        print(json.dumps(b, indent=1, default=str))
