#!/usr/bin/env python3
"""take_home_views.py: the FY2040 take-home test read more ways (strategic review R05/R06; the Gemini outside review of
November 30, 2026, findings 1 and 2).

Role: checks the outside review's two take-home findings against the repository and reports what they ask for, on the
same units and engine as the booked test (`fiscal_revision.TakeHome`, health's test with G24 B and G30 counted):
  1. the VAT scaling: whether the test grows the VAT 1.70 times and incomes 1.41 times (part 1);
  2. Q1-Q4 alongside all workers, by fifth, poverty band and current coverage (part 2), with companion views (part 3):
     the employer side under the plan's own rows (employer premiums that become pay, less the employer health
     contribution charged on the unit's pay, after tax; the worker transition credit), a pessimistic half pass-through
     of employers' savings, the decided child benefit (FAM-1) net of today's child credit, and the outside review's own
     pass-through view for comparison.
Status: analysis, tier 2. Books nothing, changes no adopted input. Every figure is FY2040 in 2026 dollars on the CPS
ASEC 2026 tax units aged to 2029 and grown to FY2040 with GDP per household (projected survey microdata, not
administrative records); the 2029 survey weights stand for FY2040's workers.

Writes `dossiers/foundations/fair-financing/notes/take-home-views.md` with `--write`; `test_take_home_views.py`
checks it. Run after the common rebuild:  python3 models/bookings/take_home_views.py [--write]
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import fiscal_revision as FR  # noqa: E402

OUT = ROOT / 'dossiers/foundations/fair-financing/notes/take-home-views.md'
FIFTHS = ('Q1', 'Q2', 'Q3', 'Q4', 'Q5')
BANDS = ('Below 138% of poverty', '138-200%', '200-250%', '250-400%', '400% to $100K/$200K of AGI',
         'Above $100K/$200K')
KINDS = (('job', 'Employer coverage'), ('own', 'Individual market'), ('medicaid', 'Medicaid or CHIP'),
         ('medicare', 'Medicare'), ('uninsured', 'Uninsured'))
# The plan's employer-side rows (health_financing's package E, as unified_package builds it): label prefix -> part
EMPLOYER_ROWS = {'Employer premiums that become pay': 'cov', 'Employer health contribution': 'emp',
                 'Phase-in for employers with no coverage in 2028: contribution not yet charged': 'phase',
                 'Worker transition credit': 'credit'}
SS_RATE, SS_BASE_2026 = 0.062, 184_500      # the worker's Social Security tax and its 2026 wage base (SSA, Oct. 2025)
HALF = 0.5                                   # the pessimistic pass-through (health_financing.savings_kept_check)
# The outside review's pass-through view (build_take_home_explorer.py): KFF 2026 employer spending per covered worker,
# single $8,132 and family $20,832, grown with real health costs, half of it as pay after tax at 7.65%.
KFF_EMPLOYER = {'single': 8132.0, 'family': 20832.0}


def band(r):
    x = r['pov']
    if x < 1.38:
        return BANDS[0]
    if x < 2.0:
        return BANDS[1]
    if x < 2.5:
        return BANDS[2]
    if x < 4.0:
        return BANDS[3]
    return BANDS[4] if r['agi'] <= FR.SUR_THRESH[r['fs']] else BANDS[5]


def employer_side(th):
    """Per tax unit (id), FY2040, 2026 dollars before tax: the plan's employer rows spread as
    health_financing.row_amounts spreads them (each fifth's amount, on the row's key, in proportion to the row's base),
    here over tax units by the same base measured on the unit, so each row's units add back to its total."""
    import health_financing as HF
    import provisions as P
    ctx, HC = th.hctx, th.HC
    o = HC.unified_package(ctx, th.case, HC.unified_spec(R=FR.FP.R_BOOKED, S=5.0 + th.fold, hi=2.5, form='linear'))
    K, X = ctx['K'], HF.keys()[4]
    L, scale = X['B']['law'], ctx['hh'] / X['n29']
    unit_base = {'employer_cov': lambda u: u['n_employer_cov'], 'wages_band': lambda u: HF._band_unit(u, L)}
    out, totals = {}, {}
    for label, bn, key in o['rows']:
        part = next((v for k, v in EMPLOYER_ROWS.items() if label.startswith(k)), None)
        if part is None:
            continue
        totals[part] = totals.get(part, 0.0) + bn
        f_u = unit_base.get(key) or (lambda u, k=key: P.RULES[k](u, L))
        sh, _ = K[key]
        vals = {u['tid']: f_u(u) for u in th.units}
        rate = {}
        for q in range(1, 6):
            tot = sum(u['weight'] * vals[u['tid']] for u in th.units if th.g5.get(u['hh'], 3) == q)
            rate[q] = bn * 1e9 * sh[q - 1] / 100 / (tot * scale) if tot > 0 else 0.0
        for u in th.units:
            v = rate[th.g5.get(u['hh'], 3)] * vals[u['tid']] / ctx['price_2040']
            if v:
                d = out.setdefault(u['tid'], {})
                d[part] = d.get(part, 0.0) + v
    return out, totals, o


def after_tax(r, d, HC):
    """What a worker unit keeps (2026 dollars) when its employer's net saving d (premiums that become pay less the
    contribution, before tax) moves its pay: d buys d / (1 + 6.2%) of pay below the wage base, since the employer pays
    its own Social Security tax on the new pay (the employer's HI is folded into its contribution under the plan); then
    the unit's income tax at the margin (2026 brackets), its own 6.2% below the wage base, the change in its health
    contribution, its G30 rebate and its top-end sources, all recomputed on the new income. State income taxes are left
    out. A negative d (the contribution above former premiums) is pay that does not rise, and works the same way."""
    if not d:
        return 0.0
    u, fs = r['u'], r['fs']
    std = HC.STD['joint' if fs == 'joint' else 'single']
    earners = sum(1 for x in (u['wage_h'] + max(u['se_h'], 0), u['wage_s'] + max(u['se_s'], 0)) if x > 0) or 1
    ss = SS_RATE if HC.earn_unit(u) * FR_IGROW[0] / earners < SS_BASE_2026 else 0.0
    pay = d / (1 + ss)
    agi_plan = r['agi'] + r['prem']
    m = HC._marginal(max(agi_plan - std, 0.0), fs)
    dc = HC.contribution(agi_plan + pay, fs, r['o'], r['persons']) - HC.contribution(agi_plan, fs, r['o'], r['persons'])
    dreb = r['reb_adult'] * r['adults'] * (FR.rebate_factor(r['agi'] + pay, fs) - FR.rebate_factor(r['agi'], fs))
    dtop = r['top_k'] * (max(0.0, r['agi'] + pay - FR.SUR_THRESH[fs]) - max(0.0, r['agi'] - FR.SUR_THRESH[fs]))
    cp = lambda a: 0.0 if (a < HC.fpl200(r['persons']) or r['kind'] == 'medicaid') else HC.COPAY_2040 * r['persons']  # noqa: E731
    dcp = cp(r['agi'] + pay) - cp(r['agi'])      # copays switch on and off at 200% of poverty, as in visible()
    return pay * (1 - m - ss) - dc + dreb - dtop - dcp


FR_IGROW = [1.0]


def child_benefit(u, law, cpi):
    """FAM-1 (the American Family Act's credit, `rules.afa_child_benefit`) less today's child and other-dependent
    credits, at 2029 law and incomes, in 2026 dollars (both are price-indexed). Negative where the other-dependent
    credit's end outweighs the gain."""
    from rules import afa_child_benefit
    return afa_child_benefit(u, law) / cpi


def gemini_pass_through(r, HC):
    u = r['u']
    if r['kind'] != 'job':
        return 0.0
    gross = (KFF_EMPLOYER['single'] if u['n_employer_cov'] == 1 else KFF_EMPLOYER['family']) * HC.REAL_HEALTH_2040
    m = HC._marginal(max(r['agi'] - HC.STD['joint' if r['fs'] == 'joint' else 'single'], 0.0), r['fs'])
    return 0.5 * gross * max(0.0, 1.0 - m - 0.0765)


def build():
    import health_financing as HF
    from budget import baseline
    from params import econ
    mat = FR.Mature()
    th = FR.TakeHome(mat)
    HC, price = th.HC, th.hctx['price_2040']
    FR_IGROW[0] = th.igrow
    bkp = FR.booking()
    top = sum(bkp[k][2040] for k in FR.BOOKED_MIX)
    R, vat = FR.FP.R_BOOKED, FR.VAT_RATE
    _, hh2040, _, _, X = HF.keys()
    import packages as K
    gdp = K.Context().gdp

    # ---- part 1: the VAT scaling, and the counts corrected in TakeHome
    per_point, excess_total = dict(th.per_point), th.excess_total
    old_vat, old_top = hh2040 / mat.hh.D.HH, X['n29'] / hh2040
    scaling = dict(gdp_2026_2040=gdp[2040] / gdp[2026], gdp_2029_2040=gdp[2040] / gdp[2029], gdp_per_hh=X['grow'],
                   hh_growth=hh2040 / X['n29'], hh_mid=mat.hh.D.HH, hh2040=hh2040, n29=X['n29'], price=price,
                   vat_factor=1 / old_vat, top_factor=old_top)
    variants = {}
    # undo either correction: the VAT a household times hh2040/HH, the top-end base times n29/hh2040
    for lab, fv, ft in (('before', old_vat, old_top), ('vat_only', 1.0, old_top), ('top_only', old_vat, 1.0),
                        ('corrected', 1.0, 1.0), ('outside_rescale', old_vat * 1.41 / 1.70, old_top)):
        th.per_point = {g: v * fv for g, v in per_point.items()}
        th.excess_total = excess_total * ft
        variants[lab] = th.run(R, vat, top)
    th.per_point, th.excess_total = per_point, excess_total
    variants['no_g24b'] = th.run(R)

    # ---- parts 2-3: every worker unit, each view
    emp, emp_totals, _ = employer_side(th)
    B = baseline(2029)
    cpi = econ('cpiu', 2029) / econ('cpiu', 2026)
    rows = []
    for r in th.units_detail(R, vat, top):
        u = r['u']
        base = r['today'] - r['plan'] - r['extra']             # + = ahead, the booked test
        e = emp.get(u['tid'], {})
        d_pay = e.get('cov', 0.0) + e.get('emp', 0.0) + e.get('phase', 0.0)
        credit = e.get('credit', 0.0)
        full = after_tax(r, d_pay, HC)
        half = after_tax(r, d_pay * (HALF if d_pay > 0 else 1.0), HC)
        kids = child_benefit(u, B['law'], cpi)
        rows.append(dict(w=r['w'], q=r['q'], band=band(r), kind=r['kind'], pov=r['pov'],
                         kids=u['n_dep_u6'] + u['n_dep_6_16'] + u['n_dep_17'] > 0,
                         views={'booked': base, 'employer': base + full + credit, 'employer_half': base + half + credit,
                                'employer_kids': base + full + credit + kids,
                                'outside': base + gemini_pass_through(r, HC)},
                         parts=dict(vat=r['vat'], rebate=r['rebate'], top=r['top'], health=r['today'] - r['plan'],
                                    pay=d_pay, pay_after_tax=full, credit=credit, kids=kids)))
    return dict(scaling=scaling, variants=variants, rows=rows, emp_totals=emp_totals, R=R, vat=vat, top=top)


VIEWS = (('booked', 'Booked test'), ('employer', '+ employer side (plan rule)'),
         ('employer_half', '+ employer side, half of savings passed'), ('employer_kids', '+ employer side + FAM-1'),
         ('outside', "Outside review's 50% gross pass-through"))


def groups(rows):
    g = [('All workers', lambda x: True), ('**Q1-Q4**', lambda x: x['q'] != 'Q5')]
    g += [(q, lambda x, q=q: x['q'] == q) for q in FIFTHS]
    g += [('Below 200% of poverty', lambda x: x['pov'] < 2)]
    return g


def tally(rows, sel, view):
    n = ahead = gain = 0.0
    for x in rows:
        if sel(x):
            n += x['w']
            ahead += x['w'] * (x['views'][view] >= 0)
            gain += x['w'] * x['views'][view]
    return n, (100 * ahead / n if n else None), (gain / n if n else None)


def f1(v):
    return '—' if v is None else '%.1f' % v


def dollars(v):
    return '—' if v is None else ('+$%s' % format(round(v), ',') if v >= 0 else '−$%s' % format(round(-v), ','))


def markdown(d):
    s, v, rows = d['scaling'], d['variants'], d['rows']
    total = sum(x['w'] for x in rows)
    L = ['# The take-home test, read more ways (R05/R06 and the Gemini outside review)', '',
         'Generated by `models/bookings/take_home_views.py --write` after the common rebuild. Role: the check of the '
         '[Gemini outside review](outside-review-gemini-2026-11-30/README.md)\'s take-home findings 1 and 2, and the '
         'views they ask for. Status: analysis, not adopted; it books nothing and changes no input. Fiscal context first: '
         'the plan as booked still runs an overall federal deficit (about $2.21T, 4.09% of GDP, in FY2040) and public '
         'debt of 114.5% of GDP that year ([whole federal budget](whole-federal-budget.md)); nothing here changes that.', '',
         '**Data.** FY2040, 2026 dollars, worker tax units (anyone with pay or self-employment income, less retirees on '
         'Medicare with no pay) of the CPS ASEC 2026, aged to 2029 and grown to FY2040 with GDP per household: projected '
         'survey microdata, not tax records. The 2029 weights stand for FY2040\'s workers; nobody is re-ranked or moved '
         'between coverage types. Fifths are D3\'s (households by size-adjusted expanded cash income). "Ahead" means the '
         'view\'s costs fall or stay level; a unit exactly level counts as ahead, as in the booked test.', '',
         '## 1. Finding 1, the VAT scaling: not a bias; two smaller count errors fixed', '',
         'The step 9 red-team (revision-results.md part 5) and the outside review read the test as growing the VAT '
         '%.2f times and incomes %.2f times, so that the VAT reads about 20%% high. The two numbers start in different '
         'years:' % (s['gdp_2026_2040'], s['gdp_per_hh']), '',
         '- **%.2f** is nominal GDP from 2026 to 2040. The VAT a point is FY2040\'s, in FY2040 dollars, and the test '
         'divides it by FY2040\'s price level (%.3f of 2026\'s), so the inflation in it comes back out.' % (
             s['gdp_2026_2040'], s['price']),
         '- **%.2f** is nominal GDP per household from **2029** to 2040, applied to incomes already aged to 2029 '
         'dollars, then divided by the same price level. From 2029, GDP itself grows %.3f times; the difference is '
         'household growth (%.3f).' % (s['gdp_per_hh'], s['gdp_2029_2040'], s['hh_growth']),
         '- So both sides are FY2040 amounts at 2026 prices, grown with the same GDP path. Scaling the VAT by 1.41/1.70 '
         '(the outside review\'s fix) would cut it by about 17% and is not a correction.', '',
         'Two smaller errors were real, and `fiscal_revision.TakeHome` now fixes them (this PR):', '',
         '- The VAT a household was FY2040\'s VAT over the FY2034-35 household count (%.1fM), not FY2040\'s (%.1fM): '
         '%.1f%% high (the milestone review\'s N-6).' % (s['hh_mid'] / 1e6, s['hh2040'] / 1e6, 100 * (1 / s['vat_factor'] - 1)),
         '- The deduction limits, AGI surtax and outside fix ($%.1fB) were spread over the 2029 survey weights (%.1fM '
         'households) as if they were FY2040\'s: %.1f%% high.' % (d['top'], s['n29'] / 1e6, 100 * (s['hh2040'] / s['n29'] - 1)), '',
         '| FY2040, R %.2f%%, VAT %.2f%% with G30\'s rebate, top-end $%.1fB | All workers ahead | Below 200%% of poverty |' % (
             d['R'], d['vat'], d['top']),
         '| --- | --- | --- |',
         '| Before G24 B (no VAT, no top-end sources) | %s%% | %s%% |' % (f1(v['no_g24b']['workers']), f1(v['no_g24b']['below_200fpl'])),
         '| As reported until now (both counts off) | %s%% | %s%% |' % (f1(v['before']['workers']), f1(v['before']['below_200fpl'])),
         '| VAT count fixed only | %s%% | %s%% |' % (f1(v['vat_only']['workers']), f1(v['vat_only']['below_200fpl'])),
         '| Top-end count fixed only | %s%% | %s%% |' % (f1(v['top_only']['workers']), f1(v['top_only']['below_200fpl'])),
         '| **Both fixed (the test now)** | **%s%%** | **%s%%** |' % (f1(v['corrected']['workers']), f1(v['corrected']['below_200fpl'])),
         '| The outside review\'s 1.41/1.70 rescaling, for comparison | %s%% | %s%% |' % (
             f1(v['outside_rescale']['workers']), f1(v['outside_rescale']['below_200fpl'])), '',
         'The settlement\'s line that "the method reads a VAT about 2 points low" was the same misreading; the method '
         'read it a little high. The 85-90%% target (`DEC-2026-11-15-10`) remains far off: %s%% of workers.' % (
             f1(v['corrected']['workers'])), '']

    # part 2
    L += ['## 2. Finding 2: Q1-Q4 alongside all workers, and five views', '',
          'Each column adds to the booked test; the share ahead, then the average change a worker unit a year (+ = '
          'better off, 2026 dollars). What each view adds:', '',
          '- **Booked test:** visible health costs (premium share, out-of-pocket on covered care, the worker\'s HI and '
          '0.9%%; under the plan the contribution at R %.2f%%, copays, the tax on the pay that used to go to premiums) '
          'plus the VAT less its rebate and the top-end sources.' % d['R'],
          '- **+ employer side (plan rule):** the plan\'s own rows for what employers stop and start paying, spread as '
          'the health package spreads them: employer premiums that become pay ($%.0fB), less the employer health '
          'contribution charged on pay between the low-pay line and the wage base ($%.0fB), the phase-in for '
          'employers with no 2028 coverage ($%.0fB), after the unit\'s income tax, Social Security tax and health '
          'contribution on the change; plus the worker transition credit ($%.0fB), refundable, for workers with no '
          'employer, individual or Medicare coverage in 2028. The design requires employers to pass savings into pay '
          'and holds pay rates where the contribution is larger, so the difference comes out of later raises '
          '(`health_financing.employer_split`).' % (
              d['emp_totals'].get('cov', 0), -d['emp_totals'].get('emp', 0), d['emp_totals'].get('phase', 0),
              d['emp_totals'].get('credit', 0)),
          '- **Half of savings passed:** the same, with only half of each employer\'s net saving reaching pay (the '
          'pessimistic case `savings_kept_check` tests); where the contribution is larger, workers bear all of it.',
          '- **+ FAM-1:** the decided child benefit (`DEC-2026-11-12-06`) less today\'s child and other-dependent '
          'credits, at 2029 law and incomes in 2026 dollars.',
          '- **The outside review\'s view:** half of KFF\'s gross employer premium as pay after tax, with no employer '
          'contribution. It counts the premium employers stop paying but not the contribution they start paying, '
          'which takes back %.0f%% of it in aggregate, so it overstates the gain; shown only to compare.' % (
              -100 * d['emp_totals'].get('emp', 0) / d['emp_totals']['cov']), '']
    hdr = '| Group | Share of workers | ' + ' | '.join(lab for _, lab in VIEWS) + ' |'
    L += ['### Share ahead (%)', '', hdr, '| --- | --- |' + ' --- |' * len(VIEWS)]
    for lab, sel in groups(rows):
        n = tally(rows, sel, 'booked')[0]
        L.append('| %s | %.1f%% | ' % (lab, 100 * n / total) + ' | '.join(f1(tally(rows, sel, k)[1]) for k, _ in VIEWS) + ' |')
    L += ['', '### Average change a worker unit a year (2026 dollars, + = better off)', '', hdr.replace(
        '| Share of workers ', '| Share of workers '), '| --- | --- |' + ' --- |' * len(VIEWS)]
    for lab, sel in groups(rows):
        n = tally(rows, sel, 'booked')[0]
        L.append('| %s | %.1f%% | ' % (lab, 100 * n / total) + ' | '.join(dollars(tally(rows, sel, k)[2]) for k, _ in VIEWS) + ' |')
    L.append('')

    # part 3: poverty bands and coverage
    keys3 = ('booked', 'employer', 'employer_kids')
    L += ['## 3. By poverty band and current coverage (share ahead, %; average change)', '',
          '| Group | Share of workers | Booked | + employer side | + employer side + FAM-1 | Average, booked | '
          'Average, + employer + FAM-1 |', '| --- | --- | --- | --- | --- | --- | --- |']
    sels = [(b, lambda x, b=b: x['band'] == b) for b in BANDS] + [(lab, lambda x, k=k: x['kind'] == k) for k, lab in KINDS]
    sels += [('With children', lambda x: x['kids']), ('Without children', lambda x: not x['kids'])]
    for lab, sel in sels:
        n = tally(rows, sel, 'booked')[0]
        L.append('| %s | %.1f%% | ' % (lab, 100 * n / total) + ' | '.join(f1(tally(rows, sel, k)[1]) for k in keys3)
                 + ' | %s | %s |' % (dollars(tally(rows, sel, 'booked')[2]), dollars(tally(rows, sel, 'employer_kids')[2])))
    L += ['', '### Workers on Medicaid or CHIP today, by poverty band (the outside review\'s 200-250% cliff)', '',
          '| Band | Share of Medicaid workers | Booked | + employer side | + employer side + FAM-1 |',
          '| --- | --- | --- | --- | --- |']
    med = [x for x in rows if x['kind'] == 'medicaid']
    mt = sum(x['w'] for x in med)
    for b in BANDS:
        sel = (lambda x, b=b: x['band'] == b)
        n = tally(med, sel, 'booked')[0]
        L.append('| %s | %.1f%% | ' % (b, 100 * n / mt) + ' | '.join(f1(tally(med, sel, k)[1]) for k in keys3) + ' |')
    L.append('| **All Medicaid workers** | 100%% | %s |' % ' | '.join(f1(tally(med, lambda x: True, k)[1]) for k in keys3))
    L.append('')
    L += ['## 4. What this does and does not show', '',
          '- **Q1-Q4 is the fairer headline for D3\'s question.** The top fifth is meant to pay more; folding it into '
          '"all workers" pulls the share down. Both are reported; neither is a substitute for the 85-90% target, which '
          'Espen set on all workers.',
          '- **The employer side is the largest missing piece, and it cuts both ways.** Workers whose employers pay '
          'large premiums today gain when those premiums become pay; workers with little or no employer coverage '
          'face a contribution on their pay that their employers did not pay before, met for lower earners by the '
          'transition credit. The outside review\'s 50% gross view leaves the contribution out and should not be '
          'used.',
          '- **Working assumptions (labelled):** the employer rows are the health package\'s FY2040 amounts spread '
          'within each fifth by the row\'s base on the unit (premiums by covered people, the contribution by band '
          'pay), not each employer\'s actual plan; the employer\'s own 6.2% on new pay comes out of the saving it '
          'passes; the worker\'s marginal income tax on 2026 brackets, 6.2% below the 2026 wage base, health '
          'contribution, copays, G30 rebate and top-end sources recomputed on the new pay; the contribution\'s own base is not '
          'moved by the new pay (second order); no state income tax; full take-up of FAM-1 and of the credit.',
          '- **Still not counted here (R04/R05 work):** the other adopted provisions that reach workers: paid leave '
          '(contribution and benefits), child care, the carbon fee and its dividend, transportation charges, '
          'corporate-tax incidence, the education fund, SNAP, SSI and housing. Their quintile averages are in D3 '
          '(`models/tools/household/results.md` section 5); unit-level incidence is the next PR\'s work.',
          '- **Coverage value is not cash.** The test compares what leaves pay and wallet. Coverage for the uninsured, '
          'the end of medical debt and of churn have value it does not count.', '']
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    md = markdown(build())
    if a.write:
        OUT.write_text(md)
        print('wrote', OUT.relative_to(ROOT))
    else:
        print(md)


if __name__ == '__main__':
    main()
