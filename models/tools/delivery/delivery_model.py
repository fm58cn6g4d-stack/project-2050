#!/usr/bin/env python3
"""The delivery-capacity model: can the plan be staffed, administered and physically built, year by year?

Role: the engine of `MOD-delivery` (`MODEL-CARD.md`; design: `dossiers/foundations/notes/fable-2a-workforce-design.md`,
approved by Espen on December 3, 2026). Status: exploratory. Standard library only; it needs no `build/` folder.

Stage 1 holds three of the design's layers for the worker groups care draws on:
- **Supply (layer A).** CBO's labor force by year with the immigration model's added workers beside it; for each worker
  group, BLS's 2025-35 projection as the baseline, and a ceiling on how fast the plan can grow the group above it.
- **Demand (layer B).** The care dossier's added workers at maturity (`dossiers/care/tools/workforce_demand.py`, imported,
  so the two cannot disagree), spread over years on the dossier's own start dates.
- **Balance (layer C) and the price flag (layer G).** Where demand is above what the ceiling allows, how many years late
  each initiative is, and whether the growth it needs is inside, at the top of, or above what the group has done before.

Three cases, each a bound and not a probability: `central`; `favourable` (low demand, high ceiling); `stress` (high
demand, low ceiling). Workers are people employed, not full-time equivalents, as in the care dossier.
"""
import csv, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PARAMETERS = os.path.join(HERE, 'parameters.csv')
CBO_10YR = os.path.join(ROOT, 'models', 'data', 'cbo', 'economic_economic_projections_fiscal_2026-02.csv')
CBO_LT = os.path.join(ROOT, 'models', 'data', 'cbo', 'economic_long_term_economic_levels_2026-02.csv')
IMMIGRATION = os.path.join(ROOT, 'models', 'tools', 'immigration', 'results.json')
CARE_TOOL = os.path.join(ROOT, 'dossiers', 'care', 'tools', 'workforce_demand.py')
BUILD_PATHS = os.path.join(HERE, 'build_paths.csv')
sys.path.insert(0, HERE)
import institutions as INST  # noqa: E402  (stage 3: layers D and E)
import economy as ECON  # noqa: E402  (stage 4: layers F and G)
import baaja as BAAJA  # noqa: E402  (0.9.0: BAAJA in the baseline under two capacity paths; a scenario layer)
import demand_world as DW  # noqa: E402  (0.10.0: the energy model's demand-world build; a scenario layer)
INPUT_FILES = [PARAMETERS, BUILD_PATHS, CBO_10YR, CBO_LT, IMMIGRATION] + INST.INPUT_FILES + ECON.INPUT_FILES + BAAJA.INPUT_FILES + DW.INPUT_FILES

YEARS = list(range(2029, 2041))
CASES = ('central', 'favourable', 'stress')
DEMAND_INDEX = {'central': 1, 'favourable': 0, 'stress': 2}     # workforce_demand.py's tuples are (low, central, high)
CEILING_FIELD = {'central': 'value', 'favourable': 'high', 'stress': 'low'}
NOT_BY = 'not by 2040'


def _care():
    spec = importlib.util.spec_from_file_location('p2050_care_workforce_demand', CARE_TOOL)
    m = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = m
    spec.loader.exec_module(m)
    return m


W = _care()


def read_parameters(path=PARAMETERS):
    """{id: {year or 'none': row}} with value, low and high as numbers where they are numbers."""
    out = {}
    with open(path, newline='') as fh:
        for r in csv.DictReader(fh):
            for k in ('value', 'low', 'high'):
                try:
                    r[k] = float(r[k])
                except ValueError:
                    r[k] = None if r[k] == '' else r[k]
            out.setdefault(r['id'], {})[r['year']] = r
    return out


P = read_parameters()


def p(pid, year='none', field='value'):
    row = P[pid][str(year)]
    v = row[field]
    return row['value'] if v is None else v


# ---------- Layer A: supply ----------

def cbo_labor_force():
    """CBO's civilian labor force, millions, by year: the ten-year projections to 2036, then the long-term levels moved
    by their own growth from 2036 (the two files differ slightly in level in 2036)."""
    ten, lt = {}, {}
    with open(CBO_10YR, newline='') as fh:
        for r in csv.DictReader(fh):
            if r['variable'] == 'labor_force':
                ten[int(r['date'])] = float(r['value'])
    with open(CBO_LT, newline='') as fh:
        for r in csv.DictReader(fh):
            if r['variable'] == 'civilian_lf_level':
                lt[int(r['date'])] = float(r['value'])
    return {y: ten[y] if y <= 2036 else ten[2036] * lt[y] / lt[2036] for y in YEARS}


def immigration_added():
    """The immigration model's added labor force, millions, by case and year (its labor-market module; not booked)."""
    with open(IMMIGRATION) as fh:
        s = json.load(fh)['labor_market']['scenarios']
    return {c: {y: float(s[c]['fy'].get('labor_force_added_m', {}).get(str(y), 0.0)) for y in YEARS}
            for c in ('central', 'low', 'high')}


GROUPS = {
    'home_care': 'Home health and personal care aides',
    'early_ed': 'Child care workers and preschool teachers',
    'rn': 'Registered nurses',
    'physicians': 'Physicians',
    'nursing_asst': 'Nursing assistants',
    'construction': 'Construction trades other than electricians',
    'electricians': 'Electricians',
    'line_workers': 'Electrical power-line installers and repairers',
    'hvac': 'Heating, air conditioning and refrigeration mechanics and installers',
}


def baseline(group, year):
    """BLS's projected employment for the group, thousands: geometric between 2025 and 2035, the same rate after."""
    e25, e35 = p('emp_2025_' + group, 2025), p('emp_2035_' + group, 2035)
    return e25 * (e35 / e25) ** ((year - 2025) / 10.0)


def ceiling(group, case):
    """Most the plan can add to the group's growth, percentage points a year above BLS's baseline."""
    return p('ceiling_pts_' + group, 'none', CEILING_FIELD[case])


def baseline_rate(group):
    """BLS's projected growth for the group, a year (a fraction)."""
    return (p('emp_2035_' + group, 2035) / p('emp_2025_' + group, 2025)) ** 0.1 - 1


def feasible(group, year, case, pts=None):
    """Workers the plan can add above the baseline by `year`, thousands. The ceiling is points ADDED to baseline growth:
    from the year before the start year the group grows at (baseline rate + ceiling) a year, and the plan's addition is
    that path less the baseline (0.2.0; 0.1.0 compounded the ceiling on top of the baseline factor, review of #570)."""
    c = (ceiling(group, case) if pts is None else pts) / 100.0
    start = int(p('supply_start_' + group))
    n = max(0, year - start + 1)
    return baseline(group, start - 1) * (1 + baseline_rate(group) + c) ** n - baseline(group, year)


# ---------- Layer B: demand ----------

def _mature():
    """Added workers at maturity, thousands, (low, central, high), from the care dossier's own arithmetic."""
    t = W.three
    home = t(lambda i: (W.NEW_USERS[i] * W.COST_PER_NEW_USER[i] + W.RICHER_BUDGETS[i]) / W.COST_PER_HOUR[i] / W.HOURS_PER_WORKER[i])
    return {
        'home_care_recruits': t(lambda i: home[i] * (1 - W.FAMILY_SHARE[i]) / 1e3),
        'under3': t(lambda i: W.UNDER3_ADDED[i] / W.UNDER3_PER_STAFF[i] / 1e3),
        'prek': t(lambda i: W.PREK_ADDED_CHILDREN * W.PREK_NEW_STAFF_SHARE[i] / W.PREK_PER_STAFF / 1e3),
        'rn_plan': t(lambda i: W.RN_2025 * W.HEALTH_EXTRA_DEMAND[i] / 1e3),
        'rn_nursing_homes': (W.RN_HIRES_2024_RULE / 1e3,) * 3,
        # one base for demand and supply: BLS's physician jobs (the care dossier applies the same shares to a round
        # million active physicians and prints 50,000; on BLS's 862,800 jobs the central reading is 43,000; review of #570)
        'physicians': t(lambda i: p('emp_2025_physicians', 2025) * W.HEALTH_EXTRA_DEMAND[i]),
    }


MATURE = _mature()

# initiative line: (provision ID, what, worker group, key in MATURE, ramp id)
LINES = [
    ('HLT-9', 'Long-term care benefit: new paid home care workers (memo 9 E, family carers left out)', 'home_care', 'home_care_recruits', 'ramp_home_care'),
    ('FAM-2 under 3', 'Child care for children under 3 (memo 10 B)', 'early_ed', 'under3', 'ramp_under3'),
    ('FAM-2 pre-K', 'Pre-K for 3- and 4-year-olds (memo 11 A)', 'early_ed', 'prek', 'ramp_prek'),
    ('HLT-7 nurses', 'Single health plan: registered nurses', 'rn', 'rn_plan', 'ramp_health'),
    ('HLT-11 nurses', 'Nursing-home staffing standard: registered nurses', 'rn', 'rn_nursing_homes', 'ramp_nursing_home_rn'),
    ('HLT-7 physicians', 'Single health plan: physicians', 'physicians', 'physicians', 'ramp_health'),
]


# ---------- Stage 2: building, power, grid, housing, transportation and heat pumps ----------
def _build_paths():
    out = {}
    with open(BUILD_PATHS, newline='') as fh:
        for r in csv.DictReader(fh):
            out.setdefault(r['quantity'], {})[int(r['year'])] = float(r['value'])
    return out


BUILD = _build_paths()
CASE_FIELD = {'central': 'value', 'favourable': 'low', 'stress': 'high'}
BUILD_FIRST_YEAR = 2030


def q(name, year):
    return BUILD[name].get(year, 0.0)


def c(pid, case):
    """A workers-per-unit figure at the case's end of its range (favourable low, stress high)."""
    return p(pid, 'none', CASE_FIELD[case])


def _power(y, case):
    """On-site job-years building the plan's extra solar, wind and storage in year y, thousands (GW x job-years per MW)."""
    return (q('solar_extra_gw', y) * c('job_years_per_mw_solar', case) + q('wind_extra_gw', y) * c('job_years_per_mw_wind', case)
            + q('storage_extra_gw', y) * c('job_years_per_mw_storage', case))


def _grid(y, case):
    return q('transmission_extra_capex_bn', y) * c('jobs_per_million_transmission', case)


# build line: workers wanted in year y, thousands. Shares that split one total between groups stay at their central value.
BUILD_DEMAND = {
    'power_construction': lambda y, case: _power(y, case) * (1 - p('electrician_share_power')),
    'power_electricians': lambda y, case: _power(y, case) * p('electrician_share_power'),
    'grid_construction': lambda y, case: _grid(y, case) * (1 - p('line_worker_share_grid')),
    'grid_line_workers': lambda y, case: _grid(y, case) * p('line_worker_share_grid'),
    'housing_new': lambda y, case: (c('housing_homes_k', case) * c('housing_net_share', case) * q('housing_grant_outlays_share', y)
                                    * c('housing_job_years_per_home', case)),
    'housing_repair': lambda y, case: q('housing_repair_bn', y) * c('jobs_per_million_repair', case),
    'transportation': lambda y, case: q('transportation_extra_bn', y) * c('jobs_per_million_transportation', case),
    'heat_pumps': lambda y, case: (q('heat_pump_extra_homes_m', y) * c('installer_years_per_thousand_heat_pumps', case)
                                   * c('heat_pump_net_labor_share', case)),
}
LINES += [
    ('CLI-3A building', 'Clean power: building the extra solar, wind and storage', 'construction', 'build:power_construction', None),
    ('CLI-10 grid building', 'Grid: building the extra transmission', 'construction', 'build:grid_construction', None),
    ('HOU-3C homes', 'Housing: building the homes the construction money pays for, net of private building displaced', 'construction', 'build:housing_new', None),
    ('HOU-5/12 repair', 'Housing: public housing repair and the home repair fund', 'construction', 'build:housing_repair', None),
    ('MOV programs', 'Transportation: the program above a current-law proxy', 'construction', 'build:transportation', None),
    ('CLI-3A electricians', 'Clean power: electricians for the extra solar, wind and storage', 'electricians', 'build:power_electricians', None),
    ('CLI-10 line workers', 'Grid: line workers for the extra transmission', 'line_workers', 'build:grid_line_workers', None),
    ('CLI-4H heat pumps', 'Clean heat: installers for the extra heat pumps, net of the furnace work they replace', 'hvac', 'build:heat_pumps', None),
]


def is_build(line):
    return line[3].startswith('build:')


def mature(line, case):
    """The line's need at maturity (care lines) or in its peak year (build lines), thousands."""
    if is_build(line):
        return max(demand(line, y, case) for y in YEARS)
    return MATURE[line[3]][DEMAND_INDEX[case]]


def line_target(line):
    """The year the line's need is due in full: the ramp's end (care lines) or the central peak year (build lines)."""
    if is_build(line):
        return max(YEARS, key=lambda y: demand(line, y, 'central'))
    return target_year(line[4])


UNQUANTIFIED = [
    ('HLT-11 nursing assistants', 'nursing_asst', "The nursing-home standard's 3.48 hours by 2035 needs more nursing assistants; the care dossier gives no number (1d-problem-workforce.md)."),
]


def ramp(rid, year):
    """Share of the mature need wanted in `year` (0 before the first row, the last row's value after it)."""
    rows = P[rid]
    ys = sorted(int(k) for k in rows)
    if year < ys[0]:
        return 0.0
    return rows[str(max(y for y in ys if y <= year))]['value']


def target_year(rid):
    rows = P[rid]
    return min(int(k) for k, r in rows.items() if r['value'] >= 1.0 - 1e-9)


def demand(line, year, case, shift=0):
    """Workers the line wants in `year`. `shift` moves its whole schedule that many years later (the sensitivity run)."""
    _, _, _, key, rid = line
    if is_build(line):
        if year - shift < YEARS[0]:
            return 0.0
        # the first year of building (2030) is phased: the programs open during the year, and part of the measured
        # 2030 step is the energy model's investors moving ahead of the law (0.3.0; the pickup note's "first-year step")
        first = c('build_first_year_share', case) if year - shift == BUILD_FIRST_YEAR else 1.0
        return BUILD_DEMAND[key[6:]](year - shift, case) * first
    return MATURE[key][DEMAND_INDEX[case]] * ramp(rid, year - shift)


# ---------- Layers C and G: the balance and the price flag ----------

def required_pts(group, case, shift=0):
    """The extra growth, points a year from the start year, that would meet the group's demand in every year."""
    need = 0.0
    start, b = int(p('supply_start_' + group)), baseline_rate(group)
    for y in YEARS:
        d = sum(demand(l, y, case, shift) for l in LINES if l[2] == group)
        n = y - start + 1
        if d > 0 and n > 0:
            need = max(need, ((((d + baseline(group, y)) / baseline(group, start - 1)) ** (1.0 / n) - 1) - b) * 100)
        elif d > 0:
            return float('inf')
    return need


def price_flag(group, case):
    """low: the growth needed is inside what the group has sustained; raised: at the top of what it has done before;
    high: above anything it has done. The bands are the ceiling's own low and high (parameters.csv)."""
    need = required_pts(group, case)
    lo, hi = p('ceiling_pts_' + group, 'none', 'low'), p('ceiling_pts_' + group, 'none', 'high')
    return 'low' if need <= lo + 1e-9 else 'raised' if need <= hi + 1e-9 else 'high'


def year_flags(group, case):
    """The price flag year by year: the extra growth needed to meet the group's demand in that year, counted from the
    start year, against the ceiling's own low and high (the same bands as `price_flag`, which reads the worst year)."""
    start, b = int(p('supply_start_' + group)), baseline_rate(group)
    lo, hi = p('ceiling_pts_' + group, 'none', 'low'), p('ceiling_pts_' + group, 'none', 'high')
    out = {}
    for y in YEARS:
        d = sum(demand(l, y, case) for l in LINES if l[2] == group)
        n = y - start + 1
        need = 0.0 if d <= 0 else float('inf') if n <= 0 else ((((d + baseline(group, y)) / baseline(group, start - 1)) ** (1.0 / n) - 1) - b) * 100
        out[y] = 'low' if need <= lo + 1e-9 else 'raised' if need <= hi + 1e-9 else 'high'
    return out


def weights():
    """Sharing rule when lines want the same group: every line gets the same share of what it asked for (weight 1), so a
    shortfall falls on each line in proportion to its demand. Espen, December 3: a neutral split by default, light tuning
    of the weights where data backs it; none is applied yet."""
    return {l[0]: p('share_weight', 'none') for l in LINES}


def group_balance(group, case):
    lines = [l for l in LINES if l[2] == group]
    w = weights()
    years, delivered = {}, {l[0]: None for l in lines}
    for y in YEARS:
        ds = {l[0]: demand(l, y, case) for l in lines}
        total = sum(ds.values())
        f = feasible(group, y, case)
        filled = min(total, f)
        wsum = sum(ds[k] * w[k] for k in ds) or 1.0
        alloc = {k: min(ds[k], filled * ds[k] * w[k] / wsum) if total else 0.0 for k in ds}
        years[y] = dict(baseline=baseline(group, y), demand=total, feasible=f, filled=filled, shortfall=total - filled,
                        pressure_pct=100 * total / baseline(group, y), by_line={k: dict(demand=ds[k], filled=alloc[k]) for k in ds})
    out_lines = {}
    for l in lines:
        ty = line_target(l)
        m_ = mature(l, case)
        met = {y: years[y]['by_line'][l[0]]['filled'] >= years[y]['by_line'][l[0]]['demand'] - 1e-6 for y in YEARS}
        # staffed from the first year after which the line's demand stays met through 2040 (a later line can take the
        # group short again; review of #570)
        dy = next((y for y in YEARS if y >= ty and all(met[z] for z in YEARS if z >= y)), None)
        short_years = [y for y in YEARS if years[y]['by_line'][l[0]]['demand'] > 0 and not met[y]]
        out_lines[l[0]] = dict(what=l[1], group=group, mature=m_, target_year=ty, delivered_year=dy if dy else NOT_BY,
                               delay_years=(dy - ty) if dy else None, short_years=short_years,
                               short_at_target=years[ty]['by_line'][l[0]]['demand'] - years[ty]['by_line'][l[0]]['filled'])
    return dict(years=years, lines=out_lines, required_pts=required_pts(group, case), ceiling_pts=ceiling(group, case),
                price_flag=price_flag(group, case))


def status(line_id, group, results):
    """on time, tight or late, read from the central case first: late if central is late; tight if central is on time but
    the stress case is late or the growth needed is more than three quarters of the central ceiling; else on time."""
    c = results['central']['groups'][group]
    cl, sl = c['lines'][line_id], results['stress']['groups'][group]['lines'][line_id]
    if any(l[0] == line_id and is_build(l) for l in LINES):
        # a build program has no single due date: say how many years it runs short of workers
        sy = cl['short_years']
        if sy:
            return f"short in {len(sy)} year" + ('s' if len(sy) != 1 else '') + f" ({sy[0]}-{sy[-1]})" if len(sy) > 1 else f"short in 1 year ({sy[0]})"
        return 'tight' if sl['short_years'] or c['required_pts'] > 0.75 * c['ceiling_pts'] else 'on time'
    if cl['delay_years'] is None:
        return 'late: ' + NOT_BY
    if cl['delay_years'] > 0:
        return f"late by {cl['delay_years']} year" + ('s' if cl['delay_years'] != 1 else '')
    if sl['delay_years'] is None or sl['delay_years'] > 0 or c['required_pts'] > 0.75 * c['ceiling_pts']:
        return 'tight'
    return 'on time'


CARE_GROUPS = ('home_care', 'early_ed', 'rn', 'physicians')
BUILD_GROUPS = ('construction', 'electricians', 'line_workers', 'hvac')
POOL = ('home_care', 'early_ed', 'nursing_asst')


def care_pool():
    """Home care aides, child care and preschool staff and nursing assistants hire from much the same workers. Taken as
    one pool: the growth all the lines need together, against the pool's ceiling (the members' ceilings weighted by
    their 2025 employment). No new parameter; nursing assistants add supply here but no counted demand."""
    e25 = {g: p('emp_2025_' + g, 2025) for g in POOL}
    tot = sum(e25.values())
    base = lambda y: sum(baseline(g, y) for g in POOL)
    start = min(int(p('supply_start_' + g)) for g in POOL)   # the members' own first year of added supply (review of #575)
    b = (base(2035) / base(2025)) ** 0.1 - 1
    out = {}
    for case in CASES:
        need = 0.0
        for y in YEARS:
            d = sum(demand(l, y, case) for l in LINES if l[2] in POOL)
            n = y - start + 1
            if d > 0 and n > 0:
                need = max(need, ((((d + base(y)) / base(start - 1)) ** (1.0 / n) - 1) - b) * 100)
        ceil = sum(e25[g] * ceiling(g, case) for g in POOL) / tot
        lo = sum(e25[g] * p('ceiling_pts_' + g, 'none', 'low') for g in POOL) / tot
        hi = sum(e25[g] * p('ceiling_pts_' + g, 'none', 'high') for g in POOL) / tot
        out[case] = dict(required_pts=need, ceiling_pts=ceil, price_flag='low' if need <= lo + 1e-9 else 'raised' if need <= hi + 1e-9 else 'high')
    return dict(groups=list(POOL), employment_2025_k=tot, cases=out)


# OUT-03-T2 (charter/outcomes.md): about 80% of the 2.8 million added paid care workers filled by 2040, all of them by
# 2045. The need is the three care lines' mature need (home care, under-3 care, pre-K); nurses and physicians are
# counted apart, as the target does. Ledger WS-142 (`DEC-2026-12-11-11`).
OUTCOME_CARE_LINES = ('HLT-9', 'FAM-2 under 3', 'FAM-2 pre-K')
OUTCOME_CARE_YEARS = tuple(range(2036, 2046))


def outcome_care_jobs():
    """The share of the care need filled, by case and year, 2036-2045: in each worker group, filled is the smaller of the
    group's need at maturity and what it can add by that year (`feasible`, extended past 2040 at the same growth). The
    decided dates (long-term care from January 2036, everyone served by January 2039, `DEC-2026-12-08-01`; pre-K for every
    3-year-old in 2036-37 and the under-3 place in 2037-38, `DEC-2026-12-04-15`) all fall by 2039, so every line wants its
    full need from 2039 on; before that the share is read against the full need, not the year's ramp, so it says how
    much of the target is staffed, not whether the year's schedule is met."""
    lines = [l for l in LINES if l[0] in OUTCOME_CARE_LINES]
    out = {}
    for case in CASES:
        need = {}
        for l in lines:
            need[l[2]] = need.get(l[2], 0.0) + MATURE[l[3]][DEMAND_INDEX[case]]
        total = sum(need.values())
        years = {}
        for y in OUTCOME_CARE_YEARS:
            filled = {g: max(0.0, min(n, feasible(g, y, case))) for g, n in need.items()}
            years[y] = dict(filled_k=sum(filled.values()), share_pct=100 * sum(filled.values()) / total,
                            by_group={g: dict(need_k=need[g], filled_k=filled[g]) for g in need})
        first_80 = next((y for y in OUTCOME_CARE_YEARS if years[y]['share_pct'] >= 80 - 1e-9), None)
        first_all = next((y for y in OUTCOME_CARE_YEARS if years[y]['share_pct'] >= 100 - 1e-9), None)
        out[case] = dict(need_k=total, years=years, first_year_80pct=first_80, first_year_all=first_all,
                         meets_2040=years[2040]['share_pct'] >= 80 - 1e-9, meets_2045=years[2045]['share_pct'] >= 100 - 1e-9)
    return dict(target='OUT-03-T2: about 80% of the 2.8 million added paid care workers filled by 2040; all by 2045',
                lines=list(OUTCOME_CARE_LINES), cases=out)


def remedies():
    """What would make each worker group fit (central demand): how many years later its lines' schedules would have to
    run to fit the central and the high growth ceiling, and the largest shortfall on the plan's own schedule."""
    out = {}
    for g in GROUPS:
        if not any(l[2] == g for l in LINES):
            continue
        cen, hi = p('ceiling_pts_' + g, 'none'), p('ceiling_pts_' + g, 'none', 'high')
        req = [required_pts(g, 'central', shift=k) for k in range(0, 9)]
        fit = lambda c: next((k for k, x in enumerate(req) if x <= c + 1e-9), None)
        gb = group_balance(g, 'central')
        py = max(YEARS, key=lambda y: gb['years'][y]['shortfall'])
        out[g] = dict(years_later_to_fit_central=fit(cen), years_later_to_fit_high_ceiling=fit(hi), required_pts=req[0],
                      peak_shortfall_k=gb['years'][py]['shortfall'], peak_shortfall_year=py if gb['years'][py]['shortfall'] > 0 else None)
    return out


def run():
    lf, imm = cbo_labor_force(), immigration_added()
    res = {}
    for case in CASES:
        groups = {g: group_balance(g, case) for g in GROUPS if any(l[2] == g for l in LINES)}
        total = {y: sum(groups[g]['years'][y]['demand'] for g in groups) for y in YEARS}
        res[case] = dict(groups=groups, total_demand_k=total,
                         total_shortfall_k={y: sum(groups[g]['years'][y]['shortfall'] for g in groups) for y in YEARS})
    lf_growth = (lf[2036] - lf[2029]) * 1e3
    pe = lambda pid, field: p(pid, 'none', field)
    physical, econ = INST.physical_limits(q), ECON.run(pe)
    summary = []
    for l in LINES:
        c = res['central']['groups'][l[2]]
        summary.append(dict(id=l[0], what=l[1], group=l[2], group_name=GROUPS[l[2]], status=status(l[0], l[2], res),
                            mature_k={k: mature(l, k) for k in CASES}, target_year=c['lines'][l[0]]['target_year'],
                            delivered_year={k: res[k]['groups'][l[2]]['lines'][l[0]]['delivered_year'] for k in CASES},
                            price_flag={k: res[k]['groups'][l[2]]['price_flag'] for k in CASES},
                            required_pts={k: res[k]['groups'][l[2]]['required_pts'] for k in CASES},
                            ceiling_pts={k: res[k]['groups'][l[2]]['ceiling_pts'] for k in CASES}))
    return dict(
        supply=dict(labor_force_m=lf, immigration_added_m=imm, labor_force_growth_2029_36_k=lf_growth,
                    groups={g: dict(name=GROUPS[g], baseline_k={y: baseline(g, y) for y in YEARS},
                                    openings_a_year_k=p('openings_' + g, 'FY2025-FY2035'),
                                    supply_start=int(p('supply_start_' + g))) for g in GROUPS}),
        cases=res, initiatives=summary,
        unquantified=[dict(id=i, group=g, note=n) for i, g, n in UNQUANTIFIED],
        context=dict(central_demand_2036_k=res['central']['total_demand_k'][2036],
                     central_demand_share_of_labor_force_growth_2029_36=res['central']['total_demand_k'][2036] / lf_growth,
                     central_care_demand_2036_k=sum(res['central']['groups'][g]['years'][2036]['demand'] for g in CARE_GROUPS),
                     central_building_demand_2036_k=sum(res['central']['groups'][g]['years'][2036]['demand'] for g in BUILD_GROUPS),
                     immigration_added_2036_k=imm['central'][2036] * 1e3),
        care_pool=care_pool(),
        outcome_care_jobs=outcome_care_jobs(),
        remedies=remedies(),
        institutions=dict(hiring=INST.hiring_calendar(share=p('hiring_pace_share'), tight_share=p('tight_share')),
                          change_load=INST.change_load(raised=int(p('change_load_raised')), high=int(p('change_load_high')))),
        physical_limits=physical, economy=econ,
        price_table=ECON.price_table(pe, {case: {g: year_flags(g, case) for g in GROUPS if any(l[2] == g for l in LINES)} for case in CASES},
                                     physical, econ),
        sensitivity=dict(note='growth needed, points a year above the baseline, if every schedule ran this many years later (central demand)',
                         required_pts_by_delay={str(k): {g: required_pts(g, 'central', shift=k) for g in GROUPS if any(l[2] == g for l in LINES)}
                                                for k in (0, 1, 2, 3, 4, 5, 6)},
                         ceiling_pts={g: dict(low=p('ceiling_pts_' + g, 'none', 'low'), central=p('ceiling_pts_' + g, 'none'),
                                              high=p('ceiling_pts_' + g, 'none', 'high')) for g in GROUPS if any(l[2] == g for l in LINES)}),
        baaja_paths=BAAJA.run(),
        demand_world=DW.run(sys.modules[__name__]),
        sharing_rule='every line gets the same share of what it asked for (weight 1), so a shortfall falls in proportion to demand; parameters.csv share_weight')


def rounded(o, n=3):
    if isinstance(o, float):
        return None if o != o or o in (float('inf'), float('-inf')) else round(o + 0.0, n)
    if isinstance(o, dict):
        return {str(k): rounded(v, n) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [rounded(v, n) for v in o]
    return o


def _span(ys):
    """[2031, 2032, 2033, 2036] -> '2031-33, 2036'."""
    if not ys:
        return 'none'
    out, a, b = [], ys[0], ys[0]
    for y in ys[1:] + [None]:
        if y is not None and y == b + 1:
            b = y
            continue
        out.append(str(a) if a == b else f'{a}-{str(b)[2:]}')
        a = b = y
    return ', '.join(out)


def report(res=None):
    res = res or run()
    print('Delivery capacity, all five stages (workers; agencies and states; physical limits; room in the economy and prices): thousands of workers; central (favourable, stress)')
    print(f"  U.S. labor force growth 2029-36 (CBO): {res['supply']['labor_force_growth_2029_36_k']:,.0f}; "
          f"the plan's immigration adds {res['context']['immigration_added_2036_k']:,.0f} by 2036; "
          f"in 2036 the plan needs {res['context']['central_care_demand_2036_k']:,.0f} more care and health workers and "
          f"{res['context']['central_building_demand_2036_k']:,.0f} more building-trades workers (central)")
    cp = res['care_pool']['cases']
    print(f"  Care pool (home care, child care, nursing assistants together): needs +{cp['central']['required_pts']:.1f} points a year "
          f"against a pooled ceiling of {cp['central']['ceiling_pts']:.1f}; price pressure {cp['central']['price_flag']} "
          f"({cp['favourable']['price_flag']}, {cp['stress']['price_flag']})")
    for s in res['initiatives']:
        m, d, f = s['mature_k'], s['delivered_year'], s['price_flag']
        print(f"  {s['id']:<20} {s['status']:<26} needs {m['central']:,.0f} ({m['favourable']:,.0f}, {m['stress']:,.0f}) by {s['target_year']}; "
              f"met {d['central']} ({d['favourable']}, {d['stress']}); price pressure {f['central']} ({f['favourable']}, {f['stress']}); "
              f"needs +{s['required_pts']['central']:.1f} points a year against a ceiling of {s['ceiling_pts']['central']:.1f}")
    for u in res['unquantified']:
        print(f"  {u['id']:<18} not counted: {u['note']}")
    ec = res['economy']['cases']
    print('Room in the economy (percent of potential output, fiscal years; central (favourable, stress)):')
    for y in (2029, 2030, 2031, 2033, 2035, 2036, 2040):
        v = {k: ec[k]['years'][y] for k in CASES}
        print(f"  {y}: new claim on workers and materials {v['central']['real_claim_pct']:.1f} ({v['favourable']['real_claim_pct']:.1f}, {v['stress']['real_claim_pct']:.1f}); "
              f"push on demand {v['central']['demand_push_pct']:.1f} ({v['favourable']['demand_push_pct']:.1f}, {v['stress']['demand_push_pct']:.1f}); "
              f"change from the year before plus CBO's gap {v['central']['excess_pct']:+.1f} ({v['favourable']['excess_pct']:+.1f}, {v['stress']['excess_pct']:+.1f}): {v['central']['flag']}")
    vp = res['economy']['vat_price_step']
    print(f"  The VAT from FY{vp['first_year']}: a one-time step of about {vp['price_level_pct']['central']:.1f}% in consumer prices if fully passed on")
    print('Price table (central): years flagged raised | high; rough added cost to booked lines over those years')
    for k, s in res['price_table'].items():
        c = s['cases']['central']
        cost = c.get('rough_added_cost_bn')
        print(f"  {s['sector']:<62} raised {_span(c['raised_years'])} | high {_span(c['high_years'])}"
              + (f"; ${cost['low']:,.0f}B to ${cost['high']:,.0f}B; borne by {s['bears']}" if cost else f"; borne by {s['bears']}"))
    print('Agencies (staff on board, fiscal years): growing no faster than each has before, when is the plan\'s number reached?')
    for a in res['institutions']['hiring']['agencies'].values():
        c = a['cases']
        print(f"  {a['agency']:<42} {a['status']:<20} +{c['central']['added']:,.0f} by FY{a['due_fy']}: needs {c['central']['growth_needed_pct']:.1f}% a year, "
              f"best sustained {c['central']['record_pct']:.1f}%; reached {c['central']['reached_fy']} ({c['favourable']['reached_fy']}, {c['stress']['reached_fy']})")
        n = c['central']['by_number']
        print(f"  {'':<42} {a['status_by_number']:<20} read as staff added a year: needs {n['needed_a_year']:,.0f}, best sustained {n['record_a_year']:,.0f}; "
              f"reached {n['reached_fy']}; {a['readings_agree']}")
    print('Change load: offices with three or more major changes (new system, new program or reorganisation) in one year')
    for k, o in res['institutions']['change_load']['offices'].items():
        if o['high_years']:
            print(f"  {o['name']:<70} " + ', '.join(f"{y}: {o['years'][y]['major']}" for y in o['high_years']))
    print('Physical limits: the plan\'s peak need against the most ever delivered in a year')
    for v in res['physical_limits'].values():
        if v['status'] == 'not sized':
            print(f"  {v['item']:<50} not sized; {v['lead_time']}")
        else:
            print(f"  {v['item']:<50} {v['status']:<32} needs {v['peak_need']:,.1f} {v['unit']} in {v['peak_year']}; record {v['record']:,.1f} ({v['record_year']})")


if __name__ == '__main__':
    report()
