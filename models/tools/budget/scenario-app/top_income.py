#!/usr/bin/env python3
"""top_income.py: income above a line, from IRS Statistics of Income, for the scenario app's top-income thresholds.

Role: the small model of round 3's step 8 (`dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md`,
part 2, "Threshold above about $1M", and part 3, step 8; `DEC-2026-12-11-17`). It gives, for any line and any budget
year FY2029-2056, how much income sits above the line, so the app can price a change in the line of three of the plan's
top-end taxes against their booked paths: the AGI surtax (S14 and S23, 3 points above $100K single / $200K joint), C43
(a 45% bracket above $5M) and HS3 (capital gains and dividends taxed as ordinary income above $1M). It also checks
itself against those three lines' booked revenue at their booked lines (`check()`), and writes the figures the lever
registry reads (`models/data/budget/scenario-app/top-income.csv`). Status: working estimate, built December 11, 2026.
It books nothing and moves no booked figure; the app's threshold levers start at the booked lines, where they change
nothing.

    python3 models/tools/budget/scenario-app/top_income.py            # rewrite top-income.csv and print the check
    python3 models/tools/budget/scenario-app/top_income.py --check    # fail if top-income.csv is stale or the check fails
    python3 models/tools/budget/scenario-app/top_income.py --print    # the bases and the check, as a table

The data (library sources, saved verbatim by `library/fetch_public.py`; read here from those text files):
  * SRC-6214, Publication 1304 table 1.1, tax year 2023: returns, AGI and taxable income by size of AGI;
  * SRC-6215, table 1.2: the same by filing status (the surtax's line is $100K single, $200K joint);
  * SRC-6216, table 1.4: income by source and size of AGI (qualified dividends, capital gains, for HS3).
Tax year 2023 is the latest the IRS has published in full (Publication 1304, March 2026).

The method:
  1. **The distribution above each bracket line is Pareto inside each bracket.** For each filing status and each SOI
     bracket [lo, hi), a Pareto density with its own shape a is fitted so that the bracket's number of returns and its
     AGI are matched exactly (`Bracket`); the top bracket ($10M or more) is a Pareto tail, a = mean / (mean - $10M).
     Income above any line T is then exact at every bracket line and smooth between them.
  2. **Grown to each budget year on the baseline's income path.** Every return's AGI grows with nominal GDP from tax
     year 2023 (`models/data/fiscal-baseline.csv`, the baseline the budget model uses; FY2023 actual to FY2056), so the
     distribution's shape is held. A line is in 2026 dollars and indexed to prices (CBO's CPI-U, February 2026, then
     2.3% a year: `models/tools/budget/parameters.csv` cpi.growth), as the booked surtax's household key reads it
     (`fiscal_revision.SUR_THRESH`, "FY2040 incomes at today's prices"). Income above a fixed real line therefore grows
     faster than GDP, as real incomes rise.
  3. **The base each line taxes.** The surtax: AGI above the line by filing status (heads of household, single and
     married filing separately at half the joint line, `fiscal_revision`'s convention). C43: taxable income above the
     line (each bracket's taxable income per dollar of AGI, table 1.2), all of it ordinary in the plan because HS3 taxes
     gains and dividends above $1M as ordinary income. HS3: gains and qualified dividends in the part of AGI above the
     line, stacked on top as the law stacks them (each bracket's share of AGI from table 1.4: qualified dividends,
     Schedule D net gains and capital gain distributions; short-term gains, taxed as ordinary already, are inside the
     Schedule D figure and not split out).
  4. **The rate on that base** (`LINES`): the surtax's 3 points; C43's 4.4 points (45% against the plan's 40.6% top
     rate: G3's 39.6% and C18's point); HS3's 18.6 points (40.6% against 20% plus C18's 2 points on gains and dividends).
  5. **People's response**, the stack note's rule (`dossiers/foundations/notes/stack-2026-11-16.md`, part 3.1 and
     "Method and sources"): income above a line moves with the net-of-tax rate at the elasticity of taxable income e,
     z = ((1 - t1) / (1 - t0))^e, and the share of the statutory change kept is (t1 z - t0) / (t1 - t0), counting every
     federal tax on the income lost. e is 0.25, the project's working figure, in the range 0.12-0.40 (Saez, Slemrod and
     Giertz's; EV-CAR-720's 0.57 for the top lies above it).

How the app uses it (the lever registry, `levers.py`): a threshold lever scales the line's booked path by the model's
static base at the new line over its static base at the booked line, year by year: the booked score's own yield per
dollar of base is kept, so at the booked line nothing moves, and only the model's shape, exact at every bracket line,
enters the figure. People's response to the change is a labeled range beside it, never in the totals: the returns
between the two lines respond (their top rate moves), those above both do not, at the plan's own combined rates
(`t0_plan`), from `split()` and `card_figures()`.

The check (`check()`): at the booked lines, FY2040, the booked revenue against the model's, rate x base x the share kept
after people's response measured from the rate the line's score started at (`t0_score`), at e 0.12 / 0.25 / 0.40. The
stated tolerance: the booked figure lies inside that range. `--check` holds the line whose booked figure is a published
score (the surtax: CBO's option 46 less the plan's 15% allowance) and reports the others, whose booked figures are a
scenario's figure (C43, REV-SC1) and a project estimate (HS3). The textbook response alone puts both far above their
booking (C43 about $59B, HS3 about $255B), but that overstates: #717 put the same IRS base through the published scores
of the closest real proposals (JCT's 2021 surtaxes above $5M and $10M for C43; Treasury's gains-at-ordinary-rates
proposal for HS3) and got `CALIBRATED`, FY2040: C43 about $10-32B, HS3 about -$10B to $40B (the note,
`dossiers/foundations/fair-financing/notes/c43-hs3-check.md`). The check reports each booked figure against that range:
C43 is inside it, HS3 is above its top (central about $25-30B). Neither is called under-booked, and nothing is rebooked.

Units: $B, nominal, fiscal years. Standard library only.
"""
import argparse, csv, io, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
P = lambda *a: os.path.join(ROOT, *a)   # noqa: E731
T11 = P("library", "text", "irs-soi-ty2023-table-1-1-agi-size.txt")
T12 = P("library", "text", "irs-soi-ty2023-table-1-2-filing-status.txt")
T14 = P("library", "text", "irs-soi-ty2023-table-1-4-sources-of-income.txt")
SOURCES = {"SRC-6214": T11, "SRC-6215": T12, "SRC-6216": T14}
BASELINE = P("models", "data", "fiscal-baseline.csv")
CBO_ECON = P("models", "data", "cbo", "economic_economic_projections_fiscal_2026-02.csv")
OUT = P("models", "data", "budget", "scenario-app", "top-income.csv")
TAX_YEAR = 2023
PRICE_YEAR = 2026            # lines are in 2026 dollars
CPI_AFTER = 2.3              # % a year after CBO's window (parameters.csv cpi.growth, FY2037-2056)
YEARS = list(range(2029, 2057))
E_CENTRAL, E_LOW, E_HIGH = 0.25, 0.12, 0.40   # stack note part 3.1

# The filing statuses of table 1.2, and the share of the joint line each faces (fiscal_revision.SUR_THRESH: heads of
# household take the single figures; married filing separately is taken at half the joint line as well)
STATUS = {
    "joint": ("Returns of married persons filing jointly and returns of surviving spouses", 1.0),
    "separate": ("Returns of married persons filing separately", 0.5),
    "head": ("Returns of heads of households", 0.5),
    "single": ("Returns of single persons", 0.5),
}

# The three lines: booked rows, rate (points), the booked line ($ of 2026, joint; others by STATUS for the surtax), base
# `t0_score`: the combined federal rate the line's score starts from (current law's 37% top rate and the 3.8% net
# investment income or Medicare tax, 40.8%, the stack note's "current law" start; gains and dividends at 20% + C18's 2
# points + 3.8%); `t0_plan`: the plan's combined federal rate on the same income without the line (stack note parts
# 1.2 and 2.2: 68.3% on wages $500K-$5M before P4's surtax; 72.7% above $5M, less C43's 4.4 points; gains above $1M
# 71.4%, less HS3's 18.6). `scored`: the booked figure is a published score, so the check holds it.
# FY2040 ranges, $B, from #717's note (`c43-hs3-check.md`, part 3 and 5; `c43-hs3-check.py` reproduces them): the same IRS base
# through the published scores of the closest real proposals, on its own and stacked on the plan's rates. C43: JCT's
# JCX-42-21 and JCX-46-21 (2021 surtaxes above $5M and $10M). HS3: Treasury's FY2025 Green Book (gains and dividends at
# ordinary rates above $1M, with realization at death), at realization elasticities 0.2-0.7; central about $25-30B.
CALIBRATED = {"c43": {"lo": 10.0, "hi": 32.0, "central": None, "source": "JCT's 2021 scores (JCX-42-21, JCX-46-21)"},
              "hs3": {"lo": -10.0, "hi": 40.0, "central": (25.0, 30.0), "source": "Treasury's FY2025 Green Book score"}}
LINES = {
    "surtax": {"rows": ("SETTLEMENT-S14", "SETTLEMENT-S23"), "points": 3.0, "line": 200_000, "base": "agi",
               "by_status": True, "t0_score": 0.408, "t0_plan": 0.683, "scored": True,
               "name": "The AGI surtax (S14's 2 points and S23's third), above $100K single / $200K joint",
               "booked_basis": "S14: CBO option 46's upper alternative, about $225B for 2 points in FY2040, less the "
                               "plan's 15% avoidance allowance -> $190B (fiscal_revision.SOURCES['SUR']); S23 half of it"},
    "c43": {"rows": ("C43",), "points": 4.4, "line": 5_000_000, "base": "taxable", "by_status": False,
            "t0_score": 0.408, "t0_plan": 0.683, "scored": False, "calibrated": CALIBRATED["c43"],
            "name": "C43, a 45% bracket on income above $5M",
            "booked_basis": "REV-SC1 (legacy/domains/domain-revenue.md: the Talarico scenario's $0.18T, 0.10-0.25, "
                            "over ten years; scenario figures, not scores), grown with top incomes"},
    "hs3": {"rows": ("HS3",), "points": 18.6, "line": 1_000_000, "base": "preferential", "by_status": False,
            "t0_score": 0.258, "t0_plan": 0.528, "scored": False, "calibrated": CALIBRATED["hs3"],
            "name": "HS3, capital gains and dividends taxed as ordinary income above $1M",
            "booked_basis": "dossiers/foundations/health-cost-review.md: $45B (20-70) in FY2040, a project estimate; "
                            "'realizations respond strongly'"},
}


# ------------------------------------------------------------------ reading the SOI tables
def _num(s):
    return float(s.replace(",", ""))


def _bounds(label):
    """'$1,000,000 under $1,500,000' -> (1e6, 1.5e6); '$10,000,000 or more' -> (1e7, inf); else None."""
    m = re.fullmatch(r"\$([\d,]+) under \$([\d,]+)", label)
    if m:
        return _num(m.group(1)), _num(m.group(2))
    m = re.fullmatch(r"\$([\d,]+) or more", label)
    return (_num(m.group(1)), math.inf) if m else None


def read_table(path):
    """{(row label, column header): value} for the table's first section (all returns), in thousands of dollars or
    returns as published. Tables 1.2 and 1.4 repeat the size rows for taxable and nontaxable returns after a row
    labeled 'Taxable returns, total'; only the rows before it are read."""
    out = {}
    with open(path, encoding="utf-8") as f:
        body = f.read().split("\n---\n", 1)[1]
    for line in body.splitlines():
        if " | " not in line:
            continue
        label, rest = line.split(" | ", 1)
        if label.startswith("Taxable returns, total"):
            break
        head, _, val = rest.rpartition(" = ")
        if re.fullmatch(r"-?[\d.]+", val):
            out.setdefault((label, head), float(val))
    return out


def brackets_by_status():
    """{status: [(lo, hi, returns, AGI $, taxable income $)]} from table 1.2, brackets from $1 up."""
    t = read_table(T12)
    out = {}
    for key, (col, _) in STATUS.items():
        rows = []
        for (label, head), v in t.items():
            b = _bounds(label)
            if b and head == col + " / Number of returns":
                n = v
                agi = t[(label, col + " / Adjusted gross income less deficit")] * 1000
                ti = t.get((label, col + " / Taxable income / Amount"), 0.0) * 1000
                rows.append((b[0], b[1], n, agi, ti))
        out[key] = sorted(r for r in rows if r[2] > 0 and r[0] >= 1)
    return out


PREF_COLUMNS = ("Qualified dividends [2] / Amount",
                "Sales of capital assets reported on Form 1040, Schedule D [3] / Taxable net gain / Amount",
                "Capital gain distributions reported on Form 1040 / Amount")


def preferential_share():
    """{(lo, hi): gains and qualified dividends / AGI} by size of AGI, table 1.4 (all returns)."""
    t = read_table(T14)
    out = {}
    for (label, head), v in t.items():
        b = _bounds(label)
        if b and head == "Adjusted gross income less deficit" and v > 0:
            out[b] = sum(t.get((label, c), 0.0) for c in PREF_COLUMNS) / v
    return out


def table11_check():
    """Table 1.1's own totals above $1M, $5M and $10M (returns, AGI), to hold table 1.2's brackets to them."""
    t = read_table(T11)
    sec = "Accumulated from largest size of adjusted gross income > "
    return {lo: (t[(sec + "$%s or more" % format(lo, ","), "All returns / Number of returns")],
                 t[(sec + "$%s or more" % format(lo, ","), "All returns / Adjusted gross income less deficit / Amount")] * 1000)
            for lo in (1_000_000, 5_000_000, 10_000_000)}


# ------------------------------------------------------------------ the Pareto brackets
class Bracket:
    """Returns in [lo, hi) with density proportional to y^-(a+1), a fitted so the bracket's count and AGI match."""

    def __init__(self, lo, hi, n, amount, ti=0.0, pref=0.0):
        self.lo, self.hi, self.n, self.amount = lo, hi, n, amount
        self.ti_ratio = ti / amount if amount > 0 else 0.0
        self.pref = pref
        mean = amount / n
        if math.isinf(hi):
            self.a = mean / (mean - lo)
        else:
            lo_a, hi_a = -30.0, 30.0   # the truncated mean falls as a rises
            for _ in range(200):
                mid = (lo_a + hi_a) / 2
                if self._mean(mid) > mean:
                    lo_a = mid
                else:
                    hi_a = mid
            self.a = (lo_a + hi_a) / 2

    @staticmethod
    def _pw(y, k):
        return 0.0 if math.isinf(y) and k < 0 else (math.log(y) if k == 0 else y ** k)

    def _mean(self, a):
        return self._amt(self.lo, self.hi, a) / self._cnt(self.lo, self.hi, a)

    def _cnt(self, x, y, a=None):
        """Returns in [x, y), up to the bracket's scale."""
        a = self.a if a is None else a
        if abs(a) < 1e-9:
            return math.log(y / x) if not math.isinf(y) else math.inf
        return (x ** -a - (0.0 if math.isinf(y) else y ** -a)) / a

    def _amt(self, x, y, a=None):
        """AGI in [x, y), up to the same scale."""
        a = self.a if a is None else a
        if abs(a - 1) < 1e-9:
            return math.log(y / x)
        return (x ** (1 - a) - (0.0 if math.isinf(y) else y ** (1 - a))) / (a - 1)

    def count(self, x, y):
        x, y = max(x, self.lo), min(y, self.hi)
        return 0.0 if x >= y else self.n * self._cnt(x, y) / self._cnt(self.lo, self.hi)

    def agi(self, x, y):
        x, y = max(x, self.lo), min(y, self.hi)
        return 0.0 if x >= y else self.amount * self._amt(x, y) / self._amt(self.lo, self.hi)

    def above(self, t):
        """AGI above the line t, summed over this bracket's returns."""
        return self.agi(t, self.hi) - t * self.count(t, self.hi)


def distribution():
    """{status: [Bracket]}, tax year 2023, each with its taxable income per dollar of AGI and preferential share."""
    pref = preferential_share()
    out = {}
    for s, rows in brackets_by_status().items():
        out[s] = [Bracket(lo, hi, n, agi, ti, pref.get((lo, hi), 0.0)) for lo, hi, n, agi, ti in rows]
    return out


# ------------------------------------------------------------------ growth to the budget years
def gdp():
    with open(BASELINE, newline="") as f:
        return {int(r["year"]): float(r["gdp"]) for r in csv.DictReader(f) if r["gdp"]}


def cpi():
    """CBO's CPI-U (fiscal years, February 2026) to FY2036, then 2.3% a year."""
    with open(CBO_ECON, newline="") as f:
        c = {int(r["date"]): float(r["value"]) for r in csv.DictReader(f) if r["variable"] == "cpiu"}
    last = max(c)
    for y in range(last + 1, YEARS[-1] + 1):
        c[y] = c[y - 1] * (1 + CPI_AFTER / 100)
    return c


_G, _C = {}, {}


def grow(year):
    """(income growth from tax year 2023, prices from 2026) for a fiscal year."""
    if not _G:
        _G.update(gdp())
        _C.update(cpi())
    return _G[year] / _G[TAX_YEAR], _C[year] / _C[PRICE_YEAR]


# ------------------------------------------------------------------ the bases
def _bracket_base(b, kind, t, cut):
    """One bracket's base (tax year 2023 $) above the line t, from returns with income at or above `cut` only: AGI
    above t; taxable income above t (r x AGI - t, r the bracket's taxable income per dollar of AGI); or the gains and
    dividends in the part of AGI above t, stacked on top (min(s x AGI, AGI - t), s the bracket's share)."""
    lin = lambda a, z, cy, c1: cy * b.agi(a, z) + c1 * b.count(a, z) if z > a else 0.0   # noqa: E731
    if kind == "agi":
        return lin(max(t, cut), b.hi, 1.0, -t)
    if kind == "taxable":
        r = b.ti_ratio
        return lin(max(t / r, cut), b.hi, r, -t) if r > 0 else 0.0
    sh = b.pref
    if sh <= 0:
        return 0.0
    ystar = t / (1 - sh) if sh < 1 else t      # above y*, all of the gains (s x AGI) lie above the line
    return lin(max(t, cut), ystar, 1.0, -t) + lin(max(ystar, cut), b.hi, sh, 0.0)


def base(line, t_joint, year, dist=None, above=None):
    """$B of the line's base in a fiscal year with the line at t_joint (2026 dollars, the joint line for the surtax;
    the other statuses' lines by STATUS). Incomes grow by g from tax year 2023, so the base is g times the 2023 base at
    the line deflated by g. `above` (2026 dollars, the same scaling) counts only returns at or above that line in the
    line's own measure of income (taxable income for C43, AGI otherwise)."""
    dist = dist or distribution()
    g, p = grow(year)
    spec = LINES[line]
    total = 0.0
    for s, brs in dist.items():
        f = (STATUS[s][1] if spec["by_status"] else 1.0) * p / g      # 2026 dollars -> tax year 2023 incomes
        for b in brs:
            cut = 0.0
            if above is not None:
                cut = above * f / (b.ti_ratio if spec["base"] == "taxable" and b.ti_ratio > 0 else 1.0)
            total += _bracket_base(b, spec["base"], t_joint * f, cut)
    return g * total / 1e9


def split(line, t_new, year, dist=None):
    """(band, slab), $B: moving the line between the booked line and t_new changes the base by band + slab. The band is
    the base, above the lower line, of returns between the two lines (their top rate changes, so they respond); the
    slab is the slice between the lines of returns above both (their top rate does not change)."""
    dist = dist or distribution()
    lo, hi = sorted((t_new, LINES[line]["line"]))
    whole, above = base(line, lo, year, dist), base(line, lo, year, dist, above=hi)
    return whole - above, above - base(line, hi, year, dist)


def retained(e, t0, dt):
    """The stack note's share of a statutory change kept after people's response (part 3.1's rule)."""
    t1 = t0 + dt
    z = ((1 - t1) / (1 - t0)) ** e
    return (t1 * z - t0) / (t1 - t0)


# ------------------------------------------------------------------ the check against the booked lines
def booked(rows=None):
    """{line: {year: $B}}: the booked rows' receipts (the policy layer), summed per line."""
    if rows is None:
        sys.path.insert(0, HERE)
        import levers   # noqa: E402
        rows = levers.booked_rows()
    return {k: {y: sum(rows[(r, "rec")][y] for r in spec["rows"]) for y in YEARS} for k, spec in LINES.items()}


def check(dist=None, bk=None, year=2040):
    """At the booked lines, FY2040: the booked revenue against the model's (rate x base x the share kept after people's
    response from the score's starting rate, e 0.12 / 0.25 / 0.40). A line passes when its booked figure lies inside the
    model's range; the check holds the line whose booked figure is a published score (the surtax: CBO's option 46) and
    reports the others against #717's calibrated ranges (`CALIBRATED`): their booked figures are a scenario's figure (C43) and
    a project estimate (HS3), and the textbook-response `model` figures overstate them."""
    dist = dist or distribution()
    bk = bk or booked()
    out = []
    for k, spec in LINES.items():
        dt = spec["points"] / 100
        st = dt * base(k, spec["line"], year, dist)
        b = bk[k][year]
        m = [st * retained(e, spec["t0_score"], dt) for e in (E_LOW, E_CENTRAL, E_HIGH)]
        cal = spec.get("calibrated")
        where = None if cal is None else ("below" if b < cal["lo"] else "above" if b > cal["hi"] else "inside")
        out.append({"line": k, "booked": b, "static": st, "implied": b / st, "model": m, "off": b / m[1] - 1,
                    "inside": m[2] <= b <= m[0], "scored": spec["scored"], "cal": cal, "vs_cal": where})
    return out


def failures(res):
    return [r["line"] for r in res if r["scored"] and not r["inside"]]


def card_figures(dist=None, bk=None, year=2040):
    """{line: {k, ret}} for the app: k, the booked FY2040 revenue per dollar of static revenue at the booked line (the
    yield the booking implies, which a threshold change keeps), and the share kept after people's response at the
    plan's own rates, e 0.12 / 0.25 / 0.40 (for the labeled range)."""
    dist = dist or distribution()
    bk = bk or booked()
    out = {}
    for k, spec in LINES.items():
        dt = spec["points"] / 100
        out[k] = {"k": bk[k][year] / (dt * base(k, spec["line"], year, dist)),
                  "ret": [retained(e, spec["t0_plan"], dt) for e in (E_LOW, E_CENTRAL, E_HIGH)]}
    return out


# ------------------------------------------------------------------ the table the registry reads
GRID_RANGE = {"surtax": (200_000, 10_000_000), "c43": (1_000_000, 20_000_000), "hs3": (400_000, 10_000_000)}
GRID_POINTS = 41   # log-spaced, ends included, plus each line's booked line
COLS = ["line", "threshold", "year", "base_bn", "share_of_booked_line", "band_bn", "slab_bn"]


def grid(line):
    lo, hi = GRID_RANGE[line]
    pts = {round(lo * (hi / lo) ** (i / (GRID_POINTS - 1)), -3) for i in range(GRID_POINTS)} | {lo, hi, LINES[line]["line"]}
    return sorted(pts)


def table(dist=None):
    """Rows of top-income.csv: the static base at each grid line and fiscal year, its share of the base at the booked
    line (the factor the app scales the booked path by) and the change's band and slab (`split`), for the response."""
    dist = dist or distribution()
    rows = []
    for k in LINES:
        for y in YEARS:
            b0 = base(k, LINES[k]["line"], y, dist)
            for t in grid(k):
                b = base(k, t, y, dist)
                band, slab = split(k, t, y, dist)
                rows.append({"line": k, "threshold": int(t), "year": y, "base_bn": "%.4f" % b,
                             "share_of_booked_line": "%.6f" % (b / b0), "band_bn": "%.4f" % band, "slab_bn": "%.4f" % slab})
    return rows


def render(dist=None):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    w.writerows(table(dist))
    return buf.getvalue()


def cal_text(r):
    """One clause: the booked figure against #717's calibrated range (empty for the surtax, which is a published score)."""
    c = r["cal"]
    if c is None:
        return ""
    rng = "$%.0fB to $%.0fB" % (c["lo"], c["hi"]) if c["lo"] < 0 else "$%.0f-%.0fB" % (c["lo"], c["hi"])
    rng = rng.replace("$-", "-$")
    mid = "" if not c["central"] else ", central about $%.0f-%.0fB" % c["central"]
    verdict = {"inside": "inside", "above": "above the top of", "below": "below the bottom of"}[r["vs_cal"]]
    return ("booked $%.1fB is %s the calibrated range, %s in FY2040%s (from %s)"
            % (r["booked"], verdict, rng, mid, c["source"]))


def report(res):
    lines = []
    for r in res:
        if r["cal"] is not None:
            lines.append("%-7s FY2040 %s. Reported, not held: not a published score. The IRS base with the textbook "
                         "response alone, $%.1fB at e 0.25 (static $%.1fB), overstates (#717)"
                         % (r["line"], cal_text(r), r["model"][1], r["static"]))
            continue
        lines.append("%-7s FY2040 booked $%.1fB; static (rate x base) $%.1fB, so the booking keeps %.0f%%; the model $%.1fB "
                     "(e 0.12) / $%.1fB (0.25) / $%.1fB (0.40): booked is %+.0f%% against e 0.25, %s"
                     % (r["line"], r["booked"], r["static"], 100 * r["implied"], r["model"][0], r["model"][1], r["model"][2],
                        100 * r["off"], ("inside the range" if r["inside"] else "outside the range")
                        + ("" if r["scored"] else " (reported, not held: not a published score)")))
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if top-income.csv is stale or the scored line misses (C43 and HS3 are reported against #717's calibrated ranges)")
    ap.add_argument("--print", action="store_true", help="print the check only")
    a = ap.parse_args()
    dist = distribution()
    res = check(dist)
    print(report(res))
    if a.print:
        return
    text = render(dist)
    if a.check:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text:
                raise SystemExit("top-income.csv is stale: run python3 models/tools/budget/scenario-app/top_income.py")
        if failures(res):
            raise SystemExit("top-income check: %s outside the stated tolerance" % ", ".join(failures(res)))
        return
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d rows)" % (os.path.relpath(OUT, ROOT), text.count("\n") - 1))


if __name__ == "__main__":
    main()
