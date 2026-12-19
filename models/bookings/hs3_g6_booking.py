#!/usr/bin/env python3
"""hs3_g6_booking.py: the HS3-G6 joint re-estimate in the adopted inputs (DEC-2026-12-17-04, "Keep it broad").

Role: the one place the re-estimate's rows are computed and written (fair financing's
`dossiers/foundations/fair-financing/notes/hs3-g6-joint.md`, parts 4-7; part 7 item 1 is this booking). Status: current.
It books the note's central figures, from `hs3-g6-joint.py` itself, so the booking and the note cannot drift apart:

- **G6, restated to its design (option D, DEC-2026-12-18-01).** Gains taxed on the decedent's last return, with:
  a $150,000 per-person floor that shrinks by 50 cents for each dollar of gains above it (gone at $450,000); a surviving
  spouse deferring to the second death on carryover basis (the marital deduction's shape, IRC 2056, with QTIP trusts
  and QDOTs as today), the unused floor and home cap passing to the survivor automatically; a principal residence
  exempt up to $500,000 of gain a person (1997's $250,000 in today's prices, indexed, portable); gifts to charity
  excluded; family farms and closely held businesses deferred while the family keeps them, not forgiven
  (DEC-2026-12-17-04). Its dollars are JCT's option 51 (alternative 2) carried to FY2040, times the share of the base
  D leaves taxed (`hs3-g6-option-d.py`), less the plan's larger estate-tax deduction. GX keeps its 15% of it. The
  deferral is a year shape (fiscal-years.csv): about 64% of the tax is collected in FY2030, 82% by FY2039; after the
  window the collected share keeps rising as survivors die, to 88% by FY2056 (fiscal-after.csv, FY2040-56).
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

The spousal rule is option D's (DEC-2026-12-18-01): gains passing to a spouse are taxed at the second death on carryover
basis, booked as G6 and G6D's year shape. The household side (D3): HS3L is on HS3's own key, `inv400k`. G6 and G6D carry the heirs' share the
floor leaves: with no floor, heirs below the top fifth pay about 15% of the tax (the capital key, a proxy;
hs3-g6-joint.md part 8); under option D the share of the tax on the capital key is the heirs' estates' taxed share over
the base's (`hs3-g6-option-d.py`), and the rest stays on `death_gains`. The household run (hs3-g6-heirs-memo.md,
"Option D") finds B3 at or under 10.5% in every year on D's design. The estate rate step (C35) and the surtax's quarter
point (fiscal_revision.py, SUR3_POINTS) pay for it (DEC-2026-12-18-02).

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
D = _load("hs3_g6_option_d", NOTE.replace("hs3-g6-joint.py", "hs3-g6-option-d.py"))
# DEC-2026-12-18-01: option D as current law would shape it (hs3-g6-heirs-memo.md, "D as current law would shape it")
DESIGN = dict(floor=0.15, rate=0.5, cap=0.5, portable=True)
DEFER = True
WB = _load("work_booking_helpers_hs3", os.path.join(HERE, "work_booking.py"))   # _patch, fiscal()
r = WB.r

# HS3's first years on the scorers' timing (part 2 item 7): FY2030 a quarter of the tenth year's yield, negative
# (Penn Wharton 2021, -$4B against $16B); FY2031 half the steady yield (judgment); full from FY2032.
FIRST_YEAR_OF_TENTH, SECOND_YEAR = -4 / 16, 0.5
LABELS = {
    "G6": ("Tax capital gains at death on the last return: a $150,000 per-person floor phasing out at 50 cents a dollar, "
           "a surviving spouse deferring on carryover basis, the home exempt up to $500,000 of gain a person "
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


def heirs_on_capital():
    """The share of G6's and G6D's tax on the capital key (heirs below the top fifth pay 15% of that part)."""
    return r(D.design(**DESIGN)[2], 3)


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
    dd = D.design(**DESIGN)[0]   # (G6 net of GX, rates at death net) by case, before the deferral's year shape
    pp = D.design(**DESIGN, paid=True)[0]['mid']   # the same as gains tax paid, before any estate-tax deduction
    cases = {c: (dd[c][0], dd[c][1], J.HS3_LIFE[c]) for c in ("lo", "mid", "hi")}   # and HS3 in life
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
    # The spouse's deferral (DEC-2026-12-18-01): G6 and G6D follow G6's profile (a half year in FY2030, then growth)
    # times the share collected each year; their window totals fall by the weighted share. FY2040 is FY2039 x perm
    # (f(2040) / f(2039)) x growth; from FY2041 the share keeps rising as survivors' deferred gains come due, so each
    # year carries f(y) / f(2040) on top (fiscal-after.csv, FY2040-56; Codex review of #730, finding 1). A single perm
    # held the share at FY2040's 82.6% for good, against 88.0% by FY2056.
    defer = None
    if DEFER:
        f = D.deferral_factors()
        shape = {y: (0.5 if y == 2030 else 1.0) * g[y] / g[2030] for y in W}
        w = sum(shape[y] * f[y] for y in W) / sum(shape.values())
        g6 = {k: r(v * w, 4) for k, v in g6.items()}
        g6d = {k: r(v * w, 4) for k, v in g6d.items()}
        dg6 = g6["mid"] - g6_mid
        gx = {k: r(GX_BEFORE[k] - J.GX * dg6, 4) for k in ("lo", "mid", "hi")}
        years = [r(shape[y] * f[y], 5) for y in W]
        defer = dict(years=years, perm=r(f[2040] / f[2039], 6), w=w, f2040=f[2040])
        # fiscal-after.csv: the row's FY2039 (fiscal-model.py, years path: the shape scaled to the ledger's mid,
        # revenue negative) grown with the row's index, times the collected share over FY2039's
        defer["after"] = {}
        for i, mid in (("G6", g6["mid"]), ("G6D", g6d["mid"])):
            out39 = years[-1] * (-mid * 1000 / sum(years))
            defer["after"][i] = {y: r(out39 * f[y] / f[2039] * g[y] / g[2039], 4) for y in range(2040, 2057)}
    return dict(g6=g6, gx=gx, g6d=g6d, defer=defer, hs3l=dict(lo=r(ledger["lo"], 4), mid=r(ledger["mid"], 4), hi=r(ledger["hi"], 4)),
                hs3l_years=hs3l_years, hs3l_perm=r(hs3l_perm, 6), hs3_perm=perm,
                fy2040=dict(G6=g6_new40, G6_net=cases["mid"][0], G6D=cases["mid"][1], HS3_life=cases["mid"][2],
                            G6_paid=pp[0], G6D_paid=pp[1],
                            HS3L=hs3l_40, total=sum(cases["mid"]) - J.BOOKED["pair"]),
                ranges={c: sum(cases[c]) - J.BOOKED["pair"] for c in cases})


# DEC-2026-12-18-02's first step: the estate tax's rate, 45% to 50% (C35, the booked increment; REV-E1). Scored here, not from a
# lever (the registry has none): the plan's estate and gift tax is CBO's February 2026 baseline with the 2025 law's
# change undone (G9 reverses it) plus E1's own increment. The rate rise adds 5/45 statically; reported estates shrink
# with the net-of-tax share (elasticity 0.16, Kopczuk and Slemrod 2001; range 0-0.3); and the gains tax at death, which
# the estate tax deducts, is worth 5 points more as a deduction on the part paid by taxable estates (80%, the note's
# share). The deduction is on the gains tax paid, not on G6's and G6D's revenue, which is already net of the deduction
# at today's rates (Codex review of #730): each is scaled by its FY2040 paid-to-revenue ratio. The result is added to
# C35's window total (ledger-cuts.csv; one figure, its central case).
ESTATE_RATE = (0.45, 0.50)
C35_CHANGE = ("Restore the estate tax at 2009 parameters with a frozen exemption (REV-E1), increment beyond G9, at a 50% "
              "rate, not 45% (DEC-2026-12-18-02; scored in hs3_g6_booking.py)")
ESTATE_ELASTICITY = {"lo": 0.3, "mid": 0.16, "hi": 0.0}
E1_BEFORE = {"lo": 0.15, "mid": 0.15, "hi": 0.15}   # C35 as booked before the step, $T FY2030-39
CBO_DETAIL = os.path.join(ROOT, "models", "data", "budget", "receipts", "cbo_budget_revenue_detail_annual_fy_2026-02.csv")


Y_ALL = range(2030, 2057)
# The profiles the rows had before this booking (fiscal-profiles.csv on main): GX's flat ramp on individual income tax
# receipts, G6's two-year ramp, C35's GDP plus 2 points (ASM-PROF-ESTATE).
PROF_BEFORE = {"G6": dict(start=2030, ramp=2, grow="rev_individual>gdp"),
               "GX": dict(start=2030, ramp=1, grow="rev_individual"),
               "C35": dict(start=2030, ramp=1, grow="gdp+2.0")}


def _profile_path(F, B, mid10, rid):
    return F._row_path(B, mid10, PROF_BEFORE[rid])


def _years_after(b, rid, mid):
    """A row on its years shape (the window scaled to the ledger's mid, revenue negative) and its fiscal-after.csv years."""
    yrs = b["defer"]["years"]
    out = {y: v * (-mid * 1000 / sum(yrs)) for y, v in zip(W, yrs)}
    out.update(b["defer"]["after"][rid])
    return out


def estate_step(b):
    F = WB.fiscal()
    B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    gdp = {y: B[y]["gdp"] for y in Y_ALL}
    cbo = {}
    for row in csv.DictReader(open(CBO_DETAIL)):
        if row["variable"] in ("rev_estate_gift", "chg_rev_leg_estate_gift"):
            cbo.setdefault(int(row["date"][2:]), {})[row["variable"]] = float(row["value"])
    pre = {y: cbo[y]["rev_estate_gift"] - cbo[y]["chg_rev_leg_estate_gift"] for y in range(2030, 2036)}
    share = pre[2035] / gdp[2035]                                  # held as a share of GDP after FY2035
    for y in range(2036, 2057):
        pre[y] = share * gdp[y]
    # E1's increment by year as booked: C35's window total before the step on its own profile (Codex review of #730)
    e1 = {y: -v for y, v in _profile_path(F, B, -E1_BEFORE["mid"], "C35").items() if y in Y_ALL}
    r0, r1 = ESTATE_RATE
    f40 = b["fy2040"]
    p6, p6d = f40["G6_paid"] / f40["G6_net"], f40["G6D_paid"] / f40["G6D"]   # paid over revenue, FY2040
    # death-gains tax paid by year: G6 (net of GX) and G6D on their booked paths, each scaled to what is paid
    p_g6, p_g6d = _years_after(b, "G6", b["g6"]["mid"]), _years_after(b, "G6D", b["g6d"]["mid"])
    dg = {y: -(p_g6[y] * (1 - J.GX) * p6 + p_g6d[y] * p6d) for y in Y_ALL}
    out = {}
    for c, el in ESTATE_ELASTICITY.items():
        gain = r1 / r0 * ((1 - r1) / (1 - r0)) ** el - 1
        yearly = {y: gain * (pre[y] + e1[y]) - (r1 - r0) * 0.8 * dg[y] for y in Y_ALL}
        out[c] = dict(window=sum(yearly[y] for y in W) / 1000, fy2040=yearly[2040], gain=gain, yearly=yearly)
    return out


def shaped_paths(b):
    """GX and C35 by year, FY2030-56, as fiscal-model.py's paths (billions, a saving negative), so each change books on
    its own annual path (Codex review of #730):
    - GX: its profile path before this booking, less 15% of G6's change by year (G6's new path, the years shape and
      fiscal-after.csv, against its old profile path), not the window change spread on GX's flat ramp;
    - C35: its profile path before the step (E1, GDP plus 2 points), plus the 50% step's own scored amounts by year."""
    F = WB.fiscal()
    B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    g6_old = _profile_path(F, B, -G6_BEFORE["mid"], "G6")
    g6_new = _years_after(b, "G6", b["g6"]["mid"])
    gx_old = _profile_path(F, B, -GX_BEFORE["mid"], "GX")
    gx = {y: gx_old[y] - J.GX * (g6_new[y] - g6_old[y]) for y in Y_ALL}
    c35_old = _profile_path(F, B, -E1_BEFORE["mid"], "C35")
    step = estate_step(b)["mid"]["yearly"]
    c35 = {y: c35_old[y] - step[y] for y in Y_ALL}
    return dict(GX=gx, C35=c35)

def rows(b):
    led = [dict(id="G6", option=LABELS["G6"], lo=f"{b['g6']['lo']:g}", mid=f"{b['g6']['mid']:g}", hi=f"{b['g6']['hi']:g}",
                source="Revenue tab (CBO): JCT's option 51, alternative 2, as restated by CRFB; restated to that design "
                       "and carried to FY2040 less the plan's larger estate-tax deduction (" + SOURCE + ")"),
           dict(id="GX", lo=f"{b['gx']['lo']:g}", mid=f"{b['gx']['mid']:g}", hi=f"{b['gx']['hi']:g}"),
           dict(id="G6D", option=LABELS["G6D"], channel="General fund", lo=f"{b['g6d']['lo']:g}",
                mid=f"{b['g6d']['mid']:g}", hi=f"{b['g6d']['hi']:g}", in_base="yes", legal_risk="Low",
                overlap="Net of its own 15% haircut, as GX takes of G6; the spouse's deferral is its year shape (DEC-2026-12-18-01)",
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
    prov, prov_phase = [], []
    if b.get("defer"):
        perm = f"{b['defer']['perm']:.6f}"
        for i in ("G6", "G6D"):
            yrs.append({"id": i, **{f"y{y}": f"{v:g}" for y, v in zip(W, b["defer"]["years"])},
                        "note": (f"{i}: G6's profile times the share collected with the spouse's deferral "
                                 "(DEC-2026-12-18-01; hs3-g6-option-d.py deferral_factors); scaled to the ledger")})
        prof = [p for p in prof if p["id"] != "G6D"]
        for i in ("G6", "G6D"):
            prof.append(dict(table="base revenue", id=i, kind="", cat="rev_individual", start="", ramp="1", grow=GROW,
                             end="", perm=perm, fade="", unified_zero="",
                             basis=f"{i} (DEC-2026-12-17-04; DEC-2026-12-18-01): shape in fiscal-years.csv, the spouse's "
                                   "deferral; perm the FY2040 share collected over FY2039's; FY2040-56 in fiscal-after.csv, "
                                   "the share still rising (hs3_g6_booking.py)"))
            prov.append(dict(id=i, method="years", ramp="1", continues_after_2039=perm,
                             asm_ids="ASM-WINDOW ASM-SIGN ASM-INCREMENT ASM-CALIB-MID ASM-PROF-YEARS"))
    if b.get("defer"):
        f = D.deferral_factors()
        for i in ("G6", "G6D"):
            prov_phase.append({"id": i, "method": "norm", "same_as": "",
                               **{f"y{y}": f"{f[y] / f[2039]:.4f}" for y in W},
                               "note": ("hs3_g6_booking.py: the share collected with the spouse's deferral "
                                        "(DEC-2026-12-18-01) over FY2039's, as the memo's household runs read it")})
    after, perms = [], {}
    if b.get("defer"):
        for i in ("G6", "G6D"):
            after.append({"id": i, **{f"y{y}": f"{v:g}" for y, v in b["defer"]["after"][i].items()},
                          "note": (f"{i} after the window with the spouse's deferral (DEC-2026-12-18-01): FY2039 grown with "
                                   "the row's index, times the share collected over FY2039's, which rises from 82.6% in "
                                   "FY2040 to 88.0% in FY2056 as survivors' deferred gains come due (hs3-g6-option-d.py "
                                   "deferral_factors; Codex review of #730, finding 1). hs3_g6_booking.py; $B, revenue "
                                   "negative")})
    est = estate_step(b)["mid"]["window"]
    cuts = [dict(id="C35", change=C35_CHANGE, saves_tn=f"{r(E1_BEFORE['mid'] + est, 4):g}")]
    if b.get("defer"):
        sp = shaped_paths(b)
        notes = {"GX": ("GX on its own path (Codex review of #730): its profile path before booking 3 (a flat ramp on individual "
                        "income tax receipts) less 15% of G6's change by year, G6's new path against its old profile; "
                        "hs3_g6_booking.py shaped_paths(); $B, revenue negative"),
                 "C35": ("C35 on its own path (Codex review of #730): E1's increment on its profile (GDP plus 2 points, "
                         "ASM-PROF-ESTATE) plus the 50% step's scored amounts by year (DEC-2026-12-18-02); "
                         "hs3_g6_booking.py shaped_paths(); $B, a saving negative")}
        for i in ("GX", "C35"):
            p = sp[i]
            yrs.append({"id": i, **{f"y{y}": f"{r(p[y], 4):g}" for y in W}, "note": notes[i] + " (window)"})
            after.append({"id": i, **{f"y{y}": f"{r(p[y], 4):g}" for y in range(2040, 2057)}, "note": notes[i]})
            perm = f"{r(p[2040] / p[2039], 6):.6f}"
            prov.append(dict(id=i, method="years", ramp="1", continues_after_2039=perm))
            perms[i] = perm
    # GX's and C35's perms in fiscal-profiles.csv equal their specs' (test_provisions.py); fiscal-after.csv sets the years
    prof_other = [dict(table="base revenue", id="GX", perm=perms["GX"]), dict(table="option", id="C35", perm=perms["C35"])] if perms else []
    return led, prof + prof_other, yrs, inc, prov, cuts, prov_phase, after


def write(b):
    led, prof, yrs, inc, prov, cuts, phase, after = rows(b)
    WB._patch(os.path.join(INPUTS, "fiscal-after.csv"), after)
    WB._patch(os.path.join(INPUTS, "incidence-rows.csv"), inc)
    WB._patch(os.path.join(INPUTS, "incidence-phase-in.csv"), phase)
    WB._patch(os.path.join(INPUTS, "ledger-cuts.csv"), cuts)
    WB._patch(os.path.join(ROOT, "models", "data", "budget", "provisions.csv"), prov)
    WB._patch(os.path.join(INPUTS, "ledger-revenue.csv"), led)
    for t in ("base revenue", "option"):
        WB._patch(os.path.join(INPUTS, "fiscal-profiles.csv"), [p for p in prof if p["table"] == t], match=("table", t))
    WB._patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)


def check(b):
    led, prof, yrs, inc, prov, cuts, phase, after = rows(b)
    bad = []
    for fn, want, match in (("fiscal-after.csv", after, None), ("incidence-rows.csv", inc, None), ("incidence-phase-in.csv", phase, None), ("ledger-cuts.csv", cuts, None), ("../budget/provisions.csv", prov, None), ("ledger-revenue.csv", led, None), ("fiscal-profiles.csv", [p for p in prof if p["table"] == "base revenue"], ("table", "base revenue")), ("fiscal-profiles.csv", [p for p in prof if p["table"] == "option"], ("table", "option")),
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
