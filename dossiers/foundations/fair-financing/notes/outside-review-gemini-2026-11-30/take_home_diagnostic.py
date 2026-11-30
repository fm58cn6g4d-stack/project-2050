#!/usr/bin/env python3
"""Read-only diagnostic of the 54.6% FY2040 take-home test in Project 2050.

Imports the project's committed household and fiscal_revision modules read-only
and writes no files inside project-2050. Saves a structured breakdown to
/Users/espenswanson/Documents/Gemini/take-home-diagnostic.md.
"""
import sys
from pathlib import Path

REPO = Path('/Users/espenswanson/Documents/GitHub/project-2050')
sys.path[:0] = [
    str(REPO / 'models/tools'),
    str(REPO / 'models/bookings'),
    str(REPO / 'models/tools/household'),
    str(REPO / 'models/tools/financing-protection'),
]

import fiscal_revision as FR
import health_cost_review as HC
import health_financing as HF


def main():
    _orig_hh = FR.K.Household
    FR.K.Household = lambda ledger=None: _orig_hh(
        ledger or (REPO / 'models/tools/household/snapshot/ledger.json')
    )
    mat = FR.Mature()
    th = FR.TakeHome(mat)
    price = th.hctx['price_2040']

    # Booked G24 B parameters
    R_booked = 3.80
    vat_rate = 2.88
    # OUT (28) + DED (95) + SUR (190) = 313B in FY2040
    top_bn = 28.0 + 95.0 + 190.0

    # Compare variants of TakeHome
    variants = [
        ('1. Original target baseline (R=2.25%, no VAT, no top)', 2.25, 0.0, 0.0, False, None),
        ('2. Base settlement without G24 B (R=3.80%, no VAT, no top)', 3.80, 0.0, 0.0, False, None),
        ('3. G24 B without G30 limit (R=3.80%, VAT=2.88%, no limit, top=313B)', 3.80, 2.88, top_bn, False, {}),
        ('4. Booked G24 B + G30 (R=3.80%, VAT=2.88%, $60K/$120K limit, top=313B)', 3.80, 2.88, top_bn, False, FR.REBATE_LIMIT),
        ('5. Booked G24 B + G30, income-scaled VAT (fixing 1.70 vs 1.41 bias)', 3.80, 2.88, top_bn, True, FR.REBATE_LIMIT),
        ('6. Booked G24 B + G30, NO top-end surtax/DED/OUT in TakeHome', 3.80, 2.88, 0.0, False, FR.REBATE_LIMIT),
    ]

    o_380 = HC.unified_package(th.hctx, th.case, HC.unified_spec(R=3.80, S=5.0 + th.fold, hi=2.5, form='linear'))
    o_225 = HC.unified_package(th.hctx, th.case, HC.unified_spec(R=2.25, S=5.0 + th.fold, hi=2.5, form='linear'))

    lines = [
        '# Diagnostic: Who Loses on the 54.6% Take-Home Test?',
        '',
        'Generated read-only from `project-2050` CPS microdata (72,979 tax units) and `fiscal_revision.TakeHome`.',
        '',
        '## 1. Waterfall: From 85–90% Target to 54.6%',
        '',
        '| Scenario | All workers ahead | Below 200% FPL |',
        '| --- | ---: | ---: |',
    ]

    # Run waterfall
    orig_limit = FR.REBATE_LIMIT
    for label, R, vat, top, fix_bias, lim in variants:
        FR.REBATE_LIMIT = lim if lim is not None else orig_limit
        o = o_225 if R == 2.25 else o_380
        reb_adult = vat * FR.REBATE_PER_POINT_2040 / price
        top_k = top * 1e9 / price / th.excess_total if th.excess_total else 0.0
        # If fixing bias, scale VAT down by 1.41 / 1.70 (the ratio of income growth to GDP growth)
        vat_scale = (th.igrow * price / (th.hctx['price_2040'] * 1.70)) if fix_bias else 1.0
        # Actually use exact ratio: 1.41 / 1.70 as noted in fiscal_revision.py line 517
        vat_eff = vat * (1.41 / 1.70) if fix_bias else vat

        n = ahead = n_low = ahead_low = 0.0
        for u in th.units:
            if not HC._is_worker(u):
                continue
            members = th.hh_units[u['hh']]
            share = max(u['n_people'], 1) / sum(max(v['n_people'], 1) for v in members)
            q = 'Q%d' % th.g5.get(u['hh'], 3)
            n_ad = max(u['n_people'] - u['n_dep'], 1)
            agi = u['t_agi'] * th.igrow
            fs = 'joint' if u['t_fs'] == 'joint' else 'single'
            extra = (
                vat_eff * th.per_point[q] / price * share
                - reb_adult * FR.rebate_factor(agi, fs) * n_ad
                + top_k * th.excess(u)
            )
            nn = max(u['n_people'], 1)
            kind = (
                'job' if u['n_employer_cov'] > 0 else
                'own' if u['n_marketplace'] > 0 else
                'medicaid' if u['n_medicaid'] > 0 else
                'medicare' if u['n_medicare'] > 0 else 'uninsured'
            )
            prem = u['premiums_paid'] * th.hgrow
            oop = th.oop
            oo = (
                u['n_employer_cov'] * oop['esi']
                + u['n_marketplace'] * oop['ng_sub']
                + u['n_medicaid'] * oop['medicaid']
                + u['n_medicare'] * oop['medicare']
                + max(nn - u['n_employer_cov'] - u['n_marketplace'] - u['n_medicaid'] - u['n_medicare'], 0) * oop['uninsured']
            ) + u['n_medicare'] * th.partb
            today, plan = HC.visible(
                agi, fs, nn, kind,
                prem if kind == 'job' else 0.0,
                oo + (prem if kind != 'job' else 0.0),
                o, HC.fpl200(nn),
                earn=HC.earn_unit(u) * th.igrow, low2=False
            )
            w = u['weight']
            ok = (plan + extra) <= today
            n += w
            ahead += w * ok
            if agi / (HC.fpl200(nn) / 2) < 2:
                n_low += w
                ahead_low += w * ok
        lines.append(f'| {label} | {100*ahead/n:.1f}% | {100*ahead_low/n_low:.1f}% |')

    FR.REBATE_LIMIT = orig_limit

    # Breakdown of Booked G24 B (scenario 4) by Quintile, FPL band, and Insurance kind
    reb_adult = vat_rate * FR.REBATE_PER_POINT_2040 / price
    top_k = top_bn * 1e9 / price / th.excess_total
    by_q = {}
    by_fpl = {}
    by_kind = {}

    for u in th.units:
        if not HC._is_worker(u):
            continue
        members = th.hh_units[u['hh']]
        share = max(u['n_people'], 1) / sum(max(v['n_people'], 1) for v in members)
        q = 'Q%d' % th.g5.get(u['hh'], 3)
        n_ad = max(u['n_people'] - u['n_dep'], 1)
        agi = u['t_agi'] * th.igrow
        fs = 'joint' if u['t_fs'] == 'joint' else 'single'
        extra = (
            vat_rate * th.per_point[q] / price * share
            - reb_adult * FR.rebate_factor(agi, fs) * n_ad
            + top_k * th.excess(u)
        )
        nn = max(u['n_people'], 1)
        kind = (
            'job' if u['n_employer_cov'] > 0 else
            'own' if u['n_marketplace'] > 0 else
            'medicaid' if u['n_medicaid'] > 0 else
            'medicare' if u['n_medicare'] > 0 else 'uninsured'
        )
        prem = u['premiums_paid'] * th.hgrow
        oop = th.oop
        oo = (
            u['n_employer_cov'] * oop['esi']
            + u['n_marketplace'] * oop['ng_sub']
            + u['n_medicaid'] * oop['medicaid']
            + u['n_medicare'] * oop['medicare']
            + max(nn - u['n_employer_cov'] - u['n_marketplace'] - u['n_medicaid'] - u['n_medicare'], 0) * oop['uninsured']
        ) + u['n_medicare'] * th.partb
        today, plan = HC.visible(
            agi, fs, nn, kind,
            prem if kind == 'job' else 0.0,
            oo + (prem if kind != 'job' else 0.0),
            o_380, HC.fpl200(nn),
            earn=HC.earn_unit(u) * th.igrow, low2=False
        )
        w = u['weight']
        diff = (plan + extra) - today  # positive = worker pays MORE
        ok = diff <= 0
        fpl_ratio = agi / (HC.fpl200(nn) / 2)
        if fpl_ratio < 1.38:
            fb = '1. <138% FPL (exempt)'
        elif fpl_ratio < 2.0:
            fb = '2. 138–200% FPL'
        elif fpl_ratio < 2.5:
            fb = '3. 200–250% FPL'
        elif fpl_ratio < 4.0:
            fb = '4. 250–400% FPL'
        elif agi <= (200_000 if fs == 'joint' else 100_000):
            fb = '5. 400% FPL to $100K/$200K'
        else:
            fb = '6. Above $100K/$200K (surtax)'

        for bucket, key in ((by_q, q), (by_fpl, fb), (by_kind, kind)):
            b = bucket.setdefault(key, [0.0, 0.0, 0.0])  # w, w_ok, w_diff
            b[0] += w
            b[1] += w * ok
            b[2] += w * diff * price  # in 2040 nominal dollars

    lines += ['', '## 2. Breakdown of Booked 54.6% by Income / FPL Band (FY2040)', '',
              '| Income / FPL Band | Share of workers | % Ahead | Avg net change (2040 $/yr, − = saves) |',
              '| --- | ---: | ---: | ---: |']
    tot_w = sum(v[0] for v in by_fpl.values())
    for k in sorted(by_fpl):
        w, ok, df = by_fpl[k]
        lines.append(f'| {k} | {100*w/tot_w:.1f}% | {100*ok/w:.1f}% | ${df/w:+,.0f} |')

    lines += ['', '## 3. Breakdown by Quintile', '',
              '| Quintile | Share of workers | % Ahead | Avg net change (2040 $/yr, − = saves) |',
              '| --- | ---: | ---: | ---: |']
    for k in sorted(by_q):
        w, ok, df = by_q[k]
        lines.append(f'| {k} | {100*w/tot_w:.1f}% | {100*ok/w:.1f}% | ${df/w:+,.0f} |')

    lines += ['', '## 4. Breakdown by Current Insurance Type', '',
              '| Insurance type | Share of workers | % Ahead | Avg net change (2040 $/yr, − = saves) |',
              '| --- | ---: | ---: | ---: |']
    for k in sorted(by_kind, key=lambda x: -by_kind[x][0]):
        w, ok, df = by_kind[k]
        lines.append(f'| {k} | {100*w/tot_w:.1f}% | {100*ok/w:.1f}% | ${df/w:+,.0f} |')

    out = Path('/Users/espenswanson/Documents/Gemini/take-home-diagnostic.md')
    out.write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
