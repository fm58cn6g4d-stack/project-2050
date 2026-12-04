#!/usr/bin/env python3
"""The delivery-capacity model, stage 4: room in the whole economy, and where the plan could push prices up.

Role: layers F and G of `MOD-delivery` (`MODEL-CARD.md`; design: `dossiers/foundations/notes/fable-2a-workforce-design.md`,
"Layer F" and "Layer G"; Espen's inflation-risk decision, `DEC-2026-12-03-12`). Status: exploratory. Standard library only.

It is a bounded indicator, not a macroeconomic model. It forecasts no inflation rate and models no Federal Reserve.
- **The sort** (`spending_sort.csv`): every booked line of the budget model's case `mixed` (the committed audit,
  `legacy/sources/recovery-budget-audit.csv`) split by hand into payments to people, purchases, public pay, building,
  payments to firms, and spending that replaces what households, employers and states pay today; every revenue line by
  who pays.
- **Two indicators by fiscal year,** as shares of CBO's potential output:
  - the plan's *new claim on real resources*: purchases, public pay and building, less the share that displaces private
    activity that would have used the same workers;
  - the plan's *net push on demand*: each kind of spending and tax times a demand weight (CBO's published ranges for
    how much a dollar of each moves output), spending less taxes.
- **Read against CBO's output gap.** What can raise prices is the change in the push from one year to the next (a steady
  push is something the economy has already adjusted to), on top of whatever slack or overheating CBO already projects.
- **The price table** (layer G): by sector and year, the flags from the worker groups, the physical limits and the
  economy-wide reading, each with who would bear a price rise and a rough size from past episodes.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SORT = os.path.join(HERE, 'spending_sort.csv')
AUDIT = os.path.join(ROOT, 'legacy', 'sources', 'recovery-budget-audit.csv')
WHOLE = os.path.join(ROOT, 'models', 'data', 'whole-federal-budget.csv')
CBO_10YR = os.path.join(ROOT, 'models', 'data', 'cbo', 'economic_economic_projections_fiscal_2026-02.csv')
INPUT_FILES = [SORT, AUDIT, WHOLE, CBO_10YR]
CASE_BOOKED = 'mixed'

YEARS = list(range(2029, 2041))
CASES = ('central', 'favourable', 'stress')
OUT_CATS = ('people', 'purchases', 'public_pay', 'building', 'business', 'replaces_private', 'abroad', 'bookkeeping')
REV_CATS = ('high', 'business', 'broad', 'health_swap')
REAL = ('purchases', 'public_pay', 'building')
FIELD = {'central': 'value', 'favourable': 'low', 'stress': 'high'}


def sort_rows():
    with open(SORT, newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def audit_rows():
    with open(AUDIT, newline='', encoding='utf-8') as fh:
        return [r for r in csv.DictReader(fh) if r['case'] == CASE_BOOKED and int(r['year']) in YEARS]


def by_category():
    """$ billion by fiscal year: outlays by kind ('o_...') and revenues by who pays ('r_...'), signs as booked."""
    S = {(r['line'], r['side']): r for r in sort_rows()}
    out = {y: {**{'o_' + c: 0.0 for c in OUT_CATS}, **{'r_' + c: 0.0 for c in REV_CATS}} for y in YEARS}
    for x in audit_rows():
        y = int(x['year'])
        for side, col, cats, pre in (('outlay', 'primary_outlay_change_bn', OUT_CATS, 'o_'), ('revenue', 'revenue_change_bn', REV_CATS, 'r_')):
            v = float(x[col])
            if abs(v) < 1e-12:
                continue
            s = S[(x['line'], side)]
            for c in cats:
                out[y][pre + c] += v * float(s[c])
    return out


def cbo_gap_and_potential():
    """CBO's output gap (percent of potential; positive is above potential) and nominal potential output, $ billion, by
    fiscal year. After 2036 the gap is held at CBO's last value and potential follows the whole-budget file's GDP."""
    gap, pot, gdp = {}, {}, {}
    with open(CBO_10YR, newline='') as fh:
        for r in csv.DictReader(fh):
            if r['variable'] == 'output_gap' and r['date'].isdigit():
                gap[int(r['date'])] = float(r['value'])
            if r['variable'] == 'potential_gdp' and r['date'].isdigit():
                pot[int(r['date'])] = float(r['value'])
    with open(WHOLE, newline='') as fh:
        for r in csv.DictReader(fh):
            if r['scenario'] == 'booked_plan':
                gdp[int(r['year'])] = float(r['gdp_bn'])
    last = max(gap)
    for y in YEARS:
        if y > last:
            gap[y] = gap[last]
            pot[y] = gdp[y] / (1 + gap[y] / 100.0)
    return {y: gap[y] for y in YEARS + [2028]}, {y: pot[y] for y in YEARS}


def run(p):
    """`p(id, field)` reads a parameter. Returns the two indicators and the economy-wide reading by fiscal year."""
    cat, (gap, pot) = by_category(), cbo_gap_and_potential()
    debt = {}
    with open(WHOLE, newline='') as fh:
        for r in csv.DictReader(fh):
            if r['scenario'] == 'booked_plan' and int(r['year']) in YEARS:
                debt[int(r['year'])] = float(r['debt_public_bn'])
    res = {'by_category_bn': cat, 'output_gap_pct': {y: gap[y] for y in YEARS}, 'potential_output_bn': pot, 'cases': {}}
    for case in CASES:
        f = FIELD[case]
        disp = p('real_claim_displaced_share', {'central': 'value', 'favourable': 'high', 'stress': 'low'}[case])
        # Taxes are subtracted, so a bound pairs the high spending weights with the low tax weights (stress) and the
        # reverse (favourable); the same end of both would partly cancel (Codex's review of #577). The broad-tax weight
        # also weights the spending that replaces private payments, which nets against the health swap; the net of
        # the three is a tax in every year, so it takes the tax side.
        ft = {'central': 'value', 'favourable': 'high', 'stress': 'low'}[case]
        m = {k: p('demand_weight_' + k, ft if k.startswith('tax_') else f)
             for k in ('people', 'purchases', 'building', 'business', 'tax_high', 'tax_business', 'tax_broad')}
        slope = p('inflation_per_point_of_excess', f)
        years, prev = {}, 0.0
        for y in YEARS:
            c = cat[y]
            claim = sum(c['o_' + k] for k in REAL) * (1 - disp)
            # spending that replaces what households, employers and states pay today frees that money: it counts like a
            # broad tax cut, and the contributions that take the place of premiums count like a broad tax
            spend = (c['o_people'] * m['people'] + (c['o_purchases'] + c['o_public_pay']) * m['purchases'] + c['o_building'] * m['building']
                     + c['o_business'] * m['business'] + c['o_replaces_private'] * m['tax_broad'])
            tax = c['r_high'] * m['tax_high'] + c['r_business'] * m['tax_business'] + (c['r_broad'] + c['r_health_swap']) * m['tax_broad']
            push_pct = 100 * (spend - tax) / pot[y]
            impulse = push_pct - prev
            prev = push_pct
            excess = impulse + gap[y]
            over = max(0.0, excess)
            infl = slope * over
            rate = p('taylor_gap', 'value') * over + p('taylor_inflation', 'value') * infl
            years[y] = dict(real_claim_bn=claim, real_claim_pct=100 * claim / pot[y], spending_push_bn=spend, tax_pull_bn=tax,
                            demand_push_pct=push_pct, impulse_pct=impulse, output_gap_pct=gap[y], excess_pct=excess,
                            flag='high' if excess > p('excess_demand_high', 'value') else 'raised' if excess > p('excess_demand_raised', 'value') else 'low',
                            rough_inflation_pts=infl, rough_policy_rate_pts=rate,
                            interest_cost_of_one_point_bn=debt[y] * 0.01)
        res['cases'][case] = dict(years=years, flagged_years={k: [y for y in YEARS if years[y]['flag'] == k] for k in ('raised', 'high')},
                                  peak_impulse_year=max(YEARS, key=lambda y: years[y]['impulse_pct']),
                                  peak_real_claim_year=max(YEARS, key=lambda y: years[y]['real_claim_pct']))
    # the VAT is a one-time step in the price level, separate from demand pressure
    vat = {y: sum(float(x['revenue_change_bn']) for x in audit_rows() if int(x['year']) == y and x['line'].startswith(VAT_LINE)) for y in YEARS}
    gross = {y: vat[y] / (1 - p('vat_offset_share', 'value')) for y in YEARS}
    full = max(YEARS, key=lambda y: gross[y] / pot[y])
    res['vat_price_step'] = dict(first_year=next((y for y in YEARS if vat[y] > 0), None), net_receipts_bn=vat,
                                 price_level_pct={k: 100 * gross[full] / (p('consumer_spending_share', fld) * pot[full])
                                                  for k, fld in (('central', 'value'), ('favourable', 'high'), ('stress', 'low'))},
                                 note='the tax collected before the income and payroll offset, as a share of consumer spending, if all of it is passed on to prices; a one-time step spread over the phase-in, not a lasting rise in inflation')
    return res


VAT_LINE = 'Settlement S15'

# ---------- Layer G: the price table ----------
# sector: (name, worker groups, physical limits, who bears it, booked lines whose cost is exposed)
SECTORS = {
    'home_care': ('Home care and nursing-home pay and rates', ('home_care',), (), 'the federal budget (the plan pays the rates)', ('HLT-9', 'HLT-10', 'HLT-4')),
    'child_care': ('Child care and pre-K pay and fees', ('early_ed',), (), 'the federal budget and parents who still pay fees', ('FAM-2',)),
    'clinical': ('Nurses\' and physicians\' pay', ('rn', 'physicians'), (), 'the federal budget (the single plan pays providers)', ('HLT-7',)),
    'construction': ('Construction costs: homes, transportation, power plants and lines', ('construction', 'electricians'), (),
                     'the federal budget and private builders and home buyers', ('MOV-29', 'MOV-30', 'MOV-31', 'CLI-10', 'CLI-10G', 'CLI-7K', 'DEM-17')),
    'grid_equipment': ('Grid equipment, line crews and power-plant connections', ('line_workers',), ('wind_solar', 'wind', 'storage', 'transformers'),
                       'electricity customers, and the federal budget through the clean-energy credits', ('CLI-1', 'CLI-5')),
    'heat_pumps': ('Heat pumps and their installation', ('hvac',), ('heat_pumps',), 'households, and the federal budget through retrofit grants', ('CLI-5W',)),
}
LEVEL = {'low': 0, 'raised': 1, 'high': 2}
NAME = {v: k for k, v in LEVEL.items()}


def price_table(p, worker_year_flags, physical, econ):
    """`worker_year_flags[case][group][year]` is 'low', 'raised' or 'high'; `physical` is the physical-limits result; `econ`
    is `run()`'s. For each sector and year: the highest flag among its worker groups and physical limits; the years
    flagged; a rough size from past episodes; who bears it; and the booked dollars exposed in the flagged years."""
    audit = {}
    for x in audit_rows():
        audit.setdefault(x['line'], {})[int(x['year'])] = float(x['primary_outlay_change_bn'])
    out = {}
    for sid, (name, groups, limits, bears, lines) in SECTORS.items():
        cases = {}
        for case in CASES:
            ys = {}
            for y in YEARS:
                lv = max([LEVEL[worker_year_flags[case][g][y]] for g in groups] or [0])
                for l in limits:
                    v = physical[l]
                    if v['status'] == 'not sized':
                        continue
                    lv = max(lv, 2 if y in v['years_above_record'] else 1 if y in v['years_above_best_three'] else 0)
                ys[y] = NAME[lv]
            flagged = [y for y in YEARS if ys[y] != 'low']
            exposed = sum(audit.get(l, {}).get(y, 0.0) for l in lines for y in flagged) * p('price_exposed_share_' + sid, 'value')
            lo, hi = p('price_premium_' + sid, 'low'), p('price_premium_' + sid, 'high')
            cases[case] = dict(years=ys, raised_years=[y for y in YEARS if ys[y] == 'raised'], high_years=[y for y in YEARS if ys[y] == 'high'],
                               flagged_years_count=len(flagged),
                               booked_outlays_exposed_bn=exposed, rough_added_cost_bn=dict(low=exposed * lo / 100, high=exposed * hi / 100))
        out[sid] = dict(sector=name, bears=bears, lines=list(lines), premium_pct=dict(low=p('price_premium_' + sid, 'low'), high=p('price_premium_' + sid, 'high')),
                        not_sized=[physical[l]['item'] for l in limits if physical[l]['status'] == 'not sized'], cases=cases)
    out['economy_wide'] = dict(sector='Prices in general, and interest rates', bears='households (prices) and the federal budget (interest on the debt)', lines=[],
                               cases={case: dict(years={y: econ['cases'][case]['years'][y]['flag'] for y in YEARS},
                                                 raised_years=econ['cases'][case]['flagged_years']['raised'],
                                                 high_years=econ['cases'][case]['flagged_years']['high']) for case in CASES})
    return out


def episode_excess(p, pushes, gap, field='value'):
    """The economy-wide reading applied to a past episode: `pushes` maps a demand-weight key ('people', 'purchases',
    'building', 'tax_high', ...) to the yearly change in that kind of spending (or, for a tax key, tax cut) in percent
    of GDP; a key 'direct' is a change in demand already in percent of GDP. Returns the excess (change in push plus the
    output gap) and its flag, on the same weights and thresholds the plan is read with."""
    push = sum(v * (1.0 if k == 'direct' else p('demand_weight_' + k, field)) for k, v in pushes.items())
    excess = push + gap
    return excess, ('high' if excess > p('excess_demand_high', 'value') else 'raised' if excess > p('excess_demand_raised', 'value') else 'low')
