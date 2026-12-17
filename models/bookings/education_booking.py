#!/usr/bin/env python3
"""education_booking.py: the education dossier's booking in the adopted inputs (stage I step I-4).

Role: the one place the education rows, the education fund's booked component paths, year shapes, perms and
ten-year amounts are computed (dossiers/agenda/education/6-cost.md part 8; the L2 milestone review's list "What must
happen before booking", `review-milestone.md`). Status: current. It returns the numbers that
models/tools/recovery-budget/assumptions.json (education_components), models/data/inputs/ (ledger-bills.csv,
ledger-revenue.csv, fiscal-years.csv, fiscal-profiles.csv, fiscal-after.csv) and models/data/budget/provisions.csv
hold; test_fiscal_education.py checks that the inputs equal them.

    python3 models/tools/education_booking.py            # the rows, the totals and IDEA's growth sensitivity
    python3 models/tools/education_booking.py --json     # the same as JSON
    python3 models/tools/education_booking.py --write    # patch the inputs

What is booked ($ billion by federal fiscal year, a cost positive):
- The education fund (assumptions.json, each component's `path_bn`):
  * IDEA (EDU-2.01): the statute states a share of average per-pupil spending (APPE) times children served, so the
    booked share path (memo 1 A, DEC-2026-12-14-01: about 21% in FY2032, 27% from FY2033, 28% by FY2040) is held
    and the base grows with nominal GDP (review B-1). Base = APPE x children served; APPE follows GDP per child and
    children served follow the child population at a steady identification rate, so the base follows GDP. FY2024's
    base is $14.2B / 10.9% [EV-EDU-010]. The share is the booked dollars over that base grown 2.5% a year
    (memo 1's own assumption), read from the frozen pre-booking paths (education_before_booking.json), and held at
    its FY2040 level after FY2040, where the stated path ends (the review's reading). 2.5% and
    4.5% are reported beside it (SENSITIVITY), not booked. No year falls below the one before (point 6).
  * Title I (EDU-1.01): the booked path, never below the prior year (point 6; removes the FY2033-34 dip).
  * Staff (EDU-4.01, 4.02): replaces the FY2030-32 grants (teacher and para_mental, now zero in every year) with the
    hard-to-staff supplement, $5,000 for 1.9 million full-time equivalents from school year 2030-31 (FY2031), and
    $1B of mental-health grants, both grown with wages (3.5% a year, the ECI proxy), permanent.
- Ledger rows:
  * EDU-8 (existing row, held at zero by P4 row 8): EDU-8.02 ($0.9B), EDU-10.01 ($0.5B), EDU-10.02 ($0.3B) from
    FY2030, grown with GDP (review D-2: one row, none added beside AI-1).
  * EDU-5.02 (new): Pell's discretionary base kept whole, CBO's February 2026 Pell baseline year by year, the net
    shortfall with 2026 budget authority inflated (CBO's discretionary convention), FY2030-36, carried on with the
    same table's growth rates (program cost +0.6% a year, funding +2.0%) to FY2050 (review D-3).
  * EDU-5.04 (new): free community college, last-dollar (DEC-2026-12-16-03): the federal 75% of the in-district
    tuition and fees left after Pell and other grant aid. The first-dollar match (the federal 75% for every
    full-time-equivalent student, $14B in FY2031, 0.035% of GDP) times LAST_DOLLAR, the share of community college
    tuition grant aid does not already cover: 42% (Urban Institute, full-time community college students, 2015-16:
    52% already have tuition covered, the rest pay $3,590 of $4,866 net of grants; EV-EDU-315), 48% for all public
    colleges (Georgetown CEW, EV-EDU-316) at the high end. From FY2031.
  * EDU-5.05 (new, base revenue): the $500 credit for dependent students, $2B a year from FY2030, flat in dollars
    (not indexed, as the old credit was not) through FY2050.
  * EDU-5.06 (new): Workforce Pell's looser test, 0.001% of GDP from FY2031.
  * EDU-6 (new): the successor department's transition, $1B once, spread over FY2030-35 (review C-1).
  * EDU-10.03 (new): the evaluation set-aside, a fixed $300M a year from FY2031, grown with nominal GDP, added on top
    of every row (education memo 7 B, DEC-2026-12-17-01, replacing memo 6 C's 0.5% of each of the six major rows,
    DEC-2026-12-14-07). No row gives anything up: Title I and the staff supplement no longer reserve 0.5% inside their
    national amounts, and IDEA, meals, Pell's increment and the community-college match are not cut. IES runs the same
    pre-registered evaluation of each of the six rows.
- Not booked here: LAB-9's higher education award (review D-1) is booked in the work dossier's own path
  (dossiers/work/tools/work_path.py, _civic_per), where LAB-9's cost reads it, so work_booking.py carries it.
"""
import csv
import importlib.util
import io
import json
import os
import sys

HERE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
OWN = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
INPUTS = os.path.join(ROOT, "models", "data", "inputs")
ASSUMPTIONS = os.path.join(HERE, "recovery-budget", "assumptions.json")
BEFORE = os.path.join(OWN, "education_before_booking.json")
W = list(range(2030, 2040))
FUND_YEARS = list(range(2030, 2057))
AFTER_YEARS = list(range(2040, 2051))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


WB = _load("work_booking_helpers_edu", os.path.join(HERE, "work_booking.py"))   # _patch, perm_for, fiscal(), r()
r = WB.r

# IDEA (review B-1): FY2024's base, $14.2B at 10.9% of APPE [EV-EDU-010]; the booked share is over that base grown
# 2.5% a year (memo 1); the booked base grows with nominal GDP.
IDEA_FY2024_BN, IDEA_FY2024_SHARE, MEMO_GROWTH = 14.2, 0.109, 0.025
SENSITIVITY = (0.025, 0.045)
# Staff (EDU-4.01, 4.02; 6-cost.md part 3): 1.9 million FTE x $5,000 plus $1B, in school year 2030-31 (FY2031)
STAFF_FTE_M, STAFF_PAY, MENTAL_BN, WAGE_G = 1.9, 5000, 1.0, 0.035
# CBO, Pell Grant Program baseline projections, February 2026 (SRC-6590, EV-EDU-314), Table 4, $ million: program
# cost for the $6,335 discretionary maximum; 2026 budget authority inflated; available mandatory authority.
CBO_COST = {2030: 36055, 2031: 36285, 2032: 36516, 2033: 36748, 2034: 36981, 2035: 37178, 2036: 37376}
CBO_BA_INFL = {2030: 24498, 2031: 24992, 2032: 25487, 2033: 25981, 2034: 26498, 2035: 27015, 2036: 27554}
CBO_BA_FLAT = 22475
CBO_MAND = 1236
CC_SHARE, CC_START = 0.035, 2031          # % of GDP, first-dollar (6-cost.md part 1; review W-2's cross-check)
LAST_DOLLAR, LAST_DOLLAR_HI = 0.42, 0.48   # share left after grants (EV-EDU-315; EV-EDU-316 high), DEC-2026-12-16-03
WP_SHARE, WP_START = 0.001, 2031
CREDIT_BN = 2.0
TRANSITION = [0.1, 0.25, 0.25, 0.1, 0.1, 0.2, 0, 0, 0, 0]   # FY2030-39: re-designation FY2031, training FY2032,
                                                            # early learning FY2035 (EDU-6.01, 6.05); $1B in all
AI_RESEARCH_BN = 0.9 + 0.5 + 0.3       # EDU-8.02, 10.01, 10.02 in FY2030 dollars
EVAL_BN, EVAL_START = 0.3, 2031     # EDU-10.03: $300M in FY2031, grown with GDP (memo 7 B, DEC-2026-12-17-01)


def baseline():
    F = WB.fiscal()
    B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    gdp = {}
    for row in csv.DictReader(open(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))):
        gdp[int(row["year"])] = float(row["gdp"])
    return F, B, gdp, F.growth_index(B, "cpi")


def before():
    d = json.load(open(BEFORE))
    return {k: {int(y): v for y, v in d[k].items()} for k in ("idea", "title_i", "meals")}


def hold_harmless(path):
    out, prev = {}, None
    for y in sorted(path):
        v = path[y] if prev is None else max(path[y], prev)
        out[y] = v
        prev = v
    return out


def idea_path(gdp, growth=None):
    """IDEA's dollars: the booked share path times a base grown at `growth` (None: nominal GDP), held harmless."""
    b = before()["idea"]
    base24 = IDEA_FY2024_BN / IDEA_FY2024_SHARE
    out = {}
    for y in FUND_YEARS:
        ys = min(y, 2040)   # the stated path ends at about 28% by FY2040; the share is held there after (review B-1)
        share = b[ys] / (base24 * (1 + MEMO_GROWTH) ** (ys - 2024))
        base = base24 * (gdp[y] / gdp[2024] if growth is None else (1 + growth) ** (y - 2024))
        out[y] = share * base
    return hold_harmless(out)


def idea_shares(gdp):
    b = before()["idea"]
    base24 = IDEA_FY2024_BN / IDEA_FY2024_SHARE
    return {y: b[min(y, 2040)] / (base24 * (1 + MEMO_GROWTH) ** (min(y, 2040) - 2024))
            for y in (2030, 2032, 2033, 2040, 2056)}


def staff_path():
    return {y: 0.0 if y < 2031 else (STAFF_FTE_M * STAFF_PAY / 1000 + MENTAL_BN) * (1 + WAGE_G) ** (y - 2031)
            for y in FUND_YEARS}


def pell_shortfall(flat=False):
    """EDU-5.02: CBO's net shortfall FY2030-36, then the table's own growth rates, $B, FY2030-2056."""
    gc = (CBO_COST[2036] / CBO_COST[2030]) ** (1 / 6) - 1
    gi = (CBO_BA_INFL[2036] / CBO_BA_INFL[2030]) ** (1 / 6) - 1
    out = {}
    for y in FUND_YEARS:
        cost = CBO_COST.get(y, CBO_COST[2036] * (1 + gc) ** (y - 2036))
        ba = CBO_BA_FLAT if flat else CBO_BA_INFL.get(y, CBO_BA_INFL[2036] * (1 + gi) ** (y - 2036))
        out[y] = max(0.0, cost - ba - CBO_MAND) / 1000
    return out


def edu5_path(cpi):
    """EDU-5's booked path (fiscal-years.csv FY2030-39, then CPI as its profile grows it)."""
    for row in csv.DictReader(open(os.path.join(INPUTS, "fiscal-years.csv"))):
        if row["id"] == "EDU-5":
            v = {2030 + k: float(row[f"y{2030 + k}"]) for k in range(10)}
    for y in range(2040, 2057):
        v[y] = v[2039] * cpi[y] / cpi[2039]
    return v


def fund_paths(gdp):
    b = before()
    return {"idea": idea_path(gdp), "title_i": hold_harmless(b["title_i"]), "staff": staff_path()}


def booking():
    F, B, gdp, cpi = baseline()
    share = lambda s, start: {y: (s / 100 * gdp[y] if y >= start else 0.0) for y in FUND_YEARS}  # noqa: E731
    grow = lambda v0, start: {y: (v0 * gdp[y] / gdp[start] if y >= start else 0.0) for y in FUND_YEARS}  # noqa
    fund = fund_paths(gdp)
    cc = share(CC_SHARE * LAST_DOLLAR, CC_START)
    evaluation = grow(EVAL_BN, EVAL_START)
    paths = {
        "EDU-8": grow(AI_RESEARCH_BN, 2030),
        "EDU-5.02": pell_shortfall(),
        "EDU-5.04": cc,
        "EDU-5.05": {y: CREDIT_BN for y in FUND_YEARS},
        "EDU-5.06": share(WP_SHARE, WP_START),
        "EDU-6": {y: (TRANSITION[y - 2030] if y < 2040 else 0.0) for y in FUND_YEARS},
        "EDU-10.03": evaluation,
    }
    # rows whose post-2039 path is written out year by year (fiscal-after.csv): the others grow with GDP from FY2040
    after = {"EDU-5.02", "EDU-5.05", "EDU-10.03"}
    years, perms, ledger, fy2040, post = {}, {}, {}, {}, {}
    for rid, p in paths.items():
        years[rid] = [r(p[y], 4) for y in W]
        fy2040[rid] = p[2040]
        perms[rid] = 0.0 if rid == "EDU-6" else WB.perm_for(F, B, years[rid][9], p[2040])
        if rid in after:
            post[rid] = [r(p[y], 4) for y in AFTER_YEARS]
        mid = sum(years[rid]) / 1000
        lo, hi = {"EDU-5.02": (sum(pell_shortfall()[y] for y in W) * 0.85 / 1000,
                               sum(pell_shortfall(flat=True)[y] for y in W) / 1000),
                  "EDU-5.04": (mid * 0.7, mid * LAST_DOLLAR_HI / LAST_DOLLAR * 1.2),
                  "EDU-5.05": (mid * 0.5, mid * 1.5),
                  "EDU-6": (mid * 0.5, mid * 2.0)}.get(rid, (mid * 0.8, mid * 1.2))
        ledger[rid] = (r(lo, 4), r(mid, 4), r(hi, 4))
    sens = {}
    for g in (None,) + SENSITIVITY:
        p = idea_path(gdp, g)
        sens["gdp" if g is None else f"{g:.3f}"] = {y: r(p[y], 2) for y in (2030, 2033, 2040, 2050, 2056)}
    totals = dict(window_tn=sum(ledger[k][1] for k in ledger if k != "EDU-5.05") + ledger["EDU-5.05"][1],
                  fy2040_ledger_bn=sum(fy2040.values()),
                  fund_fy2040_bn={k: r(v[2040], 2) for k, v in fund.items()})
    return dict(fund={k: {str(y): r(v[y], 4) for y in FUND_YEARS} for k, v in fund.items()},
                years=years, perms=perms, ledger=ledger, fy2040=fy2040, after=post, sensitivity=sens,
                shares=idea_shares(gdp), totals=totals)


# ---------------------------------------------------------------------------------------------------------------
# Writing the inputs
NOTE_Y = "education_booking.py: the education booking (dossiers/agenda/education/6-cost.md part 8), $B by federal fiscal year"
NOTE_L = "Education booking (dossiers/agenda/education/6-cost.md part 8; education_booking.py)"
ASM_YEARS = "ASM-WINDOW ASM-SIGN ASM-INCREMENT ASM-CALIB-MID ASM-PROF-YEARS ASM-GDP-PATH"
NEW = {
    "EDU-5.02": ("Pell's discretionary maximum kept whole (EDU-5.02), CBO's February 2026 Pell baseline", "R2", "out_other_mandatory"),
    "EDU-5.04": ("Free community college, last-dollar: the federal-state match, 75% federal, of tuition left after grant aid (EDU-5.04)", "R2", "out_other_mandatory"),
    "EDU-5.06": ("Workforce Pell's looser earnings test (EDU-5.06)", "R2", "out_other_mandatory"),
    "EDU-6": ("The Department of Education and Opportunity: the transition, once (EDU-6.01 to 6.05)", "APPROPS", "out_disc_nondefense"),
    "EDU-10.03": ("Pre-registered independent evaluation of the six major education rows, a fixed $300M a year from FY2031 grown with GDP (EDU-10.03)", "R2", "out_other_mandatory"),
}
REVENUE = {"EDU-5.05": ("The $500 credit for dependent students aged 19-23 (EDU-5.05)", "rev_individual")}
EDU5_LABEL = ("Higher education: Pell maximum to $9,500, indexed, increment mandatory; repayment fixed at the bottom "
              "(no payment below 150% of poverty, 20 years for undergraduate loans, automatic enrollment from tax "
              "records) and the PSLF employer rule written out (EDU-5.01, 5.03)")


def _csv_line(cols, d):
    o = io.StringIO()
    csv.writer(o, lineterminator="").writerow([d.get(c, "") for c in cols])
    return o.getvalue()


def _patch_specs(b):
    fn = os.path.join(ROOT, "models", "data", "budget", "provisions.csv")
    raw = open(fn, encoding="utf-8").read().split("\n")
    cols = next(csv.reader([raw[0]]))
    for n_, text in enumerate(raw[1:], start=1):
        if not text.strip():
            continue
        d = dict(zip(cols, next(csv.reader([text]))))
        if d["table"] != "bill":
            continue
        if d["id"] == "EDU-5":
            d["label"] = EDU5_LABEL
            raw[n_] = _csv_line(cols, d)
        elif d["id"] == "EDU-8":
            d["method"] = "years"
            d["ramp"] = "1"
            d["continues_after_2039"] = f"{b['perms']['EDU-8']:.6f}"
            toks = [t for t in d["asm_ids"].split() if t not in ("ASM-PROF-DEFAULT", "ASM-PROF-RAMP", "ASM-PROF-YEARS")]
            toks.insert(toks.index("ASM-CALIB-MID") + 1, "ASM-PROF-YEARS")
            d["asm_ids"] = " ".join(toks)
            if "education booking" not in d["notes"]:
                d["notes"] += (" | Year shape from the education booking (fiscal-years.csv; EDU-8.02, 10.01, 10.02, "
                               "$1.7B from FY2030 grown with GDP; dossiers/agenda/education/6-cost.md part 8)")
            raw[n_] = _csv_line(cols, d)
    open(fn, "w", encoding="utf-8").write("\n".join(raw))
    new = []
    for rid, (label, rail, cat) in NEW.items():
        appr = rail == "APPROPS"
        kind = (dict(kind="discretionary", vehicle="regular_appropriations", vehicle_source="ledger rail APPROPS",
                     appropriation="annual", budget_authority="spendout", spendout_group="nondefense",
                     asm=ASM_YEARS + " ASM-SPENDOUT ASM-SPENDOUT-NORM ASM-BA-LEADS-OUTLAYS") if appr else
                dict(kind="mandatory", vehicle="reconciliation", vehicle_source="ledger rail R2",
                     appropriation="direct_spending", budget_authority="outlays", spendout_group="",
                     asm=ASM_YEARS + " ASM-BA-EQUALS-OUTLAYS"))
        end = "2035" if rid == "EDU-6" else ""
        new.append(dict(id=rid, table="bill", parent="", label=label, in_model="yes", category=cat,
                        kind=kind["kind"], vehicle=kind["vehicle"], vehicle_source=kind["vehicle_source"],
                        appropriation=kind["appropriation"], budget_authority=kind["budget_authority"],
                        spendout_group=kind["spendout_group"], method="years", start="2030", ramp="1",
                        indexation="gdp", indexation_basis="model", expiry=end or "none",
                        expiry_basis="stated" if end else "model", continues_after_2039=f"{b['perms'][rid]:.6f}",
                        fade="0.0", unified="same", asm_ids=kind["asm"],
                        notes="Profile: the education booking's path (fiscal-years.csv"
                              + (", fiscal-after.csv" if rid in b["after"] else "")
                              + "; dossiers/agenda/education/6-cost.md part 8)"))
    for rid, (label, cat) in REVENUE.items():
        new.append(dict(id=rid, table="base_revenue", parent="", label=label, in_model="yes", category=cat,
                        kind="revenue", vehicle="unknown", vehicle_source="", appropriation="none",
                        budget_authority="none", spendout_group="", method="years", start="2030", ramp="1",
                        indexation="gdp", indexation_basis="model", expiry="none", expiry_basis="model",
                        continues_after_2039=f"{b['perms'][rid]:.6f}", fade="0.0", unified="same", asm_ids=ASM_YEARS,
                        notes="Profile: the education booking's path (fiscal-years.csv, fiscal-after.csv; "
                              "dossiers/agenda/education/6-cost.md part 8) | Booked on the general fund in the base"))
    WB._patch(fn, new, key="id", match=None)


def write_assumptions(b):
    A = json.load(open(ASSUMPTIONS))
    comp = A["education_components"]
    basis = {
        "idea": ("Education booking (stage I step I-4, review B-1): the booked share of APPE (memo 1 A, "
                 "DEC-2026-12-14-01) on a base of APPE x children served grown with nominal GDP from FY2024's $14.2B "
                 "at 10.9% [EV-EDU-010], held harmless (point 6); written by education_booking.py, which reads the "
                 "share path from the pre-booking paths (models/bookings/education_before_booking.json)"),
        "title_i": ("Education booking (stage I step I-4): the booked path never below the prior year (EDU-1.01, "
                    "point 6, DEC-2026-12-14-08), removing the FY2033-34 dip; written by education_booking.py"),
        "staff": ("Education booking (stage I step I-4): EDU-4.01's supplement ($5,000 for 1.9 million FTE from "
                  "school year 2030-31) and EDU-4.02's mental-health grants ($1B), grown 3.5% a year (the ECI proxy), "
                  "permanent (memo 2 B, DEC-2026-12-14-02; 6-cost.md part 3); replaces the FY2030-32 teacher and "
                  "para_mental grants; written by education_booking.py"),
    }
    for k in ("idea", "title_i"):
        comp[k]["path_bn"] = b["fund"][k]
        comp[k]["booking_basis"] = basis[k]
    staff = {"path_bn": b["fund"]["staff"], "current_law_bn": 0, "base_year": 2026, "legacy_ids": [],
             "basis": basis["staff"]}
    for k in ("teacher", "para_mental"):
        comp[k]["held_from"] = 2030
        comp[k]["booking_basis"] = ("Education booking (stage I step I-4): zero in every year, replaced by the staff "
                                    "component (EDU-4.01, 4.02; memo 2 B, DEC-2026-12-14-02)")
    # keep the key order: staff after para_mental
    newc = {}
    for k, v in comp.items():
        if k == "staff":
            continue
        newc[k] = v
        if k == "para_mental":
            newc["staff"] = staff
    A["education_components"] = newc
    open(ASSUMPTIONS, "w").write(json.dumps(A, indent=2) + "\n")


def write_inputs(b):
    led, prof, prev, yrs, aft, rev = [], [], [], [], [], []
    for rid, (lo, mid, hi) in b["ledger"].items():
        if rid in REVENUE:
            label, cat = REVENUE[rid]
            rev.append(dict(id=rid, option=label, channel="General fund", lo=f"{-hi:g}", mid=f"{-mid:g}",
                            hi=f"{-lo:g}", in_base="yes", legal_risk="Low", overlap="",
                            source="dossiers/agenda/education/6-cost.md part 8; education_booking.py",
                            reaches_middle="yes"))
            prev.append(dict(table="base revenue", id=rid, cat=cat, ramp="1", grow="gdp",
                             perm=f"{b['perms'][rid]:.6f}",
                             basis="The education booking's path (fiscal-years.csv, then fiscal-after.csv to FY2050)"))
        else:
            row = dict(id=rid, cost_lo=f"{lo:.4f}", cost_mid=f"{mid:.4f}", cost_hi=f"{hi:.4f}", basis="estimate",
                       note=NOTE_L)
            if rid in NEW:
                label, rail, cat = NEW[rid]
                row.update(legacy_id="—", bill=label, domain="Education", source="dossiers/agenda/education/6-cost.md",
                           rail=rail, channel="General fund", own_revenue_mid="0", floor_days="0", felt_months="12",
                           durability="70", target="2029-summer")
            else:
                cat = "out_disc_nondefense"
                row["note"] = NOTE_L + "; held at zero until designed by P4 row 8 (DEC-2026-12-06-02) before it"
            led.append(row)
            prof.append(dict(table="bill", id=rid, cat=cat, ramp="1", grow="gdp", end="2035" if rid == "EDU-6" else "",
                             perm=f"{b['perms'][rid]:.6f}",
                             basis="The education booking's path (fiscal-years.csv" +
                                   (", then fiscal-after.csv to FY2050)" if rid in b["after"] else
                                    "); perm fitted so FY2040 is the path's")))
        yrs.append({"id": rid, **{f"y{2030 + k}": f"{b['years'][rid][k]:g}" for k in range(10)}, "note": NOTE_Y})
    for rid, vals in b["after"].items():
        aft.append({"id": rid, **{f"y{y}": f"{v:.4f}" for y, v in zip(AFTER_YEARS, vals)},
                    "note": "The education booking's path after the window (education_booking.py; "
                            "dossiers/agenda/education/6-cost.md part 8); after FY2050 the row's growth index (GDP); $B"})
    WB._patch(os.path.join(INPUTS, "ledger-bills.csv"), led)
    _patch_specs(b)
    WB._patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prof, match=("table", "bill"), keep=("start",))
    WB._patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prev, match=("table", "base revenue"))
    WB._patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)
    WB._patch(os.path.join(INPUTS, "fiscal-after.csv"), aft)
    WB._patch(os.path.join(INPUTS, "ledger-revenue.csv"), rev)
    write_assumptions(b)


if __name__ == "__main__":
    b = booking()
    if "--json" in sys.argv:
        print(json.dumps(b, indent=1, default=str))
    elif "--write" in sys.argv:
        write_inputs(b)
        print("inputs patched")
    else:
        for k, v in b["years"].items():
            print(f"{k:10s} {sum(v):8.2f}B FY2030-39  FY2040 {b['fy2040'][k]:7.2f}  perm {b['perms'][k]:.6f}")
        print("ledger ($T lo/mid/hi)", b["ledger"])
        print("fund FY2040", b["totals"]["fund_fy2040_bn"])
        print("IDEA shares (booked path over the 2.5% base)", {y: round(s, 3) for y, s in b["shares"].items()})
        print("IDEA by base growth", json.dumps(b["sensitivity"]))
