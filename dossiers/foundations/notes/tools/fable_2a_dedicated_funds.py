#!/usr/bin/env python3
"""Fable session 2a, question 2: each dedicated fund sized to what it needs plus a cushion.

Analysis only: reads committed model outputs, changes nothing, books nothing. Prints the tables that
`dossiers/foundations/notes/fable-2a-dedicated-funds.md` quotes. Run from the repository root:

    python3 dossiers/foundations/notes/tools/fable_2a_dedicated_funds.py

Reads: models/data/recovery-budget.json (case `mixed`, the booked plan), models/data/whole-federal-budget.csv,
models/data/fiscal-baseline.csv, models/data/inputs/funds-ss-economics.csv, funds-parameters.csv.

Method, in short:
- Social Security: the booked income and cost rates (percent of taxable payroll) and the fund engine's own reserve
  formula (models/tools/budget/engine/funds-model.py run_ss) are reproduced first, as a check. Then, from the first
  year the reserve reaches the cushion, income is set each year so the reserve at the start of the next year equals
  the cushion times that year's cost. The difference from booked income is what the fund over-raises.
- Whole budget: that difference (in the budget's dollars, via the model's macro translation factor) is added to the
  primary deficit and rolled into debt with fiscal-model.py's marginal_rate and debt_roll formulas.
- The general revenue that would then reach the debt goal is solved as a constant share of GDP from FY2036, phased
  in over FY2032-36 (the shape notes/debt-gap-results.md uses).
"""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = json.loads((ROOT / "models/data/recovery-budget.json").read_text())["cases"]["mixed"]
ROWS = {r["year"]: r for r in D["rows"]}
YB = range(2029, 2057)   # budget years reported

# ---- Trustees economics, as funds-model.py interpolates them ----
ECON = {}
with (ROOT / "models/data/inputs/funds-ss-economics.csv").open() as fh:
    for r in csv.DictReader(fh):
        ECON[int(r["year"])] = (float(r["taxable_payroll_bn"]), float(r["gdp_bn"]), float(r["interest_factor"]))
ECON[2025] = (ECON[2026][0] / (ECON[2027][0] / ECON[2026][0]), ECON[2026][1] / (ECON[2027][1] / ECON[2026][1]), 1.0)


def _geo(t, k):
    ys = sorted(ECON)
    if t in ECON:
        return ECON[t][k]
    if t > ys[-1]:
        a, b = ys[-2], ys[-1]
        return ECON[b][k] * (ECON[b][k] / ECON[a][k]) ** ((t - b) / (b - a))
    a = max(y for y in ys if y < t)
    b = min(y for y in ys if y > t)
    return ECON[a][k] * (ECON[b][k] / ECON[a][k]) ** ((t - a) / (b - a))


def payroll(t): return _geo(t, 0)
def tgdp(t): return _geo(t, 1)
def trate(t): return _geo(t, 2) / _geo(t - 1, 2) - 1


P = {}
with (ROOT / "models/data/inputs/funds-parameters.csv").open() as fh:
    for r in csv.DictReader(fh):
        P[r["key"]] = r["value"]

# ---- the budget's own rates and debt (fiscal-model.py marginal_rate, debt_roll) ----
BASE = {}
with (ROOT / "models/data/fiscal-baseline.csv").open() as fh:
    for r in csv.DictReader(fh):
        if r["implied_rate"]:
            BASE[int(r["year"])] = {k: float(r[k]) for k in ("gdp", "implied_rate", "cbo_avg_rate", "note10", "bill3m") if r[k]}


def marginal_rate(y):
    r = BASE[y]
    if y <= 2036:
        return max(r["cbo_avg_rate"], 0.4 * r["bill3m"] + 0.6 * r["note10"]) / 100
    return r["implied_rate"] / 100


def debt_roll(primary):
    """Extra debt from an extra primary deficit path {year: $B}; half a year's interest on the year's own flow."""
    out, prev = {}, 0.0
    for y in range(2026, 2057):
        r = marginal_rate(y)
        i = r * prev + r * primary.get(y, 0.0) / 2
        prev = prev + primary.get(y, 0.0) + i
        out[y] = prev
    return out


WFB = {}
with (ROOT / "models/data/whole-federal-budget.csv").open() as fh:
    for r in csv.DictReader(fh):
        WFB[(r["scenario"], int(r["year"]))] = r
GDP = {y: float(WFB[("booked_plan", y)]["gdp_bn"]) for y in YB}
DEBT = {y: float(WFB[("booked_plan", y)]["debt_public_bn"]) for y in YB}


def debt_pct(extra_primary):
    x = debt_roll(extra_primary)
    return {y: 100 * (DEBT[y] + x[y]) / GDP[y] for y in YB}


def shape(y):
    """notes/debt-gap-results.md's shape: nothing to FY2031, phased in over FY2032-36, then a constant share of GDP."""
    return min(1.0, max(0.0, (y - 2031) / 5))


def revenue_for_goal(extra_primary, goal=100.0, by=2056):
    """Smallest constant share of GDP (percent, from FY2036, phased FY2032-36) that puts debt under `goal` by `by`."""
    lo, hi = 0.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        p = {y: extra_primary.get(y, 0.0) - mid / 100 * GDP[y] * shape(y) for y in YB}
        if debt_pct(p)[by] < goal: hi = mid
        else: lo = mid
    return hi


# ---- Social Security ----
SS = {r["year"]: r for r in D["ss"]["rows"]}
SS_YEARS = sorted(SS)


def ss_check():
    R = float(P["ss_reserve_2025"]); worst = 0.0
    for t in SS_YEARS:
        r = trate(t)
        R = R * (1 + r) + (SS[t]["income"] - SS[t]["cost"]) / 100 * payroll(t) * (1 + r / 2)
        worst = max(worst, abs(R - SS[t]["reserve"]))
    return worst


def cost_bn(t):
    """A year's cost in the Trustees' dollars; the year after the last is grown at the last year's growth."""
    if t in SS: return SS[t]["cost"] / 100 * payroll(t)
    last = SS_YEARS[-1]
    return cost_bn(last) * cost_bn(last) / cost_bn(last - 1)


def ss_cushion(target):
    """Hold the reserve at `target` years of the next year's cost from the first year the booked reserve reaches it.
    Returns {year: dict(income_rate, booked_rate, delta_bn (Trustees' dollars; negative = raise less), reserve, ratio)}."""
    out = {}; R = float(P["ss_reserve_2025"]); held = False
    for t in SS_YEARS:
        r = trate(t); pay = payroll(t); c = cost_bn(t)
        booked_end = R * (1 + r) + (SS[t]["income"] / 100 * pay - c) * (1 + r / 2)
        if not held and t >= 2031 and booked_end >= target * cost_bn(t + 1):
            held = True
        if held:
            inc_bn = (target * cost_bn(t + 1) - R * (1 + r)) / (1 + r / 2) + c
            end = target * cost_bn(t + 1)
        else:
            inc_bn = SS[t]["income"] / 100 * pay; end = booked_end
        out[t] = dict(income_rate=100 * inc_bn / pay, booked_rate=SS[t]["income"], cost_rate=SS[t]["cost"],
                      delta_bn=inc_bn - SS[t]["income"] / 100 * pay, reserve=end, ratio=end / cost_bn(t + 1), held=held)
        R = end
    return out


OFFSET = 0.125   # recovery-budget/assumptions.json social_security.income_tax_offset_fraction: a payroll tax cut raises taxable pay


def ss_primary(target, offset=OFFSET):
    """Extra unified primary deficit, the budget's dollars, from Social Security raising only what the cushion needs."""
    c = ss_cushion(target)
    return {y: -c[y]["delta_bn"] * ROWS[y]["macro_translation"] * (1 - offset) for y in YB}


def fallback_points(t):
    """SS-7.01's fallback as booked (recovery-budget/assumptions.json): 0.1 point a year from 2037 to one point in 2046."""
    return min(1.0, max(0.0, (t - 2037 + 1) / 10))


def ss_no_fallback():
    """The booked path without the fallback rate: {year: dict(delta_bn, reserve, ratio)}."""
    out = {}; R = float(P["ss_reserve_2025"])
    for t in SS_YEARS:
        r = trate(t); pay = payroll(t)
        inc = SS[t]["income"] - fallback_points(t)
        R = R * (1 + r) + (inc - SS[t]["cost"]) / 100 * pay * (1 + r / 2)
        out[t] = dict(delta_bn=-fallback_points(t) / 100 * pay, reserve=R, ratio=R / cost_bn(t + 1))
    return out


def ss_balance(cut):
    """75-year actuarial balance, % of taxable payroll, with `cut(t)` points taken off booked income (funds-model.py
    run_ss's formula: the Trustees' summarized rates with the ending-fund target). Returns (balance, rows)."""
    pv = {t: 1 / _geo(t, 2) for t in range(2025, 2102)}
    R = R0 = float(P["ss_reserve_2025"]); rows = []
    for t in SS_YEARS:
        r = trate(t); inc = SS[t]["income"] - cut(t); c = SS[t]["cost"]; start = R
        R = R * (1 + r) + (inc - c) / 100 * payroll(t) * (1 + r / 2)
        rows.append(dict(year=t, income=inc, cost=c, reserve=R, tfr=100 * start / (c / 100 * payroll(t))))
    pv_inc = sum(x["income"] / 100 * payroll(x["year"]) * pv[x["year"]] for x in rows) + R0
    pv_cost = sum(x["cost"] / 100 * payroll(x["year"]) * pv[x["year"]] for x in rows) + rows[-1]["cost"] / 100 * payroll(2101) * pv[2100]
    return 100 * (pv_inc - pv_cost) / sum(payroll(t) * pv[t] for t in SS_YEARS), rows


def room_under_75(shape, target=0.0):
    """Largest multiple of `shape(t)` (payroll points) that can come off booked income with the balance still at `target`."""
    lo, hi = 0.0, 5.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if ss_balance(lambda t: mid * shape(t))[0] > target: lo = mid
        else: hi = mid
    return lo


def table(head, rows):
    print("| " + " | ".join(head) + " |"); print("| " + " | ".join(["---"] + ["---:"] * (len(head) - 1)) + " |")
    for r in rows: print("| " + " | ".join(str(x) for x in r) + " |")
    print()


def main():
    Ys = (2031, 2035, 2040, 2045, 2050, 2056)
    print("## Check\n")
    print(f"Social Security's booked reserve path rebuilt from its income and cost rates: largest difference ${ss_check():.3f}B.\n")
    b0 = debt_pct({})
    print("Booked debt, % of GDP: " + ", ".join(f"FY{y} {b0[y]:.2f}" for y in (2035, 2040, 2050, 2056)) + "\n")
    x058 = debt_pct({y: -0.58 / 100 * GDP[y] * shape(y) for y in YB})
    print(f"Check against debt-gap-results.md part 4: 0.58% of GDP from FY2036 gives FY2056 debt {x058[2056]:.1f}% (that note: 99.2).\n")

    print("## 1. The funds as booked: reserve against a year's cost\n")
    rows = []
    for y in Ys:
        s = SS[y]; hf = D["health_fund"][str(y)]; nx = D["health_fund"].get(str(y + 1), hf)
        ed = next(r for r in D["education"]["rows"] if r["year"] == y)
        lv = next(r for r in D["leave"]["rows"] if r["year"] == y)
        hi = next(r for r in D["hi"]["rows"] if r["year"] == y)
        f = ROWS[y]["macro_translation"]
        hic = hi["cost"] / 100 * payroll(y) * float(P["hi_payroll_ratio"])
        rows.append([f"FY{y}", f"{s['reserve'] * f:,.0f}", f"{100 * s['reserve'] / cost_bn(y + 1):.0f}%",
                     f"{hi['reserve'] * f:,.0f}" if y < 2035 else "folded in", f"{100 * hi['reserve'] / hic:.0f}%" if y < 2035 else "",
                     f"{hf['reserve']:,.0f}", f"{100 * hf['reserve'] / max(nx['spending'], 1e-9):.0f}%" if hf["spending"] else "",
                     f"{lv['reserve'] * f:,.0f}", f"{100 * lv['reserve'] / max(lv['benefits'] + lv['administration'], 1e-9):.0f}%",
                     f"{ed['reserve']:,.0f}", f"{100 * ed['ratio']:.0f}%"])
    table(["Year", "Social Security reserve, $B", "of a year's cost", "Medicare HI, $B", "of cost", "Health fund, $B", "of cost",
           "Paid leave, $B", "of cost", "Education, $B", "of cost"], rows)

    print("Social Security's reserve ratio by year (end-of-year reserve over next year's cost): " +
          ", ".join(f"{y} {100 * SS[y]['reserve'] / cost_bn(y + 1):.0f}%" for y in (2029, 2031, 2033, 2036, 2037, 2038, 2039, 2040, 2041, 2042, 2043, 2060, 2070, 2080, 2090, 2100)) + "\n")
    for T in (1.0, 1.25, 1.5):
        yr = next(t for t in SS_YEARS if t >= 2031 and SS[t]["reserve"] >= T * cost_bn(t + 1))
        print(f"Booked reserve first reaches {T:.0%} of the next year's cost at the end of {yr}.")
    print()

    print("## 2. Social Security raising what it needs plus the cushion\n")
    for T in (1.0, 1.25, 1.5):
        c = ss_cushion(T); rows = []
        for y in (2040, 2042, 2045, 2050, 2056, 2065, 2075, 2085, 2100):
            f = ROWS[y]["macro_translation"] if y in ROWS else None
            rows.append([y, f"{c[y]['cost_rate']:.2f}", f"{c[y]['booked_rate']:.2f}", f"{c[y]['income_rate']:.2f}",
                         f"{c[y]['income_rate'] - c[y]['booked_rate']:+.2f}",
                         f"{c[y]['delta_bn'] * f:+,.0f}" if f else "", f"{100 * c[y]['delta_bn'] * f / GDP[y]:+.2f}" if f else "",
                         f"{SS[y]['reserve'] * (f or 1):,.0f}" if f else f"{SS[y]['reserve']:,.0f}*",
                         f"{c[y]['reserve'] * (f or 1):,.0f}" if f else f"{c[y]['reserve']:,.0f}*"])
        print(f"### Cushion {T:.0%} of a year's cost\n")
        table(["Year", "Cost, % of payroll", "Booked income", "Income needed", "Difference, points", "Difference, $B",
               "% of GDP", "Booked reserve, $B", "Reserve with cushion, $B"], rows)
        tot = sum(c[y]["delta_bn"] * ROWS[y]["macro_translation"] for y in YB)
        print(f"Raised above need, FY2029-56: ${-tot:,.0f}B. (* after FY2056: the Trustees' dollars.)\n")

    print("## 3. The whole budget\n")
    cases = [("Booked plan", {})]
    for T in (1.0, 1.25, 1.5):
        cases.append((f"Social Security raises need plus a {T:.0%} cushion", ss_primary(T)))
    cases.append(("... 125%, before the income-tax offset", ss_primary(1.25, 0.0)))
    nf = ss_no_fallback()
    cases.append(("Only the fallback payroll rate (SS-7.01) never fires", {y: -nf[y]["delta_bn"] * ROWS[y]["macro_translation"] * (1 - OFFSET) for y in YB}))
    rows = []
    for name, p in cases:
        d = debt_pct(p)
        rows.append([name, f"{d[2040]:.1f}", f"{d[2045]:.1f}", f"{d[2050]:.1f}", f"{d[2056]:.1f}",
                     f"{p.get(2056, 0.0):+,.0f}", f"{revenue_for_goal(p):.2f}", f"{revenue_for_goal(p) / 100 * GDP[2040]:,.0f}"])
    table(["Case", "Debt FY2040, % of GDP", "FY2045", "FY2050", "FY2056", "Added primary deficit FY2056, $B",
           "General revenue for debt under 100% by FY2056, % of GDP from FY2036", "that share in FY2040, $B"], rows)

    print("Without the fallback rate, Social Security's reserve ratio: " + ", ".join(f"{y} {100 * nf[y]['ratio']:.0f}%" for y in (2040, 2045, 2050, 2056, 2060, 2065, 2070, 2075, 2080)) +
          "; first below 100% after 2040 in " + str(next((y for y in SS_YEARS if y > 2040 and nf[y]["ratio"] < 1.0), "never")) +
          "; depleted in " + str(next((y for y in SS_YEARS if nf[y]["reserve"] < 0), "never (to 2100)")) + ".\n")
    print("Overall deficit, $B (% of GDP), booked and with the 125% cushion:\n")
    p = ss_primary(1.25); x = debt_roll(p); rows = []
    for y in (2040, 2045, 2050, 2056):
        bd = float(WFB[("booked_plan", y)]["deficit_bn"]); nd = bd + (x[y] - x[y - 1])
        rows.append([f"FY{y}", f"{bd:,.0f} ({100 * bd / GDP[y]:.2f}%)", f"{nd:,.0f} ({100 * nd / GDP[y]:.2f}%)", f"{p[y]:+,.0f}", f"{x[y] - x[y - 1] - p[y]:+,.0f}"])
    table(["Year", "Booked", "With the cushion rule", "of which less Social Security revenue (net)", "of which more interest"], rows)

    print("## 3b. Keeping the 75-year test: how much Social Security revenue could come down\n")
    bal, brow = ss_balance(lambda t: 0.0)
    print(f"Booked 75-year balance: {bal:+.3f}% of taxable payroll (recovery-budget.json: {D['ss']['balance']:+.3f}). "
          f"Reserve ratio in the last six years: " + ", ".join(f"{x['tfr']:.0f}%" for x in brow[-6:]) + ".\n")
    # SS-7.01 as decided: 0.1 point a year from 2037 until the reports show balance. The rule's own path is the booked
    # steps stopped at the first tenth of a point that leaves the balance at zero or better (review of #569).
    cap = next(c / 10 for c in range(0, 11) if ss_balance(lambda t, c=c: max(0.0, fallback_points(t) - c / 10))[0] >= 0)
    cut = lambda t: max(0.0, fallback_points(t) - cap)
    b2, rw = ss_balance(cut)
    pr = {y: cut(y) / 100 * payroll(y) * ROWS[y]["macro_translation"] * (1 - OFFSET) for y in YB}
    gv = lambda y: cut(y) / 100 * payroll(y) * ROWS[y]["macro_translation"]
    print(f"SS-7.01 on its own rule (0.1 point a year, stopping when the balance is zero or better): stops at {cap:.1f} of a point "
          f"in {2036 + round(cap * 10)}; balance {b2:+.3f}; revenue below booked ${gv(2040):,.0f}B in FY2040 and ${gv(2056):,.0f}B in FY2056; "
          f"debt FY2056 {debt_pct(pr)[2056]:.1f}%; general revenue for the goal {revenue_for_goal(pr):.2f}% of GDP; "
          f"reserve ratio in 2100 {rw[-1]['tfr']:.0f}%.\n")
    shapes = [("A smaller fallback on the same schedule", fallback_points),
              ("The same cut every year from 2037", lambda t: 1.0 if t >= 2037 else 0.0),
              ("A cut in 2037-2056 only, booked rates after", lambda t: 1.0 if 2037 <= t <= 2056 else 0.0)]
    rows = []
    for target, tname in ((0.0, "balance at zero"), (-0.25, "balance at the fallback's trigger, -0.25")):
        for name, shp in shapes:
            k = room_under_75(shp, target); b2, rw = ss_balance(lambda t: k * shp(t))
            p = {y: k * shp(y) / 100 * payroll(y) * ROWS[y]["macro_translation"] * (1 - OFFSET) for y in YB}
            g = lambda y: k * shp(y) / 100 * payroll(y) * ROWS[y]["macro_translation"]
            dep = next((x["year"] for x in rw if x["reserve"] < 0), None)
            rows.append([tname, name, f"{k * shp(2046):.2f}", f"{g(2040):,.0f}", f"{g(2056):,.0f}", f"{debt_pct(p)[2056]:.1f}",
                         f"{revenue_for_goal(p):.2f}", dep or "none to 2100", f"{rw[-1]['tfr']:.0f}%"])
    table(["Test", "Shape of the cut", "Payroll points off in 2046", "Revenue given up FY2040, $B", "FY2056, $B", "Debt FY2056, % of GDP",
           "General revenue for debt under 100% by FY2056, % of GDP", "Depletion", "Reserve ratio in 2100"], rows)

    print("## 4. What a cushion would be for the funds the general fund supports\n")
    rows = []
    for y in (2035, 2040, 2050, 2056):
        hf = D["health_fund"][str(y)]; ed = next(r for r in D["education"]["rows"] if r["year"] == y)
        lv = next(r for r in D["leave"]["rows"] if r["year"] == y); f = ROWS[y]["macro_translation"]
        lc = (lv["benefits"] + lv["administration"]) * f
        own = hf["sources"]
        rows.append([f"FY{y}", f"{hf['spending']:,.0f}", f"{hf['transfer']:,.0f}", f"{own:,.0f}", f"{hf['reserve']:,.0f}",
                     f"{1.25 * hf['spending']:,.0f}", f"{100 * 1.25 * hf['spending'] / GDP[y]:.1f}%", f"{1.25 * own:,.0f}",
                     f"{ed['outlays']:,.0f}", f"{ed['grant']:,.0f}", f"{ed['reserve']:,.0f}", f"{1.25 * ed['outlays']:,.0f}",
                     f"{lc:,.0f}", f"{lv['reserve'] * f:,.0f}", f"{1.25 * lc:,.0f}"])
    table(["Year", "Health fund spending (increment to baseline), $B", "general-fund transfer", "its own sources", "booked reserve",
           "125% of spending", "as % of GDP", "125% of own sources", "Education outlays", "general-fund grant", "booked reserve",
           "125% of outlays", "Paid leave cost", "booked reserve", "125% of cost"], rows)
    lvr = [(r["year"], r["reserve"] / (r["benefits"] + r["administration"])) for r in D["leave"]["rows"] if r["benefits"] > 0]
    print("Paid leave's reserve first reaches a year's cost in " + str(next((y for y, q in lvr if q >= 1.0), "not by 2100")) +
          "; 150% in " + str(next((y for y, q in lvr if q >= 1.5), "not by 2100")) + ".")
    edr = [(r["year"], r["ratio"]) for r in D["education"]["rows"]]
    print("The education fund's reserve first reaches a year's outlays in " + str(next((y for y, q in edr if q >= 1.0), "never")) +
          f"; 150% in {next((y for y, q in edr if q >= 1.5), 'never')}; it is {edr[-1][1]:.1f} years of outlays in {edr[-1][0]}.\n")

    print("## 5. All the reserves together, FY2056\n")
    y = 2056; f = ROWS[y]["macro_translation"]; hf = D["health_fund"][str(y)]
    ed = next(r for r in D["education"]["rows"] if r["year"] == y); lv = next(r for r in D["leave"]["rows"] if r["year"] == y)
    lc = (lv["benefits"] + lv["administration"]) * f
    ssc = cost_bn(y + 1) * f
    rows = [["Social Security", f"{SS[y]['reserve'] * f:,.0f}", f"{1.25 * ssc:,.0f}", f"{SS[y]['reserve'] * f - 1.25 * ssc:+,.0f}"],
            ["Health fund", f"{hf['reserve']:,.0f}", f"{1.25 * hf['spending']:,.0f}", f"{hf['reserve'] - 1.25 * hf['spending']:+,.0f}"],
            ["Education", f"{ed['reserve']:,.0f}", f"{1.25 * ed['outlays']:,.0f}", f"{ed['reserve'] - 1.25 * ed['outlays']:+,.0f}"],
            ["Paid leave", f"{lv['reserve'] * f:,.0f}", f"{1.25 * lc:,.0f}", f"{lv['reserve'] * f - 1.25 * lc:+,.0f}"]]
    table(["Fund", "Booked reserve, $B", "A 125% cushion, $B", "Booked above (+) or below (−) the cushion"], rows)
    print(f"GDP in FY2056: ${GDP[y]:,.0f}B.")


if __name__ == "__main__":
    sys.exit(main())
