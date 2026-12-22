#!/usr/bin/env python3
"""levers.py: the scenario app's lever registry (round 3, phase 2, step 1).

Role: builds and checks `models/data/budget/scenario-app/levers.csv`, one row per policy parameter Espen can change in the scenario
app: what it is called, its unit, the booked plan's value and current law's, the range the app allows, the booked rows
a change moves and how a change becomes a path. Status: step 1 of the round 3 design
(`dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md`, part 3, "The lever registry"), the first
25 levers of `DEC-2026-12-11-15` and nothing else. The app's builder reads the registry into the page (step 2,
version 6); it moves no booked figure: every plan value is read here from the file that books it,
and the check fails if the two ever differ.

    python3 models/tools/budget/scenario-app/levers.py            # rewrite levers.csv
    python3 models/tools/budget/scenario-app/levers.py --check    # fail if levers.csv is stale or any rule breaks
    python3 models/tools/budget/scenario-app/levers.py --print    # the levers, one line each
    python3 models/tools/budget/scenario-app/levers.py --out FILE # write the registry elsewhere (run-all.sh: build/)

The 25 levers (`LEVERS`), each a card in the app, in two kinds:
  * twelve policy levers, the decision's named items: the VAT's rate and rebate (with its start), the AGI surtax's
    points (with its start), the corporate rate, the Social Security and Medicare payroll rates, G11's band and tier,
    the education fund's rate, the child benefit's amounts, Pell's maximum, SNAP's earned income deduction, paid leave's
    start and INC-1's upper tier. A bill a policy lever covers carries its start year and ramp on that lever.
  * thirteen timing levers, one per plan area, holding the first year and the years to phase in of every other bill
    line, so that every bill line's start and ramp is in the registry exactly once (`BILL_AREA` assigns each; the check
    fails on a booked bill line no lever holds).

What the check holds (`check()`, run by `--check` and the tests):
  1. every `moves` entry names a row of the booked plan: a policy line of `policy-layer.csv` (outlays or receipts,
     nonzero in some year FY2029-2056), a current-law tax line of `receipts/by-source.csv` for a rate the plan
     leaves at current law, or S04's surtax-netting part (`netting_rows`, inside S04's booked path, checked to be);
  2. every plan value equals the value its booked source holds now (`plan_source` names it; `_SOURCE` reads it);
  3. every range holds the plan value (min <= plan <= max) and its step is positive;
  4. every booked bill line has a start and a ramp parameter, once; the registry has exactly 27 levers (the first 25,
     and step 8's two top-end lines); IDs are unique; a threshold parameter has a line in `top_income.py` whose table
     holds its booked line and its range;
  5. every incidence key is a row of `incidence-rows.csv`;
  6. at the plan's values every parameter's change is zero in every year (`delta()`, the registry's reference rule):
     "no edits = the booked plan" holds exactly.

Per-unit figures come from the booked rows, except where no booked source has one: a benefit amount's figure is
measured by one household-model run (`household_runs.py`, `household-runs.csv`; step 7), as the change's share of the
provision's cost per unit (`per_unit_share`), priced on the moved rows' FY2040 amount (`per_unit_fy2040`).

`delta()` is a reference for how a change becomes a path, in Python for the tests; the page's own arithmetic (step 2,
`makeLever` in the template's Core) is held equal to it by `test_scenario_app.py`. Units: billions of nominal dollars by fiscal year; per-unit figures are FY2040, + adds to the deficit.
Standard library only.
"""
import argparse, ast, csv, io, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUDGET = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(BUDGET, "..", "..", ".."))
sys.path.insert(0, os.path.join(BUDGET, "accounts"))
import ledger as L   # noqa: E402  (P2050_LEDGER_DIR: run-all.sh points it at the freshly built ledger)

OUT = os.path.join(ROOT, "models", "data", "budget", "scenario-app", "levers.csv")
P = lambda *a: os.path.join(ROOT, *a)   # noqa: E731
PROVISIONS = P("models", "data", "budget", "provisions.csv")
BY_SOURCE = P("models", "data", "budget", "receipts", "by-source.csv")
SETTLEMENT = P("models", "data", "inputs", "settlement.json")
LEDGER_BILLS = P("models", "data", "inputs", "ledger-bills.csv")
SS_PROVISIONS = P("models", "data", "inputs", "funds-ss-provisions.csv")
INCIDENCE_ROWS = P("models", "data", "inputs", "incidence-rows.csv")
HH_PARAMS = P("models", "tools", "household", "parameters.csv")
HH_PLAN = P("models", "tools", "household", "plan-parameters.csv")   # the plan's provision parameters (step 7)
HH_RUNS = P("models", "data", "budget", "scenario-app", "household-runs.csv")   # household-model runs (household_runs.py)
REVISION = P("models", "bookings", "fiscal_revision.py")
PACKAGES = P("models", "tools", "financing-protection", "packages.py")
APP_BUILDER = P("models", "tools", "budget", "scenario-app", "build_scenario_app.py")
TOP_INCOME = P("models", "data", "budget", "scenario-app", "top-income.csv")
YEARS = list(range(2029, 2057))
# DEC-2026-12-11-15: the design's first 25 levers; DEC-2026-12-11-17 (step 8): two more, C43's and HS3's lines, priced on
# IRS income data (`top_income.py`), with the surtax's line a parameter of the surtax's lever
LEVER_COUNT = 27
COLUMNS = ["lever_id", "param_id", "name", "plain", "synonyms", "area", "unit", "plan_value", "current_law_value",
           "min", "max", "step", "indexed", "moves", "response", "per_unit_fy2040", "per_unit_share", "runs", "per_unit_basis", "badge",
           "incidence_key", "source", "plan_source"]
RESPONSES = ("shift", "stretch", "per_unit", "scale_booked", "threshold", "runs", "none")
# `runs` (step 7): the household model run at a few points of a threshold, stored in household-runs.csv; the `runs`
# column holds them as "point:share;..." (the share of the moved rows each point changes them by) and the value is
# priced at the nearest stored point (ties to the plan's side)
# Step 8: a `threshold` parameter scales its moved rows by the income above the new line over the income above the
# booked line (`top_income.py`'s table, `top-income.csv`), year by year; the lever and parameter -> the model's line
THRESHOLD_LINE = {("SURTAX", "line_irs"): "surtax", ("C43-BRACKET", "line"): "c43", ("HS3-GAINS", "line"): "hs3"}
# Two parameters of one lever that price the same line from different models (step 7's household runs below $500,000,
# step 8's IRS data above): both move S14 and S23 and their changes add, so the page names setting both as a conflict
SAME_LINE = {"SURTAX": ("line_single", "line_irs")}
BADGES = ("live-exact", "live-estimate", "full-run", "not-modeled")
TAX_OFFSET = 0.25   # CBO's and JCT's income and payroll tax offset, as the app counts it (build_scenario_app.TAX_OFFSET)
STRETCH_MAX = 10


# ------------------------------------------------------------------ reading the booked sources
def _rel(path):
    return os.path.relpath(path, ROOT)


def _const(path, name):
    """A module-level constant of a Python file, read without importing it (ast): `NAME = literal` or
    `A, B = literal, literal`."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == name:
                    return ast.literal_eval(node.value)
                if isinstance(t, ast.Tuple) and isinstance(node.value, ast.Tuple):
                    for el, v in zip(t.elts, node.value.elts):
                        if isinstance(el, ast.Name) and el.id == name:
                            return ast.literal_eval(v)
    raise KeyError("%s: no constant %s" % (_rel(path), name))


def _search(path, pattern, group=1):
    with open(path, encoding="utf-8") as f:
        m = re.search(pattern, f.read())
    if not m:
        raise KeyError("%s: no match for %r" % (_rel(path), pattern))
    return m.group(group)


def _csv(path, key="id"):
    with open(path, newline="", encoding="utf-8") as f:
        return {r[key]: r for r in csv.DictReader(f)}


def _settlement():
    with open(SETTLEMENT, encoding="utf-8") as f:
        return json.load(f)


def _item(sid):
    return next(i for i in _settlement()["items"] if i["id"] == sid)


def _tax_rate(line, key):
    """A rate from the app's own table of rate-point lines (build_scenario_app.TAX_RATES), read as text."""
    return float(_search(APP_BUILDER, r'"%s": \{"rate": ([\d.]+)%s' % (line, r', "plan_rate": ([\d.]+)' if key == "plan_rate" else ""),
                         2 if key == "plan_rate" else 1))


def _bill_text(bid):
    return _csv(LEDGER_BILLS)[bid]["bill"]


def _provision(bid, field):
    return float(_csv(PROVISIONS)[bid][field])


# `plan_source` -> the value the booked source holds now. Each locator is plain text in the CSV, so a reader can find it.
_SOURCE = {
    "fiscal_revision.VAT_RATE": lambda: _const(REVISION, "VAT_RATE"),
    "fiscal_revision.VAT_START": lambda: _const(REVISION, "VAT_START"),
    "fiscal_revision.REBATE_PER_POINT_2040": lambda: _const(REVISION, "REBATE_PER_POINT_2040"),
    # S14's 2 points (fiscal_revision.SOURCES['SUR'], "2 points above $100K/$200K") and S23's third (SUR3_POINTS)
    "fiscal_revision.SOURCES[SUR] points + SUR3_POINTS": lambda: (
        float(re.search(r"(\d+) points", _const(REVISION, "SOURCES")["SUR"][0]).group(1)) + _const(REVISION, "SUR3_POINTS")),
    "fiscal_revision.SUR_START": lambda: _const(REVISION, "SUR_START"),
    "build_scenario_app.TAX_RATES[corp].plan_rate": lambda: _tax_rate("corp", "plan_rate"),
    "build_scenario_app.TAX_RATES[pay_ss].rate": lambda: _tax_rate("pay_ss", "rate"),
    "build_scenario_app.TAX_RATES[pay_medicare].rate": lambda: _tax_rate("pay_medicare", "rate"),
    "settlement.json items[S24].params.band_gdp": lambda: _item("S24")["params"]["band_gdp"],
    "settlement.json items[S24].params.tier_gdp": lambda: _item("S24")["params"]["tier_gdp"],
    "settlement.json items[S24].params.start": lambda: _item("S24")["params"]["start"],
    "settlement.json switches.education_rate_points": lambda: _settlement()["switches"]["education_rate_points"],
    # FAM-1's amounts and INC-1's upper tier: the household model's plan parameters (step 7 lifted them out of rules.py)
    "plan-parameters.csv fam1.amount_6_17": lambda: float(_csv(HH_PLAN)["fam1.amount_6_17"]["value"]),
    "plan-parameters.csv fam1.amount_under_6": lambda: float(_csv(HH_PLAN)["fam1.amount_under_6"]["value"]),
    "plan-parameters.csv fam1.po_first_joint": lambda: float(_csv(HH_PLAN)["fam1.po_first_joint"]["value"]),
    "plan-parameters.csv c20.line_other": lambda: float(_csv(HH_PLAN)["c20.line_other"]["value"]),
    "plan-parameters.csv inc1u.pay_floor": lambda: float(_csv(HH_PLAN)["inc1u.pay_floor"]["value"]),
    "ledger-bills.csv EDU-5 (Pell maximum)": lambda: float(re.search(r"Pell maximum to \$([\d,]+)", _bill_text("EDU-5")).group(1).replace(",", "")),
    "ledger-bills.csv INC-2B (deduction to)": lambda: float(re.search(r"from (\d+)% to (\d+)%", _bill_text("INC-2B")).group(2)),
    "plan-parameters.csv inc1u.rate x 100": lambda: round(100 * float(_csv(HH_PLAN)["inc1u.rate"]["value"]), 6),
    "funds-ss-provisions.csv SS-1 start": lambda: float(_csv(SS_PROVISIONS)["SS-1"]["start"]),
    # step 8: the top-end lines as booked (the surtax's household key reads its lines; C43 and HS3 name theirs)
    "fiscal_revision.SUR_THRESH[joint]": lambda: _const(REVISION, "SUR_THRESH")["joint"],
    "provisions.csv C43 (above $nM)": lambda: 1e6 * float(re.search(r"above \$(\d+)M", _csv(PROVISIONS)["C43"]["label"]).group(1)),
    "provisions.csv HS3 (above $nM)": lambda: 1e6 * float(re.search(r"above \$(\d+)M", _csv(PROVISIONS)["HS3"]["label"]).group(1)),
}


def source_value(locator):
    """The booked value behind a `plan_source` locator: `provisions.csv ID start|ramp`, or a `_SOURCE` entry."""
    m = re.fullmatch(r"provisions\.csv (\S+) (start|ramp)", locator)
    if m:
        return _provision(m.group(1), m.group(2))
    m = re.fullmatch(r"policy-layer\.csv (\S+) first year", locator)
    if m:
        return first_year(_plan_cache(), m.group(1))
    if locator not in _SOURCE:
        raise KeyError("unknown plan_source %r" % locator)
    return float(_SOURCE[locator]())


# ------------------------------------------------------------------ the booked plan's rows
def plan_rows():
    """{(policy_id, 'out'|'rec'): {year: $B}} from the policy layer, FY2029-2056."""
    out = {}
    for kind, side in (("policy_outlay", "out"), ("policy_receipt", "rec")):
        for p in L.plan_lines(kind):
            d = out.setdefault((p["policy_id"], side), {y: 0.0 for y in YEARS})
            for y in YEARS:
                d[y] += p["values"].get(y, 0.0) / 1000
    return {k: v for k, v in out.items() if any(abs(x) > 1e-9 for x in v.values())}


_PLAN = {}


def _plan_cache():
    if not _PLAN:
        _PLAN.update(plan_rows())
    return _PLAN


def first_year(rows, rid):
    """The first fiscal year a booked line carries money (outlays or receipts): where its path starts, which a start
    year in provisions.csv need not be (a year-by-year shape can begin later; Codex's review of #685)."""
    ys = [y for s in ("out", "rec") if (rid, s) in rows for y in YEARS if abs(rows[(rid, s)][y]) > 1e-6]
    if not ys:
        raise KeyError("policy-layer.csv: %s carries no money" % rid)
    return float(min(ys))


def tax_rows():
    """{('tax:' + line_id, 'rec'): {year: $B}}: current law's receipts by source."""
    with open(BY_SOURCE, newline="") as f:
        return {("tax:" + r["line_id"], "rec"): {y: float(r["FY%d" % y]) for y in YEARS} for r in csv.DictReader(f)}


NETTING = "SETTLEMENT-S04-SURTAX-NETTING"   # S04's surtax-netting part, a derived row (netting_rows)


def surtax_netting_points(y):
    """The added surtax points the stack cap nets in year y (settlement.json S04 surtax_netting: a step path)."""
    steps = sorted((int(k), v) for k, v in _item("S04")["params"]["surtax_netting"]["points"].items())
    return next((v for y0, v in reversed(steps) if y >= y0), 0.0)


def netting_rows(plan):
    """The part of S04 (the stack cap) that nets P4's added surtax points, $B of receipts by year (negative): the per-point
    figure on HS2's path times the netted points, exactly as packages.opt_stack_cap builds it. It is inside S04's booked
    path; it is split out so that a surtax lever moves only this part, never the cap's own cost (Codex's review of #685)."""
    per = _item("S04")["params"]["surtax_netting"]["per_point_2040"]
    hs2 = plan[("HS2", "rec")]
    return {(NETTING, "rec"): {y: -per * surtax_netting_points(y) * hs2[y] / hs2[2040] for y in YEARS}}


def booked_rows():
    plan = plan_rows()
    return {**plan, **tax_rows(), **netting_rows(plan)}


def parse_moves(s):
    """'FAM-1:out:1;tax:pay_ss:rec:1' -> [(row id, side, share)]."""
    out = []
    for part in filter(None, s.split(";")):
        rid, side, share = part.rsplit(":", 2)
        out.append((rid, side, float(share)))
    return out


# ------------------------------------------------------------------ the levers
# Each bill line of provisions.csv the booked plan carries, by the lever that holds its start and ramp. A policy lever
# holds the bills it is about; every other bill sits on its plan area's timing lever, by ID prefix.
POLICY_BILLS = {"FAM-1": "CHILD-BENEFIT", "FAM-1E": "CHILD-BENEFIT", "EDU-5": "PELL", "INC-2B": "SNAP-DEDUCTION",
                "FAM-3": "PAID-LEAVE", "INC-1U": "INC1-UPPER"}
# Bills booked on a presentation line rather than under their own ID (policy-layer.csv): the line that carries them
BILL_LINE = {"FAM-3": "LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE", "SS-1": "LINE-SS-ACTUAL-2031-START-HIGH-BASE-PACKAGE-A"}
BILL_AREA = [  # (prefix, timing lever)
    ("HLT-", "T-HEALTH"), ("FAM-2", "T-CHILD-CARE"), ("INC-", "T-INCOME-SUPPORT"), ("RST-", "T-RESTORATIONS"),
    ("EDU-", "T-EDUCATION"), ("CLI-", "T-CLIMATE"),
    ("XP-CORPS-", "T-CLIMATE"),   # the Corps' expansion beyond its restore (DEC-2026-12-20-02): permit staff and civil works
    ("XP-ESA-", "T-CLIMATE"), ("XP-NMFS-", "T-CLIMATE"),   # the consultation staff permits wait on (DEC-2026-12-21-04)
    ("HOU-", "T-HOUSING"), ("LAB-", "T-WORK"), ("AI-", "T-WORK"),
    ("IMM-", "T-IMMIGRATION"), ("DEM-", "T-DEMOCRACY"), ("CRT-", "T-DEMOCRACY"), ("CAP-", "T-CAPACITY"),
    ("APP-", "T-CAPACITY"), ("MOV-", "T-TRANSPORT"), ("SS-", "T-SOCIAL-SECURITY"),
]
TIMING = {  # timing lever: (name, area, synonyms, source)
    "T-HEALTH": ("When the health bills start", "health", "health plan; Medicare; Medicaid; ACA; national health",
                 "the care dossier; settlement.json health_fund (the fund-paid lines)"),
    "T-CHILD-CARE": ("When child care and pre-K start", "families and children", "child care; pre-K; preschool; care",
                     "the care dossier"),
    "T-INCOME-SUPPORT": ("When the secure floor's income support starts", "families and children",
                         "EITC; earned income credit; SNAP; SSI; secure floor; food stamps", "the secure floor dossier"),
    "T-RESTORATIONS": ("When the 2025 cuts' restorations start", "families and children",
                       "Head Start; TANF; LIHEAP; block grant; restore", "DEC-2026-12-01-18"),
    "T-EDUCATION": ("When the education bills start", "education", "schools; K-12; Title I; IDEA; school meals",
                    "the education topic; provisions.csv"),
    "T-CLIMATE": ("When the climate and energy bills start", "climate and energy",
                  "clean energy; climate; grid; heat pumps; EV", "the clean power dossier"),
    "T-HOUSING": ("When the housing bills start", "housing", "rent; vouchers; homes; housing guarantee", "the home dossier"),
    "T-WORK": ("When the work bills start", "work and pay", "jobs; unemployment insurance; wage insurance; AI; national service",
               "the work dossier"),
    "T-IMMIGRATION": ("When the immigration bill starts", "immigration", "immigration; visas; asylum; citizenship",
                      "the immigration dossier"),
    "T-DEMOCRACY": ("When the democracy and courts bills start", "democracy and courts", "elections; voting; courts; democracy",
                    "the democratic renewal foundation"),
    "T-CAPACITY": ("When the agency rebuild starts", "government capacity", "agencies; staffing; IRS; capacity; appropriations",
                   "the capacity foundation; DEC-2026-11-18-14"),
    "T-TRANSPORT": ("When the transportation bills start", "transportation", "transit; rail; roads; transportation",
                    "the transportation model"),
    "T-SOCIAL-SECURITY": ("When the Social Security package starts", "Social Security",
                          "Social Security; payroll cap; minimum benefit; CPI-E; solvency",
                          "the secure floor dossier (D8, memo 6 A); funds-ss-provisions.csv"),
}


TH_INDEXED = "prices (CPI-U), as the booked lines' household keys read them"
TH_BASIS = ("the booked path times the income above the new line over the income above the booked line, year by year "
            "(top_income.py: IRS Statistics of Income, tax year 2023, SRC-6214 to SRC-6216, grown with GDP), so the "
            "booking's own yield per dollar of that income is kept; people's response at the plan's rates is a "
            "labeled range, never in the totals")


def level_gap(rows, line):
    """The sentence a threshold card carries about the line's booked level, read live from top_income.check() at the
    booked line, FY2040, so it cannot go stale. The surtax reproduces its published score and gets none. C43 and HS3 are
    compared with #717's ranges, which put the IRS base through JCT's and Treasury's published scores: the textbook
    response alone (about $59B, $255B) overstates them, so the card never calls them under-booked."""
    sys.path.insert(0, HERE)
    import top_income as TI   # noqa: E402
    r = next(x for x in TI.check(bk=TI.booked(rows)) if x["line"] == line)
    c = r["cal"]
    rng = ("$%.0fB to $%.0fB" % (c["lo"], c["hi"])).replace("$-", "-$") if c["lo"] < 0 else "$%.0f-%.0fB" % (c["lo"], c["hi"])
    verdict = {"inside": "inside that range", "above": "above the top of that range", "below": "below that range"}[r["vs_cal"]]
    return ("the booked $%.1fB in FY2040 is %s: putting the IRS income data through %s gives about %s (#717's check, "
            "`c43-hs3-check.md`; the textbook response alone, about $%.0fB, overstates). The card keeps the booked level, so "
            "its changes carry that range's uncertainty" % (r["booked"], verdict, c["source"], rng, r["model"][1]))


def _lever(lid, name, area, synonyms, source, params):
    return {"lever_id": lid, "name": name, "area": area, "synonyms": synonyms, "source": source, "params": params}


def _p(param_id, plain, unit, plan_source, cl, lo, hi, step, moves, response, badge, indexed="", per_unit=None,
       per_unit_basis="", incidence="", per_unit_share=None, runs=None):
    return {"param_id": param_id, "plain": plain, "unit": unit, "plan_source": plan_source, "current_law_value": cl,
            "min": lo, "max": hi, "step": step, "moves": moves, "response": response, "badge": badge, "indexed": indexed,
            "per_unit": per_unit, "per_unit_basis": per_unit_basis, "incidence_key": incidence,
            "per_unit_share": per_unit_share, "runs": runs}


def stored_runs(lid, pid):
    """A threshold lever's stored household-model runs: ("point:share;...", basis text). The share is the run's change
    in the rule's total as a share of it at the plan's value, applied to the lever's moved rows."""
    with open(HH_RUNS, newline="", encoding="utf-8") as f:
        rs = [r for r in csv.DictReader(f) if (r["lever_id"], r["param_id"], r["kind"]) == (lid, pid, "runs")]
    if not rs:
        raise KeyError("household-runs.csv: no stored runs for %s.%s (run household_runs.py)" % (lid, pid))
    pts = ";".join("%s:%s" % (r["point"], r["change_share"]) for r in rs)
    dates = sorted({r["run_date"] for r in rs})
    basis = ("stored household-model runs (household_runs.py, MOD-household %s, run %s) at %s; the page prices a value "
             "at the nearest stored point, said on the card, and moves the lever's lines by that point's share of the "
             "rule's total (static, full take-up, 2029 law, priced on the booked path). Rule total at the plan's value: "
             "$%.2fB a year in 2029") % (rs[0]["model_version"], " and ".join(dates),
                                         ", ".join("$" + format(float(r["point"]), ",.0f") for r in rs),
                                         abs(float(rs[0]["plan_cost_bn_2029"])))
    return pts, basis


def parse_runs(s):
    """'75000:-0.25;150000:0' -> [(point, share)], sorted by point."""
    return sorted((float(a), float(b)) for a, b in (x.split(":") for x in filter(None, s.split(";"))))


def nearest_run(runs, value, plan):
    """The stored point nearest `value` (ties go to the one nearer the plan's value): (point, share)."""
    return min(runs, key=lambda r: (abs(r[0] - value), abs(r[0] - plan)))


def household_run(lid, pid, kind="per_unit"):
    """The household-model run behind a lever's parameter (household-runs.csv, written by household_runs.py)."""
    with open(HH_RUNS, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if (r["lever_id"], r["param_id"], r["kind"]) == (lid, pid, kind):
                return r
    raise KeyError("household-runs.csv: no %s run for %s.%s (run household_runs.py)" % (kind, lid, pid))


def measured_per_unit(rows, lid, pid, moves):
    """A per-unit figure measured by one household-model run (design part 2: amount x recipients, priced on the line's
    path): the run's change as a share of the provision's cost at the plan's values, per unit of the parameter, and
    that share of the moved rows' FY2040 deficit effect. Returns (FY2040 $B per unit, share per unit, basis)."""
    r = household_run(lid, pid)
    share = float(r["change_share"]) / float(r["per"])
    basis = ("one household-model run (household_runs.py, run %s, MOD-household %s): %s. Priced on the booked line: "
             "%.4f%% of FAM-1's FY2040 amount ($%.1fB) per $1 a month, about $%.2fB per $10 a month in FY2040; a labeled "
             "estimate, linear around the plan's value (the phase-outs make it less so far from it)") % (
                 r["run_date"], r["model_version"], r["measured"], 100 * share, _deficit40(rows, moves),
                 10 * share * _deficit40(rows, moves))
    return share * _deficit40(rows, moves), share, basis


def _fy40(rows, rid, side):
    return rows[(rid, side)][2040]


def _deficit40(rows, moves):
    """FY2040 deficit effect of the moved rows at their shares, $B (+ adds to the deficit)."""
    return sum(share * (_fy40(rows, r, s) if s == "out" else -_fy40(rows, r, s)) for r, s, share in parse_moves(moves))


def _sides(rows, rid):
    return [s for s in ("out", "rec") if (rid, s) in rows]


def _moves_of(rows, rid, share=1):
    return ";".join("%s:%s:%g" % (rid, s, share) for s in _sides(rows, rid))


def _timing_params(rows, bid):
    """A bill line's first year and years to phase in, both from provisions.csv (SS-1's first year from the funds
    model's provisions, where the package's booked line starts)."""
    rid = BILL_LINE.get(bid, bid)
    mv = _moves_of(rows, rid)
    # the engine's own profile rule takes start and ramp as its inputs; a bill on a presentation line (BILL_LINE) is
    # priced by another model (the funds model, the leave fund), so a shift of its line is an estimate
    exact = _csv(PROVISIONS)[bid]["method"] == "profile" and bid not in BILL_LINE
    # the first year is where the booked path starts (policy-layer.csv), so the shift's reference year and the year
    # shown agree; provisions.csv's start (or the funds model's, for SS-1) is the bill's nominal start, often earlier
    start_src = "policy-layer.csv %s first year" % rid
    start = first_year(rows, rid)
    ramp = source_value("provisions.csv %s ramp" % bid)
    basis = ("the engine's profile rule takes the start and ramp directly" if exact else
             "the booked path is a year-by-year or component shape; shifting or stretching it is an estimate")
    return [
        _p(bid + ".start", "%s: first year the booked line carries money" % bid, "FY", start_src, "", min(2029, start),
           max(2040, start + 5), 1, mv, "shift", "live-exact" if exact else "live-estimate",
           per_unit_basis=basis + "; the bill's nominal start in provisions.csv is FY%d" % (
               source_value("funds-ss-provisions.csv SS-1 start") if bid == "SS-1" else _provision(bid, "start"))),
        _p(bid + ".ramp", "%s: years to phase in" % bid, "years", "provisions.csv %s ramp" % bid, "", 1,
           max(STRETCH_MAX, ramp), 1, mv, "stretch", "live-exact" if exact else "live-estimate", per_unit_basis=basis),
    ]


def booked_bills(rows=None):
    """The bill lines the booked plan carries: provisions.csv's bills with money under their own ID, and those booked on
    a presentation line (BILL_LINE)."""
    rows = rows or booked_rows()
    ids = {r for r, _ in rows}
    return [b for b, r in _csv(PROVISIONS).items()
            if r["table"] == "bill" and (b in ids or BILL_LINE.get(b) in ids)]


def bill_lever(bid):
    if bid in POLICY_BILLS:
        return POLICY_BILLS[bid]
    for pre, lid in BILL_AREA:
        if bid.startswith(pre):
            return lid
    raise SystemExit("levers: booked bill line %s has no lever (add its prefix to BILL_AREA)" % bid)


def levers(rows=None):
    """The 25 levers with their parameters; per-unit figures are read from the booked rows."""
    rows = rows or booked_rows()
    bills = booked_bills(rows)
    timing = {lid: [] for lid in TIMING}
    own = {lid: [] for lid in set(POLICY_BILLS.values())}
    for b in bills:
        lid = bill_lever(b)
        (own if lid in own else timing)[lid].extend(_timing_params(rows, b))

    vat_mv = "SETTLEMENT-S15:rec:1;SETTLEMENT-S16:out:1;SETTLEMENT-S20:out:1;SETTLEMENT-S21:rec:1"
    vat_rate = source_value("fiscal_revision.VAT_RATE")
    reb = source_value("fiscal_revision.REBATE_PER_POINT_2040")
    sur_pts = source_value("fiscal_revision.SOURCES[SUR] points + SUR3_POINTS")
    sur_mv = "SETTLEMENT-S14:rec:1;SETTLEMENT-S23:rec:1;%s:rec:1" % NETTING
    g11 = [source_value("settlement.json items[S24].params.%s" % k) for k in ("band_gdp", "tier_gdp")]
    edu = source_value("settlement.json switches.education_rate_points")
    edu_mv = "LINE-EDU-REPLACEMENT-NET-OF-EXISTING-LAW-AND-:rec:1"
    pell_cl = 7395.0   # the maximum Pell grant the January 2029 law holds flat (the work dossier's cost section, part 2 [EV-WRK-399])
    pell = source_value("ledger-bills.csv EDU-5 (Pell maximum)")
    pell_share = 0.5   # Pell's $0.10T of EDU-5's $0.20T after batch 7 (ledger-bills.csv EDU-5: repayment at its low end, $0.10T)
    snap_cl = float(re.search(r"from (\d+)% to", _bill_text("INC-2B")).group(1))
    snap = source_value("ledger-bills.csv INC-2B (deduction to)")
    inc1u = source_value("plan-parameters.csv inc1u.rate x 100")
    fam1_mv = "FAM-1:out:1;FAM-1:rec:1;FAM-1E:out:1"
    po_runs, po_basis = stored_runs("CHILD-BENEFIT", "phaseout_joint")
    sl_runs, sl_basis = stored_runs("SURTAX", "line_single")
    pf_runs, pf_basis = stored_runs("INC1-UPPER", "pay_floor")
    pu617, sh617, basis617 = measured_per_unit(rows, "CHILD-BENEFIT", "amount_6_17", fam1_mv)
    pu6, sh6, basis6 = measured_per_unit(rows, "CHILD-BENEFIT", "amount_under_6", fam1_mv)
    ctc_month = round(float(_csv(HH_PARAMS)["ctc"]["value"]) / 12)

    L_ = [
        _lever("VAT", "The VAT and its rebate", "taxes on everyone",
               "VAT; value-added tax; sales tax; consumption tax; rebate",
               "DEC-2026-11-25-14, -15, -16; DEC-2026-11-26-04 (G30); DEC-2026-12-05-05 (C5, the price step); "
               "settlement S15, S16, S20, S21; models/bookings/fiscal_revision.py booking()", [
            _p("rate", "VAT rate", "%", "fiscal_revision.VAT_RATE", 0, 0, 6, 0.01, vat_mv, "per_unit", "live-exact",
               per_unit=_deficit40(rows, vat_mv) / vat_rate,
               per_unit_basis="the four lines at the booked rebate, a point at a time (S15 is packages.VAT_POINT_2040, "
                              "$90.3B a point net of the income and payroll offset; the rebate S16 and the price step "
                              "S20, S21 scale with the rate)", incidence="VATg;VATRg;VATPs"),
            _p("rebate", "Rebate per adult for each VAT point (2040 dollars)", "$ an adult a point",
               "fiscal_revision.REBATE_PER_POINT_2040", "", 0, 250, 10, "SETTLEMENT-S16:out:1", "per_unit",
               "live-estimate", indexed="spending per adult (GDP per adult)",
               per_unit=_fy40(rows, "SETTLEMENT-S16", "out") / reb,
               per_unit_basis="S16 at the booked rate, per $1 of rebate; phased out over $60-80K / $120-160K of AGI (G30)",
               incidence="VATRg"),
            _p("start", "First year of the VAT (two-year phase-in)", "FY", "fiscal_revision.VAT_START", "", 2031, 2040,
               1, vat_mv, "shift", "live-exact",
               per_unit_basis="fiscal_revision.booking() phases the rate in over two years from the start"),
        ]),
        _lever("SURTAX", "The AGI surtax above $100K/$200K", "taxes on top incomes",
               "surtax; millionaire; top earners; high income; AGI surtax",
               "DEC-2026-11-25-14 (G24 B); DEC-2026-12-06-01 (P4: from FY2037, the third point); settlement S14, S23, "
               "S04's netting", [
            _p("points", "Surtax points above $100K single, $200K joint", "points",
               "fiscal_revision.SOURCES[SUR] points + SUR3_POINTS", 0, 0, 6, 0.25, sur_mv, "per_unit", "live-exact",
               per_unit=_deficit40(rows, "SETTLEMENT-S14:rec:1;SETTLEMENT-S23:rec:1") / sur_pts
               - _fy40(rows, NETTING, "rec") / surtax_netting_points(2040),
               per_unit_basis="S14 and S23 per point (S23's booked point, about $95B in FY2040), less the stack cap's "
                              "netting of each added point (S04's surtax part, $7.5B a point in FY2040 on HS2's path, in "
                              "the years the cap nets surtax points; the cap's own cost does not move)",
               incidence="SURg;SUR3g"),
            _p("start", "First year of the surtax", "FY", "fiscal_revision.SUR_START", "", 2030, 2040, 1, sur_mv, "shift",
               "live-exact"),
            _p("line_single", "Surtax line, single (joint at twice it)", "$ of AGI", "plan-parameters.csv c20.line_other",
               "", 50000, 500000, 5000, "SETTLEMENT-S14:rec:1;SETTLEMENT-S23:rec:1", "runs", "full-run", runs=sl_runs,
               per_unit_basis=sl_basis + ". The stack cap's netting stays as booked (it nets the surtax at the very top, "
                              "whom a line under $500,000 barely moves); the CPS top-codes high incomes, so the base "
                              "above a high line is understated and a higher line's loss overstated. Lines above about "
                              "$500,000 are priced on IRS data by line_irs (step 8); set one or the other: both move S14 and S23, "
                              "so setting both counts the line twice", incidence="SURg;SUR3g"),
            _p("line_irs", "The surtax's line, joint (single, head of household and separate at half)",
               "$ of AGI (2026 dollars)", "fiscal_revision.SUR_THRESH[joint]", "", 200_000, 10_000_000, 50_000,
               "SETTLEMENT-S14:rec:1;SETTLEMENT-S23:rec:1", "threshold", "live-estimate", indexed=TH_INDEXED,
               per_unit_basis=TH_BASIS + "; S04's netting of surtax points is left as booked (the stack cap's households are "
                                         "above any line the card reaches)", incidence="SURg;SUR3g"),
        ]),
        _lever("CORP-RATE", "The corporate tax rate", "taxes on top incomes",
               "corporate tax; corporations; business tax; G1",
               "G1 (provisions.csv: corporate rate 21% to 28%); CBO Options for Reducing the Deficit 2025-2034, option 64", [
            _p("rate", "Corporate income tax rate", "%", "build_scenario_app.TAX_RATES[corp].plan_rate", 21, 15, 35, 0.5,
               "G1:rec:1", "per_unit", "live-estimate",
               per_unit=_deficit40(rows, "G1:rec:1") / 7,
               per_unit_basis="G1 per point of its 7-point rise; the app's rate-points rule for current-law edits uses "
                              "CBO's option 64 ($15.7B a point in FY2034, a conventional score), measured at 21%",
               incidence="G1"),
        ]),
        _lever("SS-PAYROLL", "The Social Security payroll tax", "Social Security",
               "payroll tax; FICA; Social Security tax; OASDI",
               "current law (12.4%, IRC secs. 3101, 3111); the plan leaves the rate below the cap unchanged", [
            _p("rate", "Social Security tax on earnings up to the taxable maximum (worker and employer)", "%",
               "build_scenario_app.TAX_RATES[pay_ss].rate", 12.4, 10, 16, 0.1, "tax:pay_ss:rec:1", "per_unit",
               "live-exact", per_unit=-tax_rows()[("tax:pay_ss", "rec")][2040] / 12.4 * (1 - TAX_OFFSET),
               per_unit_basis="static: receipts in proportion to the rate, net of the 25% income and payroll offset "
                              "(the trust fund keeps the gross)"),
        ]),
        _lever("MEDICARE-PAYROLL", "The Medicare payroll tax", "health",
               "payroll tax; FICA; Medicare tax; HI",
               "current law (2.9%, IRC secs. 3101(b), 3111(b)); the plan leaves the rate unchanged", [
            _p("rate", "Medicare tax on all earnings (worker and employer)", "%",
               "build_scenario_app.TAX_RATES[pay_medicare].rate", 2.9, 2, 5, 0.1, "tax:pay_medicare:rec:1", "per_unit",
               "live-exact", per_unit=-tax_rows()[("tax:pay_medicare", "rec")][2040] / 2.9 * (1 - TAX_OFFSET),
               per_unit_basis="static: receipts in proportion to the rate, net of the 25% income and payroll offset "
                              "(the trust fund keeps the gross)"),
        ]),
        _lever("G11-TIERS", "G11's mark-to-market below the billionaires", "taxes on top incomes",
               "mark-to-market; wealth; billionaires; unrealized gains; G11",
               "DEC-2026-12-05-13 (the $10-50M band); DEC-2026-12-06-14 (the $50M-$1B tier); settlement S24; "
               "packages.opt_g11_tiers", [
            _p("band", "The $10-50M band's yield", "% of GDP", "settlement.json items[S24].params.band_gdp", 0, 0, 0.08,
               0.005, "SETTLEMENT-S24:rec:%.4f" % (g11[0] / sum(g11)), "per_unit", "live-estimate",
               per_unit=-_fy40(rows, "SETTLEMENT-S24", "rec") / sum(g11),
               per_unit_basis="S24 per % of GDP (its path is the two shares of GDP from FY2031); the band is a project "
                              "assumption, range 0.02-0.07%", incidence="G11Tg"),
            _p("tier", "The $50M-$1B tier's yield", "% of GDP", "settlement.json items[S24].params.tier_gdp", 0, 0, 0.13,
               0.005, "SETTLEMENT-S24:rec:%.4f" % (g11[1] / sum(g11)), "per_unit", "live-estimate",
               per_unit=-_fy40(rows, "SETTLEMENT-S24", "rec") / sum(g11),
               per_unit_basis="S24 per % of GDP; anchored on Treasury's estimate, not an official score, range 0.04-0.09%",
               incidence="G11Tg"),
            _p("start", "First fiscal year (the deemed realization at the end of 2030)", "FY",
               "settlement.json items[S24].params.start", "", 2031, 2040, 1, "SETTLEMENT-S24:rec:1", "shift",
               "live-exact"),
        ]),
        _lever("EDU-FUND-RATE", "The education fund's contribution", "education",
               "education fund; education contribution; payroll; EDU-9B",
               "DEC-2026-11-20-11 (memo G7 B, 1.65 points); settlement.json switches; recovery-budget model.edu_fund", [
            _p("rate", "Education contribution, points of uncapped payroll", "points",
               "settlement.json switches.education_rate_points", 0, 0, 3, 0.05, edu_mv, "per_unit", "live-estimate",
               per_unit=_deficit40(rows, edu_mv) / edu,
               per_unit_basis="the fund's receipts move in proportion to the rate (model.edu_fund); the general fund's "
                              "grant answers by the fund's rule (61.25% from FY2036), which the page applies in step 2",
               incidence="EDUPg"),
        ]),
        _lever("CHILD-BENEFIT", "The child benefit (FAM-1)", "families and children",
               "child benefit; child tax credit; CTC; AFA; American Family Act; kids",
               "DEC-2026-11-12-06 (FAM-1D); the secure floor dossier; rules.afa_child_benefit with "
               "models/tools/household/plan-parameters.csv (fam1.*)", [
            _p("amount_6_17", "A month per child aged 6-17", "$ a month", "plan-parameters.csv fam1.amount_6_17",
               ctc_month, 200, 450, 10, fam1_mv, "per_unit", "live-estimate",
               indexed="CPI-U from 2024, $10 steps", per_unit=pu617, per_unit_share=sh617,
               per_unit_basis=basis617 + ". Current law: the $2,200 credit a year (household parameters.csv ctc) / 12",
               incidence="F1"),
            _p("amount_under_6", "A month per child under 6", "$ a month",
               "plan-parameters.csv fam1.amount_under_6", ctc_month, 250, 540, 10,
               fam1_mv, "per_unit", "live-estimate", indexed="as the 6-17 amount, times this amount over it",
               per_unit=pu6, per_unit_share=sh6, per_unit_basis=basis6, incidence="F1"),
            _p("phaseout_joint", "Phase-out starts, joint return (other returns at 75% of it)", "$ of AGI",
               "plan-parameters.csv fam1.po_first_joint", "", 75000, 300000, 5000, fam1_mv, "runs", "full-run",
               indexed="CPI-U from 2022, $5,000 steps", runs=po_runs, per_unit_basis=po_basis, incidence="F1"),
        ] + own["CHILD-BENEFIT"]),
        _lever("PELL", "The maximum Pell grant (EDU-5)", "education",
               "Pell; college; student aid; tuition; higher education",
               "EDU-5 (ledger-bills.csv; DEC-2026-12-06-02, batch 7); the work dossier's cost section, part 2 (today's maximum)", [
            _p("maximum", "Maximum Pell grant a year", "$ a year", "ledger-bills.csv EDU-5 (Pell maximum)", pell_cl,
               pell_cl, 12000, 50, "EDU-5:out:%g" % pell_share, "scale_booked", "live-estimate", indexed="prices",
               per_unit=pell_share * _fy40(rows, "EDU-5", "out") / (pell - pell_cl),
               per_unit_basis="Pell's half of EDU-5 ($0.10T of $0.20T, FY2030-39), scaled by the rise over today's "
                              "$7,395", incidence="EDU"),
        ] + own["PELL"]),
        _lever("SNAP-DEDUCTION", "SNAP's earned income deduction (INC-2B)", "families and children",
               "SNAP; food stamps; earned income deduction; nutrition",
               "INC-2.02 (DEC-2026-11-13-03); ledger-bills.csv INC-2B; the secure floor dossier's cost section, part 6 item 8", [
            _p("deduction", "Share of earnings SNAP does not count", "%", "ledger-bills.csv INC-2B (deduction to)",
               snap_cl, snap_cl, 60, 5, "INC-2B:out:1", "scale_booked", "live-estimate",
               per_unit=_fy40(rows, "INC-2B", "out") / (snap - snap_cl),
               per_unit_basis="INC-2B scaled by the rise over today's 20%, a point at a time"),
        ] + own["SNAP-DEDUCTION"]),
        _lever("PAID-LEAVE", "Paid family and medical leave (FAM-3)", "work and pay",
               "paid leave; family leave; medical leave; PFML; FAMLI",
               "FAM-3 (provisions.csv; ledger-bills.csv); its booked line pays for itself with its contribution",
               own["PAID-LEAVE"]),
        _lever("INC1-UPPER", "INC-1's upper tier, the B3 guard (INC-1U)", "work and pay",
               "worker credit; EITC; earned income credit; B3 guard; middle-income workers",
               "DEC-2026-12-06-13; DEC-2026-12-08-05 (option B); rules.INC1_UPPER (plan-parameters.csv inc1u.*)", [
            _p("rate", "Credit, % of each worker's pay between $70,000 and $100,000 (at most about $1,527)", "%",
               "plan-parameters.csv inc1u.rate x 100", 0, 0, 10, 0.01, "INC-1U:out:1", "scale_booked", "live-exact",
               indexed="chained CPI-U from 2026, $10 steps", per_unit=_fy40(rows, "INC-1U", "out") / inc1u,
               per_unit_basis="the rule's cost is in proportion to the rate (static, full take-up), so the booked line "
                              "scales exactly"),
            _p("pay_floor", "Pay floor: pay below this counts for nothing (per worker, 2026 dollars)", "$ of pay",
               "plan-parameters.csv inc1u.pay_floor", "", 40000, 90000, 1000, "INC-1U:out:1", "runs", "full-run",
               indexed="chained CPI-U from 2026, $10 steps", runs=pf_runs,
               per_unit_basis=pf_basis + ". The cap stays at $100,000; the rate stays the plan's (it multiplies)"),
        ] + own["INC1-UPPER"]),
        # step 8 (DEC-2026-12-11-17): two top-end lines whose line the card moves, priced on IRS income data
        _lever("C43-BRACKET", "The 45% bracket on the highest incomes (C43)", "taxes on top incomes",
               "45% bracket; top bracket; top rate; millionaire; top earners; high income; REV-SC1; C43",
               "C43 (provisions.csv; REV-SC1, legacy/domains/domain-revenue.md, accepted October 21); top_income.py", [
            _p("line", "Taxable income above which the 45% rate applies", "$ (2026 dollars)",
               "provisions.csv C43 (above $nM)", "", 1_000_000, 20_000_000, 250_000, "C43:rec:1", "threshold",
               "live-estimate", indexed=TH_INDEXED, per_unit_basis=TH_BASIS + "; " + level_gap(rows, "c43"), incidence="C43"),
        ]),
        _lever("HS3-GAINS", "Capital gains and dividends taxed as ordinary income (HS3)", "taxes on top incomes",
               "capital gains; dividends; investment income; gains; carried interest; millionaire; HS3",
               "HS3 (provisions.csv; health stream c, dossiers/foundations/health-cost-review.md); top_income.py", [
            _p("line", "Income above which gains and dividends are taxed as ordinary income", "$ of AGI (2026 dollars)",
               "provisions.csv HS3 (above $nM)", "", 400_000, 10_000_000, 50_000, "HS3:rec:1;HS3L:rec:1", "threshold",
               "live-estimate", indexed=TH_INDEXED,
               per_unit_basis=TH_BASIS + "; " + level_gap(rows, "hs3") + ". A lower line likely raises more than shown: "
                              "the booking keeps a small share of the static base partly because the gains the wealth and mark-to-market taxes (G11, G6) reach "
                              "first sit at the very top, so base added below $1M would keep more. The response range uses the "
                              "taxable-income elasticity (0.12-0.40), which can understate gains' realization response (the "
                              "stack note's part 3.2: about 0.2-1.0). The line moves HS3 and its re-estimate together "
                              "(HS3L, DEC-2026-12-17-04: about $3B in FY2040 on gains realized in life, not $45B), so a "
                              "new line scales the restated yield (Codex review of #730)", incidence="HS3;HS3L"),
        ]),
    ]
    for lid, (name, area, syn, src) in TIMING.items():
        L_.append(_lever(lid, name, area, syn, src, timing[lid]))
    return L_


def rows_out(rows=None):
    out = []
    for lv in levers(rows):
        for p in lv["params"]:
            pv = source_value(p["plan_source"])
            out.append({
                "lever_id": lv["lever_id"], "param_id": p["param_id"], "name": lv["name"], "plain": p["plain"],
                "synonyms": lv["synonyms"], "area": lv["area"], "unit": p["unit"], "plan_value": _num(pv),
                "current_law_value": _num(p["current_law_value"]), "min": _num(p["min"]), "max": _num(p["max"]),
                "step": _num(p["step"]), "indexed": p["indexed"], "moves": p["moves"], "response": p["response"],
                "per_unit_fy2040": "" if p["per_unit"] is None else "%.6g" % p["per_unit"],
                "per_unit_share": "" if p.get("per_unit_share") is None else "%.6g" % p["per_unit_share"],
                "runs": p.get("runs") or "",
                "per_unit_basis": p["per_unit_basis"], "badge": p["badge"], "incidence_key": p["incidence_key"],
                "source": lv["source"], "plan_source": p["plan_source"]})
    return out


def _num(v):
    if v == "" or v is None:
        return ""
    v = float(v)
    return str(int(v)) if v == int(v) else ("%.6f" % v).rstrip("0").rstrip(".")


def render(rows=None):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows_out(rows))
    return buf.getvalue()


def read(path=OUT):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------ the reference rule
def _phase(y, start, n):
    return min(1.0, max(0.0, (y - start + 1) / n))


def delta(row, value, booked):
    """One parameter's change, {year: $B, + adds to the deficit}, when it is set to `value` (others at the plan's):
    the registry's reference rule for each `response`. `booked` is booked_rows(). At the plan's value it is zero.
    It is deliberately plain: `shift` moves the booked path in time without re-growing it to the new years' GDP or
    prices, `stretch` re-phases the first years linearly, and `per_unit`/`scale_booked` scale the moved rows from current
    law's value (a plan line is the change from current law; a current-law tax line moves a point at a time, net of the
    income and payroll offset). The page's own rule, to the design's badges, is step 2's."""
    pv, v = float(row["plan_value"]), float(value)
    cl = float(row["current_law_value"]) if row["current_law_value"] != "" else 0.0
    out = {y: 0.0 for y in YEARS}
    for rid, side, share in parse_moves(row["moves"]):
        path = booked[(rid, side)]
        sign = 1.0 if side == "out" else -1.0
        if rid == NETTING and row["response"] == "per_unit":
            # the cap nets each added point at the same figure: a change of points moves it a point at a time, only in
            # the years the cap nets surtax points (never before the surtax starts)
            for y in YEARS:
                n = surtax_netting_points(y)
                out[y] += sign * (v - pv) * (path[y] / n if n else 0.0)
            continue
        if row["response"] == "runs":
            # a threshold: the nearest stored household-model run's share of the moved rows (zero at the plan's point)
            pt, f = nearest_run(parse_runs(row["runs"]), v, pv)
            for y in YEARS:
                out[y] += sign * share * f * path[y]
            continue
        if row["response"] in ("per_unit", "scale_booked"):
            zero = 0.0 if rid.startswith("tax:") else cl   # a plan line is the change from current law
            f = (v - pv) / pv if rid.startswith("tax:") else (v - zero) / (pv - zero) - 1.0
            if row.get("per_unit_share") and not rid.startswith("tax:"):
                f = (v - pv) * float(row["per_unit_share"])   # a measured per-unit figure: a share of the rows per unit
            if rid.startswith("tax:"):
                f *= (1 - TAX_OFFSET)
            for y in YEARS:
                out[y] += sign * share * f * path[y]
        elif row["response"] == "threshold":
            sh = threshold_share(row, v)
            for y in YEARS:
                out[y] += sign * share * (sh[y] - 1.0) * path[y]
        elif row["response"] == "shift":
            k = int(round(v - pv))
            for y in YEARS:
                src = y - k
                new = path.get(src, 0.0) if src >= YEARS[0] else 0.0
                if src > YEARS[-1]:
                    new = path[YEARS[-1]]
                out[y] += sign * share * (new - path[y])
        elif row["response"] == "stretch":
            n0, n1 = int(round(pv)), int(round(v))
            first = next((y for y in YEARS if abs(path[y]) > 1e-9), None)
            if first is None:
                continue
            for y in YEARS:
                a, b = _phase(y, first, n0), _phase(y, first, n1)
                if a > 0:
                    out[y] += sign * share * path[y] * (b / a - 1.0)
    return out


_CURVES = {}


def threshold_curves():
    """{model line: (thresholds, {year: [share of the booked line's base at each threshold]})} from top-income.csv."""
    if not _CURVES:
        with open(TOP_INCOME, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                ts, sh = _CURVES.setdefault(r["line"], ([], {}))
                t = float(r["threshold"])
                if t not in ts:
                    ts.append(t)
                sh.setdefault(int(r["year"]), []).append(float(r["share_of_booked_line"]))
    return _CURVES


def threshold_share(row, value):
    """{year: the base at the line `value` over the base at the booked line}: top-income.csv's grid, interpolated
    linearly in the logarithm of the line (the page does the same)."""
    ts, sh = threshold_curves()[THRESHOLD_LINE[(row["lever_id"], row["param_id"])]]
    v = min(max(float(value), ts[0]), ts[-1])
    i = max(0, min(len(ts) - 2, next((j for j in range(len(ts) - 1) if ts[j + 1] >= v), len(ts) - 2)))
    w = (math.log(v) - math.log(ts[i])) / (math.log(ts[i + 1]) - math.log(ts[i]))
    return {y: sh[y][i] + (sh[y][i + 1] - sh[y][i]) * w for y in YEARS}


# ------------------------------------------------------------------ the check
def check(reg=None, booked=None):
    """Every rule in the module's header. Returns a list of problems (empty when the registry holds)."""
    reg = read() if reg is None else reg
    booked = booked_rows() if booked is None else booked
    probs = []
    seen, lever_ids = set(), []
    for r in reg:
        key = (r["lever_id"], r["param_id"])
        tag = "%s.%s" % key
        if key in seen:
            probs.append("%s: listed twice" % tag)
        seen.add(key)
        if r["lever_id"] not in lever_ids:
            lever_ids.append(r["lever_id"])
        mv = parse_moves(r["moves"])
        if not mv:
            probs.append("%s: moves no booked row" % tag)
        for rid, side, share in mv:
            if (rid, side) not in booked:
                probs.append("%s: moves %s:%s, which is not a row of the booked plan" % (tag, rid, side))
            if not 0 < share <= 1:
                probs.append("%s: share %g for %s outside (0, 1]" % (tag, share, rid))
        try:
            src = source_value(r["plan_source"])
            if abs(float(r["plan_value"]) - src) > 1e-9:
                probs.append("%s: plan value %s, but its booked source (%s) holds %s" % (tag, r["plan_value"], r["plan_source"], _num(src)))
        except (KeyError, ValueError, AttributeError) as e:
            probs.append("%s: plan source unreadable: %s" % (tag, e))
        lo, hi, pv, st = float(r["min"]), float(r["max"]), float(r["plan_value"]), float(r["step"])
        if not lo <= pv <= hi:
            probs.append("%s: plan value %s outside its range %s-%s" % (tag, r["plan_value"], r["min"], r["max"]))
        if st <= 0:
            probs.append("%s: step %s is not positive" % (tag, r["step"]))
        if r["response"] not in RESPONSES:
            probs.append("%s: unknown response %r" % (tag, r["response"]))
        if r["badge"] not in BADGES:
            probs.append("%s: unknown badge %r" % (tag, r["badge"]))
        if r["response"] == "threshold":
            key = (r["lever_id"], r["param_id"])
            if key not in THRESHOLD_LINE:
                probs.append("%s: a threshold parameter with no line in top_income.py" % tag)
            else:
                ts = threshold_curves().get(THRESHOLD_LINE[key], ([], {}))[0]
                if not ts or not ts[0] <= float(r["plan_value"]) <= ts[-1] or float(r["plan_value"]) not in ts:
                    probs.append("%s: top-income.csv has no row at the booked line %s" % (tag, r["plan_value"]))
                elif not (ts[0] <= float(r["min"]) and float(r["max"]) <= ts[-1]):
                    probs.append("%s: its range reaches past top-income.csv's lines" % tag)
        if r["response"] == "runs":
            rs = parse_runs(r.get("runs", ""))
            if not rs:
                probs.append("%s: a runs parameter with no stored runs" % tag)
            elif dict(rs).get(pv) != 0.0:
                probs.append("%s: the stored runs have no plan point (%s) at a zero change" % (tag, r["plan_value"]))
            elif min(p for p, _ in rs) > lo or max(p for p, _ in rs) < hi:
                probs.append("%s: the stored runs do not span its range %s-%s" % (tag, r["min"], r["max"]))
        computable = r["response"] != "threshold" or (r["lever_id"], r["param_id"]) in THRESHOLD_LINE
        if r["response"] in ("shift", "stretch", "per_unit", "scale_booked", "runs", "threshold") and computable \
                and all((m[0], m[1]) in booked for m in mv):
            d = delta(r, r["plan_value"], booked)
            if any(abs(x) > 1e-9 for x in d.values()):
                probs.append("%s: at the plan's value it still changes the budget" % tag)
    if (NETTING, "rec") in booked and ("SETTLEMENT-S04", "rec") in booked:
        for y in YEARS:   # the netting is a part of S04's booked path, never more than all of it
            if abs(booked[(NETTING, "rec")][y]) > abs(booked[("SETTLEMENT-S04", "rec")][y]) + 1e-9:
                probs.append("FY%d: S04's surtax netting is larger than S04 itself" % y)
    if len(lever_ids) != LEVER_COUNT:
        probs.append("%d levers, not %d (DEC-2026-12-11-15, -17)" % (len(lever_ids), LEVER_COUNT))
    for b in booked_bills(booked):
        n = [(r["lever_id"], r["param_id"]) for r in reg if r["param_id"] in (b + ".start", b + ".ramp")]
        if sorted(p for _, p in n) != [b + ".ramp", b + ".start"]:
            probs.append("bill line %s: its start and ramp are on the registry %d times, not once each" % (b, len(n)))
    keys = set(_csv(INCIDENCE_ROWS))
    for r in reg:
        for k in filter(None, r["incidence_key"].split(";")):
            if k not in keys:
                probs.append("%s.%s: incidence key %s is not a row of incidence-rows.csv" % (r["lever_id"], r["param_id"], k))
    return probs


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if levers.csv is stale or a rule breaks")
    ap.add_argument("--print", action="store_true", help="list the levers")
    ap.add_argument("--out", default=OUT, help="where to write the registry (default: the committed levers.csv)")
    a = ap.parse_args()
    booked = booked_rows()
    text = render(booked)
    if a.print:
        for r in csv.DictReader(io.StringIO(text)):
            print("%-18s %-22s %10s %-18s %-13s %s" % (r["lever_id"], r["param_id"], r["plan_value"], r["unit"], r["badge"], r["moves"][:60]))
        return
    if a.check:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text:
                raise SystemExit("levers.csv is stale: run python3 models/tools/budget/scenario-app/levers.py")
        probs = check(read(), booked)
        if probs:
            raise SystemExit("lever registry:\n  " + "\n  ".join(probs))
        reg = read()
        print("levers.csv: %d levers, %d parameters; every move is a booked row, every plan value its booked source's, "
              "every range holds it, every bill line's start and ramp once; no edits = the booked plan"
              % (len({r["lever_id"] for r in reg}), len(reg)))
        return
    probs = check(list(csv.DictReader(io.StringIO(text))), booked)
    if probs:
        raise SystemExit("lever registry:\n  " + "\n  ".join(probs))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s: %d levers, %d parameters, every rule holds" % (
        _rel(a.out) if a.out == OUT else a.out, LEVER_COUNT, text.count("\n") - 1))


if __name__ == "__main__":
    main()
