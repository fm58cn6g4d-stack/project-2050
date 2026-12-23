#!/usr/bin/env python3
"""household_distribution.py: earnings, cash and resources by fifth; winners and losers by kind of household; cash flow
by year (strategic review R05 and R06).

Role: R05 asks for earnings, disposable cash and service-inclusive resources kept apart, with before/after
distributions by fifth and stated denominators; R06 for winners and losers by kind of household (childless workers,
retirees, renters, rural households) and cash flow by year, and for income shocks. This tool reads the plan as D3 sees
it (scenario Q-G, the package the gap books) plus the rows R04 added for what D3 leaves out
(`household_reconciliation.py`), and:
  * classes every row into one channel: earnings, capital income, direct taxes and contributions, cash benefits,
    health costs (premiums and out-of-pocket), consumption taxes and fees, or services in kind;
  * R05: each fifth's earnings, market income and disposable cash before and after, the further changes in health
    costs, prices and services, and each fifth's share of the total before and after;
  * R06: spreads every row's fifth amount over the fifth's households in proportion to the row's base in the household
    (measured on the CPS where the key is measured, a stated proxy where it is typed), then counts winners and losers by
    kind of household; and each fifth's net change by year, FY2030-39.
Status: analysis, tier 2. Books nothing; changes no adopted input.

Data: the CPS ASEC 2026 households (income year 2025) aged to 2029 (`models/tools/household`), grown to the middle of
D3's window (FY2034-35) with nominal GDP per household; metropolitan status from the same survey's household file
(`models/data/household/metro.csv.gz`, GTMETSTA). Survey data, projected forward: not tax records, and the CPS
under-covers top incomes, so shares are of the survey's household income, not of national income.

Writes `dossiers/foundations/fair-financing/notes/household-distribution.md` with `--write`;
`test_household_distribution.py` checks it. Run after the common rebuild:
    python3 models/bookings/household_distribution.py [--write]
"""
import argparse
import csv
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / 'models/tools'),
                str(ROOT / 'models/tools/financing-protection'), str(ROOT / 'models/tools/household')]
import household_reconciliation as HR  # noqa: E402

OUT = ROOT / 'dossiers/foundations/fair-financing/notes/household-distribution.md'
METRO = ROOT / 'models/data/household/metro.csv.gz'
FIFTHS = ('Q1', 'Q2', 'Q3', 'Q4', 'Q5')
YEARS = list(range(2030, 2040))

# ---------------------------------------------------------------- channels
CHANNELS = ('earnings', 'capital', 'taxes', 'cash', 'health', 'prices', 'services')
CH_LABEL = {'earnings': 'Earnings (pay)', 'capital': 'Capital income', 'taxes': 'Direct taxes and contributions',
            'cash': 'Cash benefits', 'health': 'Health premiums and out-of-pocket costs',
            'prices': 'Consumption taxes and fees', 'services': 'Noncash benefits (SNAP) and services in kind'}
ROW_CHANNEL = {}
for ch, ids in {
    'earnings': ['H7w', 'HEC', 'HLT10', 'MW'],
    'capital': ['LKE', 'CROP', 'FEES'],
    'taxes': ['G3', 'G9', 'G11', 'G6', 'H1b', 'GX', 'G8', 'G10', 'H1a', 'O1', 'O2', 'P1', 'EDU7', 'C18', 'C35', 'C39',
              'C41', 'C43', 'H7x', 'HCUwg', 'HCUg', 'HCW', 'HCAg', 'HCP', 'HCH', 'HEX', 'HS1', 'HS2g', 'HS3', 'EDUPg',
              'ICH', 'GXg', 'OUTg', 'DEDg', 'SSF', 'LVc', 'IRSa', 'HXMg',
              'SURg', 'SUR3g', 'G11Tg',    # P4's top-end measures (R07-R17 stage 2 batch 6)
              'G6D', 'HS3L'],              # the HS3-G6 joint re-estimate (DEC-2026-12-17-04)
    'cash': ['F1', 'INC1', 'INC3', 'INC4', 'F3', 'F5', 'E2d', 'VATRg', 'LAB9', 'LAB11', 'LAB18', 'E12',
             'H7c', 'LVb', 'LAB10', 'CLI11', 'E1h', 'AI4a', 'PH3', 'H7cm', 'VATPs', 'VATPi', 'VATPc',
             'INC1U',   # INC-1's upper tier, the B3 guard (DEC-2026-12-08-05; R07-R17 stage 2 batch 10)
             'CLI1HC'],  # 25C for tax year 2029, a credit like E1h (DEC-2026-12-22-19; climate_r1_booking.py)
    'health': ['H7h', 'PB', 'MA'],
    'prices': ['C1', 'C2', 'C3', 'C1P', 'CB1', 'MR', 'MRc', 'PS1', 'VATg', 'CES', 'MR3'],
    'services': ['INC2', 'INC2D', 'F2', 'EDU', 'EDU3', 'EDU4', 'LAB8', 'EDUB', 'H9', 'LTCs', 'H1', 'H2', 'H3', 'H4', 'H5p', 'HOU', 'INC5',
                 'HOU2', 'HOU2c', 'CLIW', 'CLIL', 'E2t', 'NSC10', 'VATPn',
                 'CLI5H1'],  # the bill credit's first winter, a bill credit like CLIL (DEC-2026-12-22-03)
}.items():
    for i in ids:
        ROW_CHANNEL[i] = ch
# Corporate rows split by part: the workers' 25% lowers pay, the owners' 75% capital income (the JCT/CBO convention)
SPLIT = {'G1', 'G5', 'G7', 'C40', 'HS4', 'C38', 'MWc'}
PART_CHANNEL = {'wages': 'earnings', 'capital': 'capital', 'consumption': 'prices'}

# Within a fifth, a typed (legacy) key is spread by a proxy in the household (stated in the note).
PROXY = {
    'capital': lambda h, v: max(h['capital'], 0.0), 'consumption': lambda h, v: max(h['expanded'], 0.0),
    'energy': lambda h, v: max(h['expanded'], 0.0), 'gasoline': lambda h, v: max(h['expanded'], 0.0),
    'alcohol': lambda h, v: h['adults'], 'service': lambda h, v: h['adults'], 'vat_rebate': lambda h, v: h['adults'],
    'childcare': lambda h, v: h['children'], 'education': lambda h, v: h['children'], 'meals': lambda h, v: h['children'],
    'leave_benefit': lambda h, v: h['wages'], 'workers_ai': lambda h, v: h['wages'], 'hh_clean': lambda h, v: max(h['expanded'], 0.0),
    'medicaid_ltc': lambda h, v: h['n_medicaid'], 'ltc_universal': lambda h, v: h['n_medicaid'] + h['n_medicare'],
    'public_opt': lambda h, v: h['n_marketplace'], 'employer_cov': lambda h, v: h['n_employer_cov'],
    'exclusion_end': lambda h, v: h['n_employer_cov'], 'employer_contrib': lambda h, v: v['band'][h['hh']],
    'health_contrib': lambda h, v: v['taxable'][h['hh']], 'health_contrib_wave': lambda h, v: v['taxable'][h['hh']],
    'health_contrib_avoid': lambda h, v: v['high'][h['hh']], 'health_hh': None, 'health_credit': None,
    'state_tax': lambda h, v: max(h['state_tax'], 0.0),
}
TOP_KEYS = ('above400k', 'above450k', 'inv400k', 'billionaires', 'death_gains', 'estate', 'brackets_top', 'enforcement',
            'ftt', 'donors', 'above250k_wages')


def setup():
    import packages as K
    import health_financing as HF
    import provisions as P
    hh = K.Household()
    D = hh.D
    name = next(n for n in D.SCEN if n.startswith('Q-G'))
    opts, drop = D.SCEN[name][0], (D.SCEN[name][1] if len(D.SCEN[name]) > 1 else ())
    rows = {}
    for rid, label, side, amt, parts, basis in D.ROWS:
        if rid not in drop:
            rows[rid] = dict(side=side, parts=parts, label=label)
    for o in opts:
        if o != 'DEC':
            side, amt, parts, label = D.OPTIONS[o]
            rows[o] = dict(side=side, parts=parts, label=label)
    R = HR.build()
    HR.register_state_tax(D, hh.B)
    for a in R['added']:
        if a['id'] not in rows:               # not yet a Q-G row (before the E standard's rows were written)
            rows[a['id']] = dict(side=a['side'], parts=[(a['key'], a['dec'] / 1000)], label=a['label'], added=a)
    return D, opts, drop, rows, R, hh, HF, P


def per_fifth(D, rows):
    """{row: {channel: {fifth: $ a household a year, FY2030-39 average, + = better off}}}."""
    out = {}
    for rid, r in rows.items():
        sgn = 1 if r['side'] == 'benefit' else -1
        res = {}
        for key, tn in r['parts']:
            ch = PART_CHANNEL.get(key, 'taxes') if rid in SPLIT else ROW_CHANNEL[rid]
            dist = D.dist([(key, tn)])
            c = res.setdefault(ch, {g: 0.0 for g in FIFTHS})
            for g in FIFTHS:
                c[g] += sgn * D.per_hh(dist[g], g)
        out[rid] = res
    return out


def new_key_values(key):
    """{household: value} for the December 1 rows' own keys, as their rows measure them."""
    import settlement_booking as SB
    if key == 'health_floor':
        return SB.hh_values(SB.floor_fall())
    if key == 'health_credit_medicare':
        c = SB.credit_base('medicare')
        return SB.hh_values(lambda u: c.get(u['tid'], 0.0))
    import min_wage_household as MWH
    v = {}
    for e in MWH.estimate().values():
        v[e['hh']] = v.get(e['hh'], 0.0) + e['gross'][2035] * e['keep']
    return v


def household_bases(B, HF, P):
    """A base function for every key: measured keys on their CPS base, typed keys on the proxies above."""
    vals = HF.keys()[4]['vals']
    specs = P.key_specs()
    ctx = HF.context()
    hb = HF._bases(ctx)
    cache = {}

    def base(key):
        if key in cache:
            return cache[key]
        spec = specs.get(key)
        if spec and spec['method'] == 'micro':
            v = P.household_base(B, spec['base'])
            f = (lambda h, v=v: v[h['hh']])
        elif key in TOP_KEYS:
            f = (lambda h: max(h['market'], 0.0))
        elif key == 'health_hh':
            f = hb['health_hh']
        elif key == 'health_credit':
            f = (lambda h: vals['band'][h['hh']] if h['n_employer_cov'] + h['n_marketplace'] + h['n_medicare'] == 0 else 0.0)
        elif key in ('health_floor', 'health_credit_medicare', 'min_wage'):
            v = new_key_values(key)
            f = (lambda h, v=v: v.get(h['hh'], 0.0))
        elif key in PROXY:
            f = (lambda h, p=PROXY[key]: p(h, vals))
        else:
            raise KeyError('no base for key %s' % key)
        cache[key] = f
        return f
    return base


def spread(D, rows, H, base):
    """Each household's net change ($ a year, FY2030-39 average) from every row, each fifth's amount spread over its
    households in proportion to the row's base (equally where the fifth has none of it); by channel too."""
    net = {h['hh']: 0.0 for h in H}
    by_ch = {ch: {h['hh']: 0.0 for h in H} for ch in CHANNELS}
    byq = {q: [h for h in H if h['g5'] == q] for q in range(1, 6)}
    for rid, r in rows.items():
        sgn = 1 if r['side'] == 'benefit' else -1
        for key, tn in r['parts']:
            ch = PART_CHANNEL.get(key, 'taxes') if rid in SPLIT else ROW_CHANNEL[rid]
            dist = D.dist([(key, tn)])
            f = base(key)
            for q, Hq in byq.items():
                avg = sgn * D.per_hh(dist['Q%d' % q], 'Q%d' % q)
                if not avg:
                    continue
                w = sum(h['weight'] for h in Hq)
                m = sum(h['weight'] * f(h) for h in Hq) / w
                for h in Hq:
                    v = avg * (f(h) / m if m else 1.0)
                    net[h['hh']] += v
                    by_ch[ch][h['hh']] += v
    return net, by_ch


def wmean(pairs):
    w = sum(b for _, b in pairs)
    return sum(a * b for a, b in pairs) / w if w else None


def build(extra=None):
    """Everything the note reports. `extra` (scenario app round 3 step 7, a full run of a scenario; never for the note)
    adds a scenario's keyed changes as rows of their own beside Q-G's: {row id: {side, parts, label, channel, fracs, path}},
    `parts` the ten-year amounts by key as D3's rows have them ($T, FY2030-39), `path` the gain by year ($B), `fracs` the key
    mix. Left out, nothing changes."""
    D, opts, drop, rows, R, hh, HF, P = setup()
    for rid, r in (extra or {}).items():
        if rid in rows:
            raise SystemExit('household_distribution: an added scenario row %s is already a row' % rid)
        rows[rid] = r
        ROW_CHANNEL.setdefault(rid, r['channel'])
    B = hh.B
    H = B['households']
    grow = (P.per_household('gdp', 2034, 2029) + P.per_household('gdp', 2035, 2029)) / 2
    moop = {}
    for s in B['spm']:
        moop[s['hh']] = moop.get(s['hh'], 0.0) + s['medical']
    old = {}
    for u in B['units']:
        if max(u['age_h'], u['age_s'] or 0) >= 65:
            old[u['hh']] = True
    metro = {}
    with gzip.open(METRO, 'rt', newline='') as f:
        for r in csv.DictReader(f):
            metro[int(r['hh'])] = int(r['gtmetsta'])

    # ---- R05: levels by fifth, FY2034-35 dollars, and the channel changes (FY2030-39 averages)
    pf = per_fifth(D, rows)
    ch = {c: {g: sum(v.get(c, {}).get(g, 0.0) for v in pf.values()) for g in FIFTHS} for c in CHANNELS}
    lev = {}
    for q in range(1, 6):
        Hq = [h for h in H if h['g5'] == q]
        w = sum(h['weight'] for h in Hq)
        avg = lambda f: sum(h['weight'] * f(h) for h in Hq) / w * grow   # noqa: E731
        lev['Q%d' % q] = dict(
            weight=w, persons=sum(h['weight'] * h['numper'] for h in Hq) / w, earnings=avg(lambda h: h['wages']),
            market=avg(lambda h: h['market']),
            disposable=avg(lambda h: h['cash'] - h['income_tax'] - (h['payroll'] - h['payroll_er']) - h['state_tax']),
            moop=avg(lambda h: moop.get(h['hh'], 0.0)), expanded=avg(lambda h: h['expanded']))
    # ---- R06: every household
    base = household_bases(B, HF, P)
    net, by_ch = spread(D, rows, H, base)
    groups = {
        'All households': lambda h: True,
        'Working-age, no children (workers without children)': lambda h: h['children'] == 0 and h['wages'] > 0 and not old.get(h['hh']),
        'Families with children': lambda h: h['children'] > 0,
        'Retirees (65+, no pay)': lambda h: old.get(h['hh']) and h['wages'] <= 0,
        'Older households with pay (65+, working)': lambda h: old.get(h['hh']) and h['wages'] > 0,
        'Renters': lambda h: h['tenure'] == 2,
        'Homeowners': lambda h: h['tenure'] == 1,
        'Rural (outside metro areas)': lambda h: metro.get(h['hh']) == 2,
        'Metro': lambda h: metro.get(h['hh']) == 1,
        'Employer coverage in the household': lambda h: h['n_employer_cov'] > 0,
        'Individual-market coverage, no employer coverage': lambda h: h['n_marketplace'] > 0 and h['n_employer_cov'] == 0,
    }
    sub = {}
    for name, sel in groups.items():
        for scope, ok in (('all', lambda h: True), ('Q1-Q4', lambda h: h['g5'] <= 4)):
            S = [h for h in H if sel(h) and ok(h)]
            w = sum(h['weight'] for h in S)
            if not w:
                continue
            sub[(name, scope)] = dict(
                share=100 * w / sum(h['weight'] for h in H if ok(h)),
                avg=sum(h['weight'] * net[h['hh']] for h in S) / w,
                lose=100 * sum(h['weight'] for h in S if net[h['hh']] < 0) / w,
                lose2=100 * sum(h['weight'] for h in S if net[h['hh']] < -0.02 * max(h['expanded'] * grow, 1.0)) / w,
                lose3=100 * sum(h['weight'] for h in S if net[h['hh']] < -B3_LINE * max(h['expanded'] * grow, 1.0)) / w,
                by_ch={c: sum(h['weight'] * by_ch[c][h['hh']] for h in S) / w for c in CHANNELS})
    rural_q = {}
    for q in range(1, 6):
        for lab, m in (('rural', 2), ('metro', 1)):
            S = [h for h in H if h['g5'] == q and metro.get(h['hh']) == m]
            w = sum(h['weight'] for h in S)
            rural_q[(lab, 'Q%d' % q)] = sum(h['weight'] * net[h['hh']] for h in S) / w if w else None
    # ---- cash flow by year: Q-G's own path (D.series) and the added rows' booked years
    series = D.series(opts)
    # The Climate Dividend's year path is the decided CLI-2 since DEC-2026-12-01-14 (d3.py annual_fraction), so years and
    # window agree without a correction here.
    amt = next(a for rid, _, _, a, _, _ in D.ROWS if rid == 'E2d')
    e2d_path = sum(D.annual_fraction('E2d', amt, y) for y in YEARS)
    yearly = {y: {g: series[y][g] for g in FIFTHS} for y in YEARS}
    add_y = added_by_year(D, R)
    for y in YEARS:
        for g in FIFTHS:
            yearly[y][g] += add_y[y][g]
    for rid, r in (extra or {}).items():       # a scenario's keyed changes, by year, as added_by_year spreads a row
        sh = D.dist(r['fracs'])
        for y in YEARS:
            for g in FIFTHS:
                yearly[y][g] += r['path'].get(y, 0.0) * 1e9 * sh[g] / (D.HH * 0.2)
    shocks = income_shocks()
    # ---- the household-type goals by year (OUT-04-T2, OUT-11-T2 and B3's own path), only for the note: a full run of a
    # scenario reads B3 and F2 on the window as before
    by_year = None if extra else goals_by_year(D, rows, H, base, HF, P, old, metro)
    hh2040 = None
    if extra:   # A2's input from a scenario (step 7): each household's FY2040 change in cash, as spread above
        r40 = {rid: dict(r, parts=[(k, c * r.get('y2040', 0.0) * 10 / 1000) for k, c in r['fracs']])
               for rid, r in extra.items() if ROW_CHANNEL[rid] in A2_CHANNELS and r.get('y2040')}
        hh2040 = spread(D, r40, H, base)[0] if r40 else {h['hh']: 0.0 for h in H}
    return dict(by_year=by_year, hh2040=hh2040, lev=lev, ch=ch, pf=pf, sub=sub, rural_q=rural_q, yearly=yearly, series=series, add_y=add_y, shocks=shocks,
                pub={g: R['pub'][g] for g in FIFTHS}, delta={g: R['delta'][g] for g in FIFTHS}, grow=grow,
                fb40=R['fallback'][2040], n_rows=len(rows), e2d=(amt, e2d_path))


def _row_amount(D, rid):
    for r_, _, _, a, _, _ in D.ROWS:
        if r_ == rid:
            return a
    return D.OPTIONS[rid][1] if rid in D.OPTIONS else None


def goals_by_year(D, rows, H, base, HF, P, old, metro):
    """The household-type goals read in each year FY2030-39, by the method of the B3 guard's memo
    (`dossiers/foundations/fair-financing/memos/R07-R17-stage2-b10-b3-guard-pricing.py`, which printed B3 by year): every
    Q-G row reweighted by its own year path (`d3.annual_fraction`, scaled so the ten years average to the window's
    amount), each loss line drawn on that year's income (nominal GDP per household; past FY2036 on the path to FY2040's
    growth); rows added outside Q-G stay flat. Returns, by year: B3 (`DEC-2026-12-08-02`); OUT-04-T2, renter households
    in Q1-Q4 losing more than 3% of income (no more than 5%, `DEC-2026-12-11-04`); OUT-11-T2, the share of rural and of
    metro households in Q1-Q4 losing anything and coming out ahead (rural at least as likely to come out ahead,
    `DEC-2026-12-11-05`)."""
    ig40 = HF.keys()[4]['grow']
    gph = {y: P.per_household('gdp', y, 2029) for y in range(2030, 2037)}
    for y in range(2037, 2041):
        gph[y] = gph[2036] * (ig40 / gph[2036]) ** ((y - 2036) / 4)
    af = {}
    for rid in rows:
        amt = _row_amount(D, rid)
        a = {y: D.annual_fraction(rid, amt, y) for y in YEARS} if amt else None
        tot = sum(a.values()) if a else 0
        af[rid] = {y: (a[y] / (tot / 10) if tot else 1.0) for y in YEARS}
    q14 = [h for h in H if h['g5'] <= 4]
    sel = {'b3': [h for h in q14 if h['children'] == 0 and h['wages'] > 0 and not old.get(h['hh'])],
           'renters': [h for h in q14 if h['tenure'] == 2],
           'rural': [h for h in q14 if metro.get(h['hh']) == 2],
           'metro': [h for h in q14 if metro.get(h['hh']) == 1]}
    wt = {k: sum(h['weight'] for h in S) for k, S in sel.items()}
    out = {}
    for y in YEARS:
        ry = {rid: dict(r, parts=[(k, tn * af[rid][y]) for k, tn in r['parts']]) for rid, r in rows.items()}
        net, _ = spread(D, ry, H, base)
        over3 = lambda S: 100 * sum(h['weight'] for h in S if net[h['hh']] < -B3_LINE * max(h['expanded'] * gph[y], 1.0))  # noqa: E731
        lose = lambda S: 100 * sum(h['weight'] for h in S if net[h['hh']] < 0)  # noqa: E731
        ahead = lambda S: 100 * sum(h['weight'] for h in S if net[h['hh']] > 0)  # noqa: E731
        out[y] = dict(b3=over3(sel['b3']) / wt['b3'], renters_over3=over3(sel['renters']) / wt['renters'],
                      rural_lose=lose(sel['rural']) / wt['rural'], metro_lose=lose(sel['metro']) / wt['metro'],
                      rural_ahead=ahead(sel['rural']) / wt['rural'], metro_ahead=ahead(sel['metro']) / wt['metro'])
    return dict(years=out, flat=sorted(rid for rid in rows if all(v == 1.0 for v in af[rid].values())))


SHOCKS = (('Single worker', 'single', 1, 0, 55_000, 25_000), ('Couple, two children', 'joint', 4, 2, 110_000, 60_000),
          ('Couple, two children, lower pay', 'joint', 4, 2, 70_000, 30_000))


def income_shocks():
    """FY2040, 2026 dollars: how the plan's income-based charges respond in the same year when a household's AGI falls
    (half a year without work): the health contribution (booked R), the VAT rebate under G30 and copays (none below
    200% of poverty). Coverage itself does not depend on the job. Illustrative households, not survey records."""
    import fiscal_revision as FR
    th = FR.TakeHome(FR.Mature())
    HC, price = th.HC, th.hctx['price_2040']
    o = HC.unified_package(th.hctx, th.case, HC.unified_spec(R=FR.FP.R_BOOKED, S=5.0 + th.fold, **HC.booked_exemption()))
    reb_adult = FR.VAT_RATE * FR.REBATE_PER_POINT_2040 / price
    out = []
    for lab, fs, n, kids, a0, a1 in SHOCKS:
        adults = n - kids
        row = dict(label=lab, before=a0, after=a1)
        for k, a in (('b', a0), ('a', a1)):
            row['contrib_' + k] = HC.contribution(a, fs, o, n)
            row['rebate_' + k] = reb_adult * adults * FR.rebate_factor(a, fs)
            row['copay_' + k] = 0.0 if a < HC.fpl200(n) else HC.COPAY_2040 * n
        out.append(row)
    return out


def added_by_year(D, R):
    """The added rows' amounts by year ($ a household, by fifth): their booked lines' years where the audit has them,
    the fallback's own path, and flat where it has neither."""
    B = R['B']
    import csv as _csv
    yr = {}
    with HR.AUDIT.open(newline='') as f:
        for r in _csv.DictReader(f):
            if r['case'] == 'mixed' and int(r['year']) in YEARS:
                d = yr.setdefault(r['line'], {})
                d[int(r['year'])] = (float(r['revenue_change_bn']), float(r['primary_outlay_change_bn']))
    prof = D.profiles()
    out = {y: {g: 0.0 for g in FIFTHS} for y in YEARS}
    for a in R['added']:
        if a.get('in_d3'):
            continue                          # Q-G carries it on its own profile (D.series)
        side = a['side']
        if a['id'] == 'SSF':
            path = {y: R['fallback'][y] for y in YEARS}
        elif a['id'] in ('LVc', 'LVb'):
            rid, k = ('P1', 0) if a['id'] == 'LVc' else ('F3', 1)
            pr = prof.get(rid, [0.1] * 10)   # rows without a profile of their own are flat, as in D3.series
            path = {y: R['leave_by_year'][y][k] - 900.0 * pr[YEARS.index(y)] for y in YEARS}
        elif a['id'] == 'AI4a':
            path = {y: a['dec'] / 200.0 * yr['AI-4'].get(y, (0, 0))[1] for y in YEARS}
        elif a['id'] == 'PH3':
            path = {y: 0.3 * yr[a['lines'][0]].get(y, (0, 0))[1] for y in YEARS}
        elif all(ln in yr for ln in a['lines']):
            k = 0 if side == 'cost' else 1
            path = {y: sum(yr[ln].get(y, (0, 0))[k] for ln in a['lines']) for y in YEARS}
            if a['id'] == 'CROP':
                path = {y: -sum(yr[ln].get(y, (0, 0))[1] for ln in a['lines']) for y in YEARS}
        else:
            path = {y: a['dec'] / 10 for y in YEARS}
        sgn = 1 if side == 'benefit' else -1
        sh = D.dist([(a['key'], 1.0)])
        for y in YEARS:
            for g in FIFTHS:
                out[y][g] += sgn * path[y] * 1e9 * sh[g] / (D.HH * 0.2)
    return out


# ---------------------------------------------------------------- the note
def money(v):
    if v is None:
        return '—'
    return ('+' if v >= 0 else '−') + '$' + format(round(abs(v)), ',')


B3_GROUP = 'Working-age, no children (workers without children)'
B3_GOAL = 'no more than 10% by FY2035; met on the 3% line, R12 priced on the old 2% line'
# B3's line: a household in the B3 group counts against the goal if it loses more than this share of its expanded cash
# income. 2% until December 4, 2026; Espen moved it to 3% (DEC-2026-12-04-08: "move B3's line to 3%"). The 2% reading
# stays in the tables beside it, as a measure, not the goal.
B3_LINE = 0.03
# The channels a full run carries into A2 (scenario app step 7, the lead's option (a)): what reaches a worker in cash,
# pay, direct taxes and cash benefits; not prices, services in kind, health costs or capital income.
A2_CHANNELS = ('earnings', 'taxes', 'cash')
B3_GOAL_PCT = 10.0     # DEC-2026-12-01-06, kept at 10% by -16


def f2_text(d):
    y = d['yearly']
    bad = [(yr, g) for yr in YEARS for g in FIFTHS[:4] if y[yr][g] < 0]
    if not bad:
        return 'met: the thinnest is %s in FY%d (%s)' % (min(((g, yr) for yr in YEARS for g in FIFTHS[:4]), key=lambda t: y[t[1]][t[0]])[0],
                                                       min(((g, yr) for yr in YEARS for g in FIFTHS[:4]), key=lambda t: y[t[1]][t[0]])[1],
                                                       money(min(y[yr][g] for yr in YEARS for g in FIFTHS[:4])))
    return 'not met: ' + '; '.join('%s in FY%d (%s)' % (g, yr, money(y[yr][g])) for yr, g in bad)


def goals(d):
    """B3 and F2 as the note and goals.csv read them: B3, the share of working-age households without children in Q1-Q4
    losing more than B3's line of income (FY2030-39 average); F2, the thinnest yearly change of any fifth below the top,
    FY2030-39 ($ a household; negative means a fifth falls behind)."""
    y = d['yearly']
    return {'b3': d['sub'][(B3_GROUP, 'Q1-Q4')]['lose3'],
            'f2': min(y[yr][g] for yr in YEARS for g in FIFTHS[:4]),
            'f2_where': min(((g, yr) for yr in YEARS for g in FIFTHS[:4]), key=lambda t: y[t[1]][t[0]])}


def pct(v):
    return '—' if v is None else '%.1f%%' % v


def markdown(d):
    lev, ch = d['lev'], d['ch']
    tot = lambda f: sum(lev[g]['weight'] * f(g) for g in FIFTHS)   # noqa: E731
    L = ['# Who gains and who pays: earnings, cash and resources by fifth and by kind of household (R05, R06)', '',
         'Generated by `models/bookings/household_distribution.py --write` after the common rebuild. Role: strategic '
         'review R05 and R06, and the checks of the December 1 household goals (B3\'s guardrail, `DEC-2026-12-01-06`; '
         'F2\'s first-year test, `-10`). Status: analysis; it books nothing. The plan is D3\'s scenario Q-G, which since '
         'the E standard (`DEC-2026-12-01-09`) carries every booked household line, with the minimum wage as an estimate '
         '(`-13`) ([household-reconciliation.md](household-reconciliation.md)): %d rows in all. The learnings are in '
         '[household-learnings.md](household-learnings.md).' % d['n_rows'], '',
         HR.fiscal_line('Fiscal context first: the booked plan still runs') + ' These tables show who pays and who gains; '
         'they do not show whether the budget balances.', '',
         '## The December 1 goal checks', '',
         '| Goal | Measure | Now |', '| --- | --- | --- |',
         '| B3 guardrail (`DEC-2026-12-01-06`; line at %d%% since `DEC-2026-12-04-08`) | Working-age households without children in Q1-Q4 losing more than %d%% of income, FY2030-39 average (goal: %s) | **%s** (%s; %s lose at all; %s lose more than 2%%) |' % (
             round(100 * B3_LINE), round(100 * B3_LINE), B3_GOAL, pct(d['sub'][(B3_GROUP, 'Q1-Q4')]['lose3']),
             'goal met' if d['sub'][(B3_GROUP, 'Q1-Q4')]['lose3'] <= B3_GOAL_PCT else 'goal not met',
             pct(d['sub'][(B3_GROUP, 'Q1-Q4')]['lose']), pct(d['sub'][(B3_GROUP, 'Q1-Q4')]['lose2'])),
         '| F2 (`DEC-2026-12-01-10`) | Every fifth below the top ahead in every year from FY2030 | **%s** |' % f2_text(d),
         '| Each fifth, FY2030-39 average | $ a household a year | %s |' % ', '.join(
             '%s %s' % (g, money(sum(d['ch'][c][g] for c in CHANNELS))) for g in FIFTHS), '',
         '**Data and denominators.** CPS ASEC 2026 households (survey data, income year 2025), aged to 2029 and grown to '
         'the middle of FY2030-39 (FY2034-35) with nominal GDP per household (×%.3f). Fifths are D3\'s: equal numbers of '
         'households ranked by size-adjusted expanded cash income. Every figure is per household per year, FY2030-39 '
         'average, nominal dollars, unless a table says otherwise. Shares are of the survey\'s household totals, which '
         'under-cover top incomes: they are not shares of national income. Static: no change in work, prices or '
         'behaviour beyond D3\'s conventions.' % d['grow'], '',
         '## 1. R05: earnings, disposable cash and resources, kept apart', '',
         'Each row of the plan goes to one channel. Corporate taxes are split: 25% lowers pay and 75% lowers capital '
         'income (JCT/CBO). Payroll and health contributions count as direct taxes. The plan\'s health premiums and '
         'out-of-pocket savings are their own channel: they are cash households stop spending, not income.', '',
         '| Channel ($ a household a year) | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- |']
    for c in CHANNELS:
        L.append('| %s | ' % CH_LABEL[c] + ' | '.join(money(ch[c][g]) for g in FIFTHS) + ' |')
    L.append('| **Net (D3, scenario Q-G)** | ' + ' | '.join('**%s**' % money(sum(ch[c][g] for c in CHANNELS)) for g in FIFTHS) + ' |')
    L += ['', '### Levels before and after (FY2034-35 dollars a household)', '',
          '| Measure | | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- | --- |']
    meas = [('Earnings', 'earnings', ('earnings',)), ('Market income', 'market', ('earnings', 'capital')),
            ('Disposable cash income', 'disposable', ('earnings', 'capital', 'taxes', 'cash')),
            ('Spendable cash (after health costs and consumption taxes)', None, ('earnings', 'capital', 'taxes', 'cash', 'health', 'prices'))]
    shares = []
    for lab, k, chs in meas:
        if k is None:
            before = {g: lev[g]['disposable'] - lev[g]['moop'] for g in FIFTHS}
        else:
            before = {g: lev[g][k] for g in FIFTHS}
        after = {g: before[g] + sum(ch[c][g] for c in chs) for g in FIFTHS}
        L.append('| %s | before | ' % lab + ' | '.join(money(before[g]).replace('+', '') for g in FIFTHS) + ' |')
        L.append('| | after | ' + ' | '.join(money(after[g]).replace('+', '') for g in FIFTHS) + ' |')
        L.append('| | change | ' + ' | '.join('%+.1f%%' % (100 * (after[g] / before[g] - 1)) if before[g] > 0 else '—' for g in FIFTHS) + ' |')
        tb, ta = tot(lambda g: before[g]), tot(lambda g: after[g])
        shares.append((lab, {g: 100 * lev[g]['weight'] * before[g] / tb for g in FIFTHS},
                       {g: 100 * lev[g]['weight'] * after[g] / ta for g in FIFTHS}))
    sv = {g: ch['services'][g] for g in FIFTHS}
    L += ['| Noncash benefits and services (new, at cost) | change | ' + ' | '.join(money(sv[g]) for g in FIFTHS) + ' |',
          '| Persons a household | | ' + ' | '.join('%.2f' % lev[g]['persons'] for g in FIFTHS) + ' |', '',
          '"Spendable cash" before is disposable cash less the SPM\'s medical out-of-pocket spending (premiums '
          'included); today\'s consumption taxes are not subtracted, only the plan\'s new ones. Today\'s services in '
          'kind (Medicaid, Medicare, schooling) are not valued, so service-inclusive resources are shown as the change '
          'only.', '',
          '### Shares of the total (%), before and after', '',
          '| Measure | | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- | --- |']
    for lab, b, a in shares:
        L.append('| %s | before | ' % lab + ' | '.join('%.1f' % b[g] for g in FIFTHS) + ' |')
        L.append('| | after | ' + ' | '.join('%.1f' % a[g] for g in FIFTHS) + ' |')
    L += ['', '- **Earnings move little.** The plan\'s largest pay effect is the single plan\'s exchange: employer '
          'premiums that become pay against the employer contribution that comes out of pay. For the fifths, these '
          'nearly offset; for a given worker they do not (see the take-home views).',
          '- **The gains are in cash benefits, health costs and services; the costs are in direct taxes and '
          'contributions.** "Disposable cash" alone counts the new health contribution but not the premiums it '
          'replaces, so it understates the middle; "spendable cash" puts both in.', '']

    # R06
    sub = d['sub']
    L += ['## 2. R06: winners and losers by kind of household', '',
          'Each row\'s fifth amount is spread over the fifth\'s households in proportion to the row\'s base in the '
          'household: measured on the CPS where D3\'s key is measured (pay, capped pay, coverage counts, Social '
          'Security, SNAP, housing assistance, the child benefit\'s own rule); where the key is typed, a stated proxy '
          '(consumption, energy and fuel by expanded income; child care and education by children; leave benefits by '
          'pay; top-end taxes by market income). A household "loses" if its net change is negative; "loses over 2%%" or '
          '"over 3%%" if the loss exceeds that share of its expanded cash income. B3 is read on the 3%% line '
          '(`DEC-2026-12-04-08`).' % (), '',
          '| Kind of household | Scope | Share of households | Average change | Share losing | Losing over 2% of income | Losing over 3% of income |',
          '| --- | --- | --- | --- | --- | --- | --- |']
    for (name, scope), v in sub.items():
        L.append('| %s | %s | %.1f%% | %s | %s | %s | %s |' % (name, scope, v['share'], money(v['avg']), pct(v['lose']), pct(v['lose2']), pct(v['lose3'])))
    L += ['', '### Where it comes from, Q1-Q4 households ($ a year, by channel)', '',
          '| Kind of household | ' + ' | '.join(CH_LABEL[c] for c in CHANNELS) + ' |', '| --- |' + ' --- |' * len(CHANNELS)]
    for (name, scope), v in sub.items():
        if scope == 'Q1-Q4':
            L.append('| %s | ' % name + ' | '.join(money(v['by_ch'][c]) for c in CHANNELS) + ' |')
    rq = d['rural_q']
    L += ['', '### Rural and metro households by fifth (average change)', '',
          '| | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- |',
          '| Rural | ' + ' | '.join(money(rq[('rural', g)]) for g in FIFTHS) + ' |',
          '| Metro | ' + ' | '.join(money(rq[('metro', g)]) for g in FIFTHS) + ' |', '',
          '- **Rural is measured by income mix, not by driving.** Fuel and energy charges are spread by income within a '
          'fifth; the CPS has no fuel spending. Even at twice their fifth\'s average fuel and per-mile charge (part 3 of '
          'the reconciliation: $139-$390 a household a year by fifth), a rural household in the bottom four fifths '
          'would pay at most a few hundred dollars more a year, small against the averages above, but enough to matter '
          'to a low-income household with a long commute.', '']

    # the household-type goals by year
    if d.get('by_year'):
        by = d['by_year']['years']
        L += ['### The household-type goals by year, Q1-Q4 households (FY2030-39)', '',
              'Espen\'s December 11 goals for renters (OUT-04-T2, `DEC-2026-12-11-04`) and rural households (OUT-11-T2, '
              '`-05`) are read on the decade average above and in each year here; B3 is shown beside them. Each row of '
              'the plan is reweighted by its own year path and each loss line is drawn on that year\'s income, the method '
              'of the B3 guard\'s memo (`../memos/R07-R17-stage2-b10-b3-guard-pricing.py`); %d rows added outside Q-G stay '
              'flat. The decade average above spreads the window\'s amounts evenly, so it is not the mean of these years.' % len(d['by_year']['flat']), '',
              '| FY | B3: working-age, no children, losing over 3% | Renters losing over 3% (goal: 5% or fewer) | Rural losing anything | Metro losing anything | Rural no less likely to come out ahead? |',
              '| --- | ---: | ---: | ---: | ---: | --- |']
        for yr in YEARS:
            v = by[yr]
            L.append('| %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %s |' % (
                yr, v['b3'], v['renters_over3'], v['rural_lose'], v['metro_lose'],
                'yes' if v['rural_ahead'] >= v['metro_ahead'] - 1e-9 else 'no (%.1f%% ahead against %.1f%%)' % (v['rural_ahead'], v['metro_ahead'])))
        rmax = max(YEARS, key=lambda yr: by[yr]['renters_over3'])
        miss_r = [yr for yr in YEARS if by[yr]['renters_over3'] > 5.0 + 1e-9]
        miss_u = [yr for yr in YEARS if by[yr]['rural_ahead'] < by[yr]['metro_ahead'] - 1e-9]
        L += ['', '- **Renters (OUT-04-T2):** %s; the highest year is FY%d (%.1f%%). A few tenths of a point may be survey '
                  'noise (part 5).' % ('met in every year' if not miss_r else 'over 5% in FY' + ', FY'.join(str(yr) for yr in miss_r),
                                       rmax, by[rmax]['renters_over3']),
              '- **Rural households (OUT-11-T2):** %s. "Ahead" is a net gain above zero; a household with no change is '
              'neither ahead nor losing.' % ('rural households in Q1-Q4 are at least as likely as metro ones to come out ahead in every year'
                                             if not miss_u else 'rural households are less likely to come out ahead in FY' + ', FY'.join(str(yr) for yr in miss_u)), '']

    # cash flow by year
    y = d['yearly']
    L += ['## 3. Cash flow by year, FY2030-39 ($ a household, nominal)', '',
          'D3\'s own year paths (`incidence-phase-in.csv` profiles; every E row and the minimum wage on their booked '
          'years). The Climate Dividend (E2d) is on the climate account\'s annual shape scaled to the decided CLI-2, '
          '$%.2fT over FY2030-39 (`DEC-2026-12-01-14`; the legacy $1.53T is gone), so years and window agree.' % d['e2d'][1], '',
          '| Year | Q1 | Q2 | Q3 | Q4 | Q5 |', '| --- | --- | --- | --- | --- | --- |']
    for yr in YEARS:
        L.append('| %d | ' % yr + ' | '.join(money(y[yr][g]) for g in FIFTHS) + ' |')
    low = min(YEARS, key=lambda yr: y[yr]['Q4'])
    neg = ['%s in FY%d (%s)' % (g, yr, money(y[yr][g])) for yr in YEARS for g in FIFTHS[:4] if y[yr][g] < 0]
    L += ['', '- The fourth fifth\'s thinnest year is FY%d (%s). %s' % (
              low, money(y[low]['Q4']), ('Every fifth below the top is ahead in every year except ' + ', '.join(neg)
                                         + ': the early-year dip, when contributions start before the benefits '
                                         'they pay for.') if neg else 'Every fifth below the top is ahead in every year.'),
          '- After FY2039 the SS-7.01 fallback keeps rising (%s in FY2040 alone, to a full point of payroll in FY2046), '
          'the VAT is fully in, and the AGI surtax starts; D3\'s window does not see these years. '
          '`revision-results.md` part 4 gives D3 in FY2040 and FY2050 for the booked mix without the fallback.' % (
              '$%.0fB' % d['fb40']), '',
          '## 4. Income shocks: what the plan does in the same year (FY2040, 2026 dollars)', '',
          'Illustrative households whose AGI falls for half a year without work. Coverage under the single plan does not '
          'depend on the job, so nobody loses coverage or moves to a new plan. The charges below are set on the year\'s '
          'own income.', '',
          '| Household | AGI before → after | Health contribution | VAT rebate | Copays | Net, these three |',
          '| --- | --- | --- | --- | --- | --- |']
    for r in d['shocks']:
        dc, dr, dp = r['contrib_a'] - r['contrib_b'], r['rebate_a'] - r['rebate_b'], r['copay_a'] - r['copay_b']
        L.append('| %s | $%s → $%s | %s → %s | %s → %s | %s → %s | %s |' % (
            r['label'], format(r['before'], ','), format(r['after'], ','), money(r['contrib_b']).lstrip('+'),
            money(r['contrib_a']).lstrip('+'), money(r['rebate_b']).lstrip('+'), money(r['rebate_a']).lstrip('+'),
            money(r['copay_b']).lstrip('+'), money(r['copay_a']).lstrip('+'), money(-dc + dr - dp)))
    L += ['', '- **What responds:** the health contribution falls with income (no charge at or below 200% of poverty '
          'since D3, `DEC-2026-12-01-08`), copays '
          'stop below 200%, and the VAT rebate stays whole below G30\'s $60K/$120K line (it comes back for a household '
          'whose income falls into the phase-out). FAM-1 has no earnings test, so the child '
          'benefit holds when pay stops; today\'s child credit loses its refundable part as earnings fall.',
          '- **What it depends on:** the charges are set on the year\'s AGI. If withholding and advance payments track '
          'the year as it happens, the relief comes when the income falls; if they are settled on the return, it comes '
          'the next spring. R17 (the VAT rebate\'s response to current income shocks) is the place to decide that.', '',
          '## 5. Limits', '',
          '- Static and gross: no behaviour, no macro effects, full take-up; D3\'s conventions on incidence (payroll taxes '
          'on workers, corporate 25/75, consumption taxes on consumers).',
          '- Typed keys are spread within a fifth by proxies (part 2); measured keys are the CPS\'s.',
          '- D3\'s measured key for employer premiums that become pay counts everyone with employer coverage, retiree '
          'coverage included, so some of the "earnings" gain shown for retirees is former retiree premiums, not pay.',
          '- Services are valued at cost; public goods (transit, agency capacity, defense) are not counted on either '
          'side.',
          '- Survey data: under-reported benefits and top-coded incomes; the 2029 households stand for FY2030-39\'s.', '']
    return '\n'.join(L)


# The keys of the current-law indirect taxes a full run may change (customs, the highway and alcohol excises): prices,
# which A2 leaves out, as D3's own consumption-tax rows are (C1, C2, C3, CB1 in 'prices')
INDIRECT_KEYS = {'consumption': 'prices', 'gasoline': 'prices', 'alcohol': 'prices'}


def scenario_rows(extra):
    """A full run's rows (JSON from full_run.py) as build() takes them. A row on a split base (the corporate rows in
    SPLIT, or a tax line whose key mixes pay and capital) becomes one row per key part, each on that part's channel, as
    the booked rows are classed (Codex on #697): the workers' 25% is earnings, the owners' 75% capital income, which
    A2 leaves out."""
    out = {}
    for rid, r in extra.items():
        fracs = [tuple(x) for x in r['fracs']]
        path = {int(y): v for y, v in r['path'].items()}
        base = r.get('base') or ''
        split = base in SPLIT or (base.startswith('tax:') and len(fracs) > 1 and any(k in PART_CHANNEL for k, _ in fracs))
        if base.startswith('tax:') and not split:   # a current-law tax line on one key: an indirect tax is a price (Codex on #697)
            r = dict(r, channel=INDIRECT_KEYS.get(fracs[0][0], 'taxes') if len(fracs) == 1 else 'taxes')
        if split:
            for k, c in fracs:
                out['%s|%s' % (rid, k)] = dict(r, parts=[(k, c * sum(path.values()) / 1000)], fracs=[(k, 1.0)],
                                               path={y: v * c for y, v in path.items()}, y2040=r.get('y2040', 0.0) * c,
                                               channel=PART_CHANNEL.get(k, 'taxes'))
        else:
            out[rid] = dict(r, parts=[tuple(x) for x in r['parts']], fracs=fracs, path=path,
                            channel=r.get('channel') or ROW_CHANNEL.get(base, 'taxes' if r.get('rec') else 'cash'))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--hh-out', help='with --scenario-rows: write each household\'s FY2040 cash change here (JSON), for A2')
    ap.add_argument('--scenario-rows', help="a scenario's keyed changes as rows (JSON; the scenario app's full_run.py): "
                                            'print B3 and F2 with them added, as JSON, and write nothing')
    a = ap.parse_args()
    if a.scenario_rows:
        with open(a.scenario_rows) as f:
            extra = json.load(f)
        d = build(scenario_rows(extra))
        if a.hh_out:
            with open(a.hh_out, 'w') as f:
                json.dump({str(k): v for k, v in (d['hh2040'] or {}).items()}, f)
        print(json.dumps(goals(d)))
        return
    md = markdown(build())
    if a.write:
        OUT.write_text(md)
        print('wrote', OUT.relative_to(ROOT))
    else:
        print(md)


if __name__ == '__main__':
    main()
