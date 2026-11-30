#!/usr/bin/env python3
"""Test concrete policy options to eliminate the 200-250% FPL Medicaid cliff in Project 2050.

Reads project-2050 CPS microdata and health_cost_review read-only.
Writes /Users/espenswanson/Documents/Gemini/medicaid-cliff-options.md.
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
    S = 5.0 + th.fold

    # Booked G24 B + G30 parameters (with VAT scaling bias fixed: 1.41 / 1.70)
    R = 3.80
    vat_eff = 2.88 * (1.41 / 1.70)
    reb_adult = 2.88 * 150.0 / price
    top_bn = 313.0
    top_k = top_bn * 1e9 / price / th.excess_total

    # Baseline contribution yield and copay revenue (FY2040 $B)
    base_spec = HC.unified_spec(R=R, S=S, lo=1.38, hi=2.50, form='linear')
    base_stat_bn = HC.unified_statutory_bn(th.hctx, base_spec, 'base')
    haircut = th.hctx['pp']['haircut']

    # Estimate total copays collected under baseline (workers + others, scaled to 2040 $B)
    # Using HC._setup_visible
    copay_2040 = HC.COPAY_2040
    scale_hh = th.hctx['hh'] / HF.keys()[4]['n29'] / 1e9

    def run_option(label, lo, hi, copay_fpl):
        spec = HC.unified_spec(R=R, S=S, lo=lo, hi=hi, form='linear')
        o = HC.unified_package(th.hctx, th.case, spec)
        stat_bn = HC.unified_statutory_bn(th.hctx, spec, 'base')
        d_contrib_bn = (stat_bn - base_stat_bn) * (1 - haircut)  # negative = revenue loss

        # Copay revenue change across ALL units (2040 nominal $B)
        copay_tot = 0.0
        copay_base = 0.0
        for u in th.units:
            agi = u['t_agi'] * th.igrow
            nn = max(u['n_people'], 1)
            fpl100 = HC.fpl200(nn) / 2
            is_mcd = (u['n_medicaid'] > 0 and u['n_employer_cov'] == 0 and u['n_marketplace'] == 0)
            if not is_mcd:
                if agi >= 2.0 * fpl100:
                    copay_base += u['weight'] * copay_2040 * nn
                if copay_fpl is not None and agi >= copay_fpl * fpl100:
                    copay_tot += u['weight'] * copay_2040 * nn
        d_copay_bn = (copay_tot - copay_base) * price * scale_hh

        # Worker take-home metrics
        all_w = all_ok = q14_w = q14_ok = 0.0
        mcd = {b: [0.0, 0.0] for b in ('all', '138_200', '200_250', '250_400')}
        unins = [0.0, 0.0]

        for u in th.units:
            if not HC._is_worker(u):
                continue
            members = th.hh_units[u['hh']]
            share = max(u['n_people'], 1) / sum(max(v['n_people'], 1) for v in members)
            q_num = th.g5.get(u['hh'], 3)
            q = f'Q{q_num}'
            n_ad = max(u['n_people'] - u['n_dep'], 1)
            agi = u['t_agi'] * th.igrow
            fs = 'joint' if u['t_fs'] == 'joint' else 'single'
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
            # Adjust copay if copay_fpl != 2.0
            fpl100 = HC.fpl200(nn) / 2
            fpl_r = agi / fpl100
            if kind != 'medicaid' and agi >= 2.0 * fpl100:
                # visible() charged copay_2040 * nn; remove it if copay_fpl is None or fpl_r < copay_fpl
                if copay_fpl is None or fpl_r < copay_fpl:
                    plan -= copay_2040 * nn

            extra = (
                vat_eff * th.per_point[q] / price * share
                - reb_adult * FR.rebate_factor(agi, fs) * n_ad
                + top_k * th.excess(u)
            )
            ok = 1 if (plan + extra) <= today else 0
            w = u['weight']
            all_w += w; all_ok += w * ok
            if q_num <= 4:
                q14_w += w; q14_ok += w * ok
            if kind == 'uninsured':
                unins[0] += w; unins[1] += w * ok
            if kind == 'medicaid':
                mcd['all'][0] += w; mcd['all'][1] += w * ok
                if 1.38 <= fpl_r < 2.0:
                    mcd['138_200'][0] += w; mcd['138_200'][1] += w * ok
                elif 2.0 <= fpl_r < 2.5:
                    mcd['200_250'][0] += w; mcd['200_250'][1] += w * ok
                elif 2.5 <= fpl_r < 4.0:
                    mcd['250_400'][0] += w; mcd['250_400'][1] += w * ok

        return dict(
            label=label,
            cost_bn=-(d_contrib_bn + d_copay_bn),
            d_contrib=d_contrib_bn,
            d_copay=d_copay_bn,
            all_pct=100 * all_ok / all_w,
            q14_pct=100 * q14_ok / q14_w,
            unins_pct=100 * unins[1] / unins[0],
            mcd_all=100 * mcd['all'][1] / mcd['all'][0],
            mcd_200_250=100 * mcd['200_250'][1] / mcd['200_250'][0],
            mcd_250_400=100 * mcd['250_400'][1] / mcd['250_400'][0],
        )

    options = [
        ('Baseline (exemption 138–250%, copays ≥200% FPL)', 1.38, 2.50, 2.00),
        ('A. S. 1506 Copay Line (copays ≥250% FPL)', 1.38, 2.50, 2.50),
        ('B. No Copays (D4 B: copays $0 for everyone)', 1.38, 2.50, None),
        ('C. Widen Contribution Ramp (138–300% FPL)', 1.38, 3.00, 2.00),
        ('D. Combined (ramp 138–300% + copays ≥250% FPL)', 1.38, 3.00, 2.50),
        ('E. 200% Floor + 250% Copays (ramp 200–300% FPL)', 2.00, 3.00, 2.50),
    ]

    results = [run_option(*opt) for opt in options]

    lines = [
        '# Options to Eliminate the 200–250% FPL Medicaid Cliff',
        '',
        'Basis: Booked G24 B + G30 (`R = 3.80%`, `VAT = 2.88%`, `$60K/$120K` rebate limit, VAT scaling bias fixed). Costs are FY2040 nominal $B.',
        '',
        '| Option | FY2040 Cost ($B) | Medicaid: All | Medicaid: 200–250% | Medicaid: 250–400% | Uninsured | Q1–Q4 | All Workers |',
        '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |',
    ]
    for r in results:
        lines.append(
            f"| {r['label']} | ${r['cost_bn']:.1f}B | **{r['mcd_all']:.1f}%** | **{r['mcd_200_250']:.1f}%** | "
            f"{r['mcd_250_400']:.1f}% | {r['unins_pct']:.1f}% | {r['q14_pct']:.1f}% | {r['all_pct']:.1f}% |"
        )

    out = Path('/Users/espenswanson/Documents/Gemini/medicaid-cliff-options.md')
    out.write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
