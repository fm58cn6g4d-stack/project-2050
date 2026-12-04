#!/usr/bin/env python3
"""States' payment re-check (DEC-2026-12-03-07): what-if pricing only.

Analysis only: reads committed model files, changes nothing, books nothing. Prints the tables that
`dossiers/foundations/notes/states-payment-recheck.md` quotes. Run from the repository root:

    python3 dossiers/foundations/notes/tools/states_payment_recheck.py

Reads:
- the booked component paths of HLT-7 and HLT-9 through the engine's own row_path
  (models/tools/budget/engine/fiscal-model.py; models/data/inputs/fiscal-components.csv and fiscal-years.csv);
- S05, G1 A's increment, from models/data/inputs/settlement-paths.csv;
- the booked whole budget from models/data/whole-federal-budget.csv (scenario booked_plan);
- interest rates from models/data/fiscal-baseline.csv.

Method:
- Health (HLT-7.17): the states pay 100% of their former Medicaid spending for the people who move. The model books
  it in two equal halves: 50% netted inside HLT-7/plan-spending and 50% as HLT-7/states-payment (fiscal-years.csv
  notes). The health payment is therefore twice the HLT-7/states-payment component.
- Long-term care (HLT-9.09): HLT-9/states-payment is the 50% payment; S05 (G1 A) adds the same amount again, so the
  payment at 100% is twice the component.
- "Struck" means the payment stops from a given fiscal year and nothing replaces it: the lost receipts are added to
  the primary deficit and rolled into debt with fiscal-model.py's marginal_rate and debt_roll formulas (the same
  method as fable_2a_dedicated_funds.py), on top of the booked debt.
"""
import csv
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "models/tools"))
_s = importlib.util.spec_from_file_location("rb_fiscal", ROOT / "models/tools/budget/engine/fiscal-model.py")
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
B = F.read_baseline(ROOT / "models/data/fiscal-baseline.csv")

YB = range(2029, 2057)
SHOW = (2031, 2033, 2035, 2040, 2045, 2050, 2056)


def component(owner, name):
    for n, amt, p in F.PR.COMPONENTS[owner]:
        if n == name:
            return F.row_path(B, amt, p, p.get("years"))
    raise KeyError(owner + "/" + name)


# ---- the payments as booked (positive = receipts to the plan's fund) ----
HEALTH = {y: -2 * component("HLT-7", "states-payment").get(y, 0.0) for y in YB}
LTC50 = {y: -component("HLT-9", "states-payment").get(y, 0.0) for y in YB}
with (ROOT / "models/data/inputs/settlement-paths.csv").open() as fh:
    s05 = next(r for r in csv.DictReader(fh) if r["id"] == "S05")
S05 = {y: -float(s05["y%d" % y]) for y in YB}
LTC = {y: LTC50[y] + S05[y] for y in YB}
ALL = {y: HEALTH[y] + LTC[y] for y in YB}
PLAN_SPENDING = component("HLT-7", "plan-spending")
# The single plan's gross cost in FY2040, $B: health-cost-review.md, the sources table ("Total 7,345").
# HLT-7/plan-spending is net of the federal money replaced and of half the states' payment, so a benefit cut is
# sized against this gross figure, not that line.
PLAN_GROSS_2040 = 7345.0
LTC_GROSS = {y: component("HLT-9", "home-care-benefit")[y] + component("HLT-9", "institutional-care-part")[y] for y in YB}

# ---- the booked whole budget ----
WFB = {}
with (ROOT / "models/data/whole-federal-budget.csv").open() as fh:
    for r in csv.DictReader(fh):
        if r["scenario"] == "booked_plan":
            WFB[int(r["year"])] = {k: float(v) for k, v in r.items() if k not in ("scenario",)}
GDP = {y: WFB[y]["gdp_bn"] for y in YB}


def debt_roll(primary):
    """Extra debt and interest from an extra primary deficit path {year: $B} (fiscal-model.py debt_roll)."""
    I, D = F.debt_roll(B, primary, start_year=2026)
    return I, D


def case(primary):
    I, D = debt_roll(primary)
    out = {}
    for y in YB:
        deficit = WFB[y]["deficit_bn"] + primary.get(y, 0.0) + I[y]
        debt = WFB[y]["debt_public_bn"] + D[y]
        out[y] = dict(extra_primary=primary.get(y, 0.0), extra_interest=I[y], extra_deficit=primary.get(y, 0.0) + I[y],
                      deficit=deficit, deficit_pct=100 * deficit / GDP[y], debt_pct=100 * debt / GDP[y],
                      extra_debt_pct=100 * D[y] / GDP[y])
    return out


def from_year(path, y0, k=1.0):
    return {y: (k * v if y >= y0 else 0.0) for y, v in path.items()}


def show_payments():
    print("## The payments as booked ($B, receipts; % of GDP in FY2040)")
    print("| | " + " | ".join("FY%d" % y for y in SHOW) + " | FY2030-39 |")
    print("|---" * (len(SHOW) + 2) + "|")
    for label, p in (("Health, 100% (HLT-7.17)", HEALTH), ("  of which netted in plan-spending", {y: HEALTH[y] / 2 for y in YB}),
                     ("  of which HLT-7/states-payment", {y: HEALTH[y] / 2 for y in YB}),
                     ("Long-term care, 100% (HLT-9.09 + S05)", LTC), ("  of which HLT-9/states-payment (50%)", LTC50),
                     ("  of which S05, G1 A's increment", S05), ("**Both**", ALL)):
        print("| %s | %s | %.1f |" % (label, " | ".join("%.1f" % p[y] for y in SHOW), sum(p[y] for y in range(2030, 2040))))
    print("FY2040 both as %% of GDP: %.2f%%" % (100 * ALL[2040] / GDP[2040]))
    print("Scale, FY2040: plan spending line %.1f; LTC gross (home care + institutional part) %.1f" % (PLAN_SPENDING[2040], LTC_GROSS[2040]))


CASES = [
    ("Booked (nothing struck)", {}),
    ("Long-term care payment struck from FY2035 (all of it)", LTC),
    ("Health payment struck from FY2031 (all of it)", HEALTH),
    ("Joint: one ruling ends both, from the start", ALL),
    ("Joint, ruling takes effect FY2034 (earlier collections kept)", from_year(ALL, 2034)),
    ("Joint, ruling takes effect FY2036", from_year(ALL, 2036)),
    ("G1 A undone only: long-term care back to 50% (not a court case)", S05),
    ("Fallback: opt-in redesign, states keep 10% (all states join)", {y: 0.10 * ALL[y] for y in YB}),
    ("Fallback: opt-in redesign, states keep 15% (all states join)", {y: 0.15 * ALL[y] for y in YB}),
    ("Opt-in redesign at 10%, plus holdouts worth 20% of the payment", {y: 0.10 * ALL[y] + 0.9 * 0.20 * ALL[y] for y in YB}),
]


def show_cases():
    print()
    print("## Whole budget: deficit and debt held by the public (% of GDP)")
    print("| Case | Deficit FY2035 | Deficit FY2040 | Deficit FY2056 | Debt FY2040 | Debt FY2056 | Extra debt FY2056 ($B) | Extra deficit FY2030-39 ($B) |")
    print("|---|---|---|---|---|---|---|---|")
    for label, p in CASES:
        c = case(p)
        _, D = debt_roll(p)
        print("| %s | %.2f%% | %.2f%% | %.2f%% | %.1f%% | %.1f%% | %.0f | %.0f |" % (
            label, c[2035]["deficit_pct"], c[2040]["deficit_pct"], c[2056]["deficit_pct"], c[2040]["debt_pct"],
            c[2056]["debt_pct"], D[2056], sum(c[y]["extra_deficit"] for y in range(2030, 2040))))
    print()
    print("## Joint case, year by year ($B)")
    c = case(ALL)
    print("| FY | Lost receipts | Extra interest | Deficit as booked | Deficit if struck | Debt % booked | Debt % if struck |")
    print("|---|---|---|---|---|---|---|")
    for y in (2031, 2033, 2035, 2037, 2040, 2045, 2050, 2056):
        print("| %d | %.1f | %.1f | %.1f | %.1f | %.1f%% | %.1f%% |" % (y, c[y]["extra_primary"], c[y]["extra_interest"],
              WFB[y]["deficit_bn"], c[y]["deficit"], WFB[y]["debt_public_pct_gdp"], c[y]["debt_pct"]))


def show_fallbacks():
    print()
    print("## Replacement sizes, FY2040 and FY2056")
    pt = 243.4 / 1.09   # 2-settlement.md part 5: $243.4B in FY2040 is +1.09 base-rate points
    for label, p in (("Long-term care", LTC), ("Health", HEALTH), ("Both", ALL)):
        print("- %s: FY2040 %.1f = %.2f points of the health contribution's base rate (at $%.0fB a point, settlement part 5);"
              " %.1f%% of the plan's gross cost ($%.0fB); %.1f%% of LTC gross. FY2056 %.1f (%.2f%% of GDP)." % (
                  label, p[2040], p[2040] / pt, pt, 100 * p[2040] / PLAN_GROSS_2040, PLAN_GROSS_2040, 100 * p[2040] / LTC_GROSS[2040],
                  p[2056], 100 * p[2056] / GDP[2056]))


if __name__ == "__main__":
    show_payments()
    show_cases()
    show_fallbacks()
