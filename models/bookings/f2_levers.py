#!/usr/bin/env python3
"""f2_levers.py: prices F2's three sequencing levers (A3), each on its own, as analysis only.

Role: Espen, December 2: "price the three options for A3 before i choose." F2 (DEC-2026-12-01-10) asks that every fifth
below the top be ahead in every year from FY2030; on the booked plan Q4 is behind in FY2030. This script books nothing
and changes no adopted input: each lever is a counterfactual run of the booked case (`mixed`) with the existing
machinery, and the household effect is the D3 rows (scenario Q-G) the lever moves, re-timed.

  1. The health exclusion cap from 2031: the cap (C19b) already starts in FY2031 and is not in the booked plan, so
     there is nothing to delay. Shown as zero, with the evidence.
  2. The carbon fee from 2031: the FY2030 fee (C1, C2 in the budget; C1 and C1P in D3) is removed, with the Climate
     Dividend and transition payments it funds (matched receipts; D3 row E2d). Later years unchanged.
  3. Paid-leave contributions from January 2031 (FAM-3.04 now January 2030): FY2030 none, FY2031 three quarters of the
     year; benefits unchanged. The leave fund's step rule (DEC-2026-11-12-14) then runs on the new reserve.

`--write` writes dossiers/foundations/fair-financing/notes/f2-levers.md.
"""
import inspect
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'models/bookings'), str(ROOT / 'models/tools'),
                str(ROOT / 'models/tools/financing-protection'), str(ROOT / 'models/tools/household')]
NOTE = ROOT / 'dossiers/foundations/fair-financing/notes/f2-levers.md'
Q = ('Q1', 'Q2', 'Q3', 'Q4', 'Q5')
DECADE = range(2030, 2040)
OFFSET = 0.244                       # CX: JCT's income and payroll tax offset on the carbon and border fees
LEAVE_ROWS = ('P1', 'LVc')           # D3's leave contribution and its E-standard correction to the booked path
CARBON_ROWS = ('C1', 'C1P', 'C2', 'CB1', 'E2d', 'E2t')   # the fee and its parts; the dividend and transition share


def budget():
    """{name: {year: row}} for the booked case and each lever, and the leave fund's rows for base and lever 3."""
    import packages as K
    m = K.m
    f, b, old, u = m.load()

    def case(adj=None):
        return {x['year']: x for x in m.build_case('mixed', f, b, old, u, spending_adjustments=adj)['rows']}
    src = inspect.getsource(m.leave_fund).replace(
        "(float(p.get('leave_first_year_share',1)) if y==2030 else 1)", "(0.0 if y==2030 else 0.75 if y==2031 else 1)")
    assert '0.75 if y==2031' in src, 'leave_fund changed: update the patch'
    ns = {}
    exec(src, m.__dict__, ns)
    orig = m.leave_fund
    saved = [dict(r) for r in u.carbon]

    def run(carbon, leave):
        adj = None
        if carbon:
            for r in u.carbon:
                if r['year'] == 2030:
                    # the fee's income and payroll tax offset (CX, 24.4%) goes with the fee: general-fund revenue
                    # comes back, entered as a negative adjustment (Codex on #557)
                    adj = {'lever 2: no FY2030 carbon-fee tax offset': {'annual_bn': {'2030': -OFFSET * (r['c1'] + r['c2'])}}}
                    r['c1'] = r['c2'] = 0.0
        if leave:
            m.leave_fund = ns['leave_fund']
        try:
            return case(adj)
        finally:
            m.leave_fund = orig
            for r, sv in zip(u.carbon, saved):
                r.update(sv)
    out = {'booked': run(False, False)}
    out['L1'] = out['booked']                            # nothing to delay: the cap is not booked and starts in FY2031
    out['L2'] = run(True, False)
    out['L3'] = run(False, True)
    out['L2+L3'] = run(True, True)
    fund3 = ns['leave_fund'](u)['rows']
    fund0 = m.leave_fund(u)['rows']
    return out, fund0, fund3


def households(fund0, fund3):
    """D3 Q-G per fifth, $ a household: {lever: {year: {Q: change}}} for FY2030-39, and the booked totals by year."""
    import packages as K
    D = K.Household().D
    name = next(n for n in D.SCEN if n.startswith('Q-G'))
    opts, drop = D.SCEN[name][0], (D.SCEN[name][1] if len(D.SCEN[name]) > 1 else ())
    rows = [r for r in D.ROWS if r[0] not in drop] + [(o, l, s, a, p, '') for o, (s, a, p, l) in D.OPTIONS.items()
                                                       if o in opts]
    val = {}
    for rid, _, side, amt, parts, _ in rows:
        d = D.dist(parts)
        sign = 1 if side == 'benefit' else -1
        for y in DECADE:
            fr = D.annual_fraction(rid, amt, y) / amt if amt else 0
            val[(rid, y)] = {g: sign * d[g] * fr * 1e12 / (D.HH * 0.2) for g in Q}
    tot = {y: {g: sum(v[g] for (r, yy), v in val.items() if yy == y) for g in Q} for y in DECADE}
    zero = {y: {g: 0.0 for g in Q} for y in DECADE}
    l2 = {y: {g: (-sum(val[(r, y)][g] for r in CARBON_ROWS if (r, y) in val) if y == 2030 else 0.0) for g in Q}
          for y in DECADE}
    r0 = {r['year']: r['receipts'] for r in fund0}
    r3 = {r['year']: r['receipts'] for r in fund3}
    l3 = {y: {g: sum(val[(r, y)][g] for r in LEAVE_ROWS) * (r3[y] / r0[y] - 1) for g in Q} for y in DECADE}
    return {'L1': zero, 'L2': l2, 'L3': l3}, tot


def b3(fund0, fund3):
    """B3's metric (household_distribution.py, Q-G, the FY2030-39 average against FY2034-35 income) re-run with the
    lever's rows re-timed: {lever: (% losing more than 2%, % losing)}."""
    import household_distribution as HD
    r0 = {r['year']: r['receipts'] for r in fund0}
    r3 = {r['year']: r['receipts'] for r in fund3}
    weight = {'L2': {r: {y: (0.0 if y == 2030 else 1.0) for y in DECADE} for r in CARBON_ROWS},
              'L3': {r: {y: r3[y] / r0[y] for y in DECADE} for r in LEAVE_ROWS}}
    weight['L2+L3'] = dict(weight['L2'], **weight['L3'])
    orig = HD.setup
    out = {}
    for k in ('booked', 'L2', 'L3', 'L2+L3'):
        def setup(k=k):
            D, opts, drop, rows, *rest = orig()
            amt = {r[0]: r[3] for r in D.ROWS}
            amt.update({o: v[1] for o, v in D.OPTIONS.items()})
            for rid, wy in weight.get(k, {}).items():
                fr = {y: D.annual_fraction(rid, amt[rid], y) for y in DECADE}
                ratio = sum(fr[y] * wy[y] for y in DECADE) / sum(fr.values())
                rows[rid] = dict(rows[rid], parts=[(key, tn * ratio) for key, tn in rows[rid]['parts']])
            return (D, opts, drop, rows, *rest)
        HD.setup = setup
        try:
            v = HD.build()['sub'][(HD.B3_GROUP, 'Q1-Q4')]
        finally:
            HD.setup = orig
        out[k] = (v['lose2'], v['lose'])
    out['L1'] = out['booked']
    return out


def combine(*ds):
    return {y: {g: sum(d[y][g] for d in ds) for g in Q} for y in DECADE}


def compute():
    cases, fund0, fund3 = budget()
    hh, tot = households(fund0, fund3)
    hh['L2+L3'] = combine(hh['L2'], hh['L3'])
    return cases, fund0, fund3, hh, tot, b3(fund0, fund3)


def ceiling_year(fund):
    return next(r['year'] for r in fund if r['rate'] >= 1.1 - 1e-9)


def note(cases, fund0, fund3, hh, tot, b3s):
    B = cases['booked']
    names = {'L1': '1. Exclusion cap from 2031', 'L2': '2. Carbon fee from 2031', 'L3': '3. Leave contributions from January 2031',
             'L2+L3': 'Levers 2 and 3 together'}
    dy = list(range(2029, 2036))

    def dd(c, y):
        return c[y]['deficit_bn'] - B[y]['deficit_bn']

    def debt(c, y):
        return 100 * c[y]['debt_bn'] / c[y]['gdp_bn']

    def after(k, y, g):
        return tot[y][g] + hh[k][y][g]

    def f2(k):
        return all(after(k, y, g) > 0 for y in DECADE for g in Q[:4])

    def low(k):
        return min((after(k, y, g), y, g) for y in range(2032, 2040) for g in Q[:4])

    def avg(k, g):
        return sum(tot[y][g] + hh[k][y][g] for y in DECADE) / 10

    q4 = {k: hh[k][2030]['Q4'] for k in names}
    L = []
    w = L.append
    w('# F2\'s three levers, priced (A3)')
    w('')
    w('Role: prices the three sequencing levers for F2 (`DEC-2026-12-01-10`) so Espen can choose (Espen, December 2: '
      '"price the three options for A3 before i choose."). Status: analysis only. Nothing is booked and no adopted input '
      'changes. Generated by `models/bookings/f2_levers.py --write` from the booked case (`mixed`) and D3 scenario Q-G.')
    w('')
    w('**F2** asks that every fifth below the top be ahead in every year from FY2030. On the booked plan Q4 is behind '
      'in FY2030 (%s a household), because contributions start before the benefits they pay for.' % money(tot[2030]['Q4']))
    w('')
    w('## Results to paste')
    w('')
    w('| Lever | Overall deficit, FY2029-35 cumulative | Debt, % of GDP, FY2040 / FY2056 | Q4 in FY2030 | F2 met (every year FY2030-39)? |')
    w('| --- | --- | --- | --- | --- |')
    w('| Booked plan | (base) | %.1f / %.1f | %s | no |' % (debt(B, 2040), debt(B, 2056), money(tot[2030]['Q4'])))
    for k in names:
        c = cases[k]
        w('| %s | %s | %.1f / %.1f | %s | %s |' % (names[k], bn(sum(dd(c, y) for y in dy)), debt(c, 2040), debt(c, 2056),
                                                    money(after(k, 2030, 'Q4')), 'yes' if f2(k) else 'no'))
    w('')
    w('- No single lever meets F2. Lever 3 comes closest (Q4 at %s in FY2030); levers 2 and 3 together meet it.'
      % money(after('L3', 2030, 'Q4')))
    w('- Lever 1 has nothing to delay: the exclusion cap (C19b) already starts in FY2031 and is not in the booked plan.')
    w('- Per dollar of Q4\'s FY2030 gap closed, lever 2 is cheapest for the budget: %s of deficit in FY2030 (the fee\'s '
      'receipts and the dividend and transition payments they fund move together, so only the fee\'s income and payroll '
      'tax offset, CX, changes the deficit). It closes %s; Q1 gives up its FY2030 dividend and transition help net of '
      'the fee (%s). Lever 3 closes the most (%s) at %s of FY2030 deficit, about $%.1fB for each $100 a Q4 household '
      'gains.' % (bn(dd(cases['L2'], 2030)), money(q4['L2']), money(hh['L2'][2030]['Q1']), money(q4['L3']),
                  bn(dd(cases['L3'], 2030)), dd(cases['L3'], 2030) * 100 / q4['L3']))
    w('')
    w('## The whole federal budget')
    w('')
    w('The overall deficit\'s change from the booked plan, $B nominal, interest included (+ = a larger deficit), and public '
      'debt as a share of GDP:')
    w('')
    w('| Lever | ' + ' | '.join('FY%d' % y for y in dy) + ' | FY2029-35 | Debt FY2040 | Debt FY2056 |')
    w('| --- |' + ' --- |' * (len(dy) + 3))
    w('| Booked plan, deficit $B | ' + ' | '.join('%.1f' % B[y]['deficit_bn'] for y in dy) + ' | %.1f | %.1f%% | %.1f%% |'
      % (sum(B[y]['deficit_bn'] for y in dy), debt(B, 2040), debt(B, 2056)))
    for k in names:
        c = cases[k]
        w('| %s | ' % names[k] + ' | '.join(bn(dd(c, y)) for y in dy) + ' | %s | %.2f%% | %.2f%% |'
          % (bn(sum(dd(c, y) for y in dy)), debt(c, 2040), debt(c, 2056)))
    w('')
    w('The general fund (the agenda\'s general-fund margin, $B; + = room, − = short; a margin, not a surplus):')
    w('')
    w('| Lever | ' + ' | '.join('FY%d' % y for y in DECADE) + ' |')
    w('| --- |' + ' --- |' * 10)
    for k in ('booked', 'L2', 'L3', 'L2+L3'):
        c = cases[k]
        w('| %s | ' % ('Booked plan' if k == 'booked' else names[k]) +
          ' | '.join('%.1f' % -c[y]['agenda_gf_primary_bn'] for y in DECADE) + ' |')
    w('')
    w('Lever 1 is the booked plan in every line. Lever 2 moves it only through the fee\'s income and payroll tax '
      'offset (CX) in FY2030: the fee\'s receipts are matched to the dividend and transition payments they fund, and '
      'both move with the fee. Lever 3 moves the general fund only '
      'through the contribution\'s income-tax offset.')
    w('')
    w('## The leave fund under lever 3')
    w('')
    w('| FY | Rate, booked | Rate, lever 3 | Contributions, booked | Contributions, lever 3 | Benefits and administration | Reserve less loan, booked | Reserve less loan, lever 3 |')
    w('| --- | --- | --- | --- | --- | --- | --- | --- |')
    for a, c in zip(fund0[:10], fund3[:10]):
        w('| %d | %.2f%% | %.2f%% | %.1f | %.1f | %.1f | %.1f | %.1f |' % (
            a['year'], a['rate'], c['rate'], a['receipts'], c['receipts'], a['benefits'] + a['administration'],
            a['reserve'] - a['loan'], c['reserve'] - c['loan']))
    w('')
    w('- With no contributions in FY2030 the fund borrows its start-up administration (%s at the end of FY2030) and '
      'repays it in FY2031.' % bn(fund3[0]['reserve'] - fund3[0]['loan']))
    w('- The step rule reacts to the thinner reserve: the rate steps up in 2031 rather than 2032 and reaches the 1.10%% '
      'ceiling in %d (booked: %d). Contributions are higher in FY2032-35, so the deficit is lower in those years.'
      % (ceiling_year(fund3), ceiling_year(fund0)))
    w('')
    w('## Households')
    w('')
    w('F2, each fifth below the top, $ a household (D3, Q-G; the booked plan\'s rows re-timed):')
    w('')
    w('| Lever | FY2030 Q1 | Q2 | Q3 | Q4 | FY2031 Q1 | Q2 | Q3 | Q4 | Lowest Q1-Q4, FY2032-39 | F2 (FY2030-39) |')
    w('| --- |' + ' --- |' * 10)
    lb = min((tot[y][g], y, g) for y in range(2032, 2040) for g in Q[:4])
    w('| Booked plan | ' + ' | '.join(money(tot[y][g]) for y in (2030, 2031) for g in Q[:4]) +
      ' | %s (%s FY%d) | not met |' % (money(lb[0]), lb[2], lb[1]))
    for k in names:
        lo = low(k)
        w('| %s | ' % names[k] + ' | '.join(money(after(k, y, g)) for y in (2030, 2031) for g in Q[:4]) +
          ' | %s (%s FY%d) | %s |' % (money(lo[0]), lo[2], lo[1], 'met' if f2(k) else 'not met'))
    w('')
    w('D3, FY2030-39 average, $ a household a year:')
    w('')
    w('| Lever | Q1 | Q2 | Q3 | Q4 | Q5 |')
    w('| --- | --- | --- | --- | --- | --- |')
    w('| Booked plan | ' + ' | '.join(money(avg('L1', g)) for g in Q) + ' |')
    for k in names:
        w('| %s | ' % names[k] + ' | '.join(money(avg(k, g)) for g in Q) + ' |')
    w('')
    w('B3 (`DEC-2026-12-01-06`): working-age households without children in Q1-Q4 losing more than 2%% of income '
      '(FY2030-39 average against FY2034-35 income; goal: no more than 10%%), re-run with each lever\'s rows re-timed: '
      'booked %.1f%%; %s.' % (b3s['booked'][0], '; '.join('%s %.1f%%' % (names[k], b3s[k][0]) for k in names)))
    w('')
    w('- **A2** (FY2040): unchanged by every lever (the leave rate is at its 1.10% ceiling in FY2040 either way).')
    w('')
    w('## Interactions and feasibility')
    w('')
    w('- **Lever 1.** No interaction with C2 or D3: nothing changes. Feasibility: nothing to legislate; the cap is an '
      'unbooked option (C19b), from FY2031 if ever booked.')
    w('- **Lever 2.** The Climate Dividend and transition payments start with the fee, so the FY2030 dividend (CLI-2) '
      'goes too; net of the fee, Q1 loses a little in FY2030 and Q2-Q4 gain. Feasibility: a one-year change to the fee\'s start date in REV-C1A (D7); '
      'the price steps from 2031 are unchanged here.')
    w('- **Lever 3.** It interacts only with the leave fund\'s own rule (above). Feasibility: a date change in FAM-3.04; '
      'a January 2031 start lines contributions up with the first benefits and gives employers a year more to set up '
      'withholding.')
    w('')
    w('Method: lever 2 zeroes the carbon model\'s FY2030 fee receipts in the budget (`u.carbon`), the fee\'s FY2030 tax '
      'offset (CX: 24.4%% of the fee, as a general-fund adjustment) and D3 rows %s in FY2030. The budget\'s process-emissions line (C1P, matched to its uses) is left as booked; being matched, it '
      'moves no deficit either way. Lever 3 replaces the leave fund\'s first-year share (FY2030 none, FY2031 0.75) and scales D3 rows %s by '
      'the fund\'s contributions each year. The household figures are static and on the survey households, as in '
      '[household-distribution.md](household-distribution.md).' % ('/'.join(CARBON_ROWS), '/'.join(LEAVE_ROWS)))
    return '\n'.join(L) + '\n'


def money(x):
    return ('+$%s' if x >= 0 else '−$%s') % format(abs(round(x)), ',')


def bn(x):
    if abs(x) < 0.05:
        return '$0.0B'
    return ('+$%.1fB' if x > 0 else '−$%.1fB') % abs(x)


if __name__ == '__main__':
    text = note(*compute())
    if '--write' in sys.argv:
        NOTE.write_text(text)
    else:
        print(text)
