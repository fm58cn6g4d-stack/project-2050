#!/usr/bin/env python3
"""c43-hs3-check.py: the figures in c43-hs3-check.md (board item 3, December 17, 2026).

Role: reproduces the C43 and HS3 check. It calibrates the IRS top-income model (models/tools/budget/scenario-app/
top_income.py, SRC-6214 to SRC-6216) to the published scores of the closest enacted-style proposals, then carries that
yield to each row's booked line and rate. Status: working estimate; books nothing.

    python3 dossiers/foundations/fair-financing/notes/c43-hs3-check.py

The scores (all conventional, with the scorer's own behavioral responses):
  * JCX-42-21 (SRC-6602), item 6: 3% on MAGI above $5M, FY2031 $16,643M;
  * JCX-46-21 (SRC-6600), Part 2 item 3: 5% on AGI above $10M and 3% more above $25M, FY2031 $30,413M;
  * Treasury's FY2025 Green Book table (SRC-6601; proposal text SRC-1802 pp. 79-80), "Reform the taxation of capital
    income": gains and qualified dividends at ordinary rates above $1M of taxable income (44.6% with the separate
    39.6% and NIIT proposals, against 23.8%), with gifts and deaths treated as realizations; FY2033 $33,758M (FY2033,
    not FY2034, whose $41,941M carries the 90-year trust rule's first deemed realization).
Standard library only.
"""
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'models', 'tools', 'budget', 'scenario-app'))
import top_income as T  # noqa: E402

E = (0.12, 0.25, 0.40)          # elasticity of taxable income (stack note part 3.1)
EPS = (0.2, 0.35, 0.5, 0.7)     # realization elasticity on gains (stack note part 3.2)
R = T.retained
D = T.distribution()


def line(name, base):
    T.LINES[name] = dict(rows=(), points=0, line=0, base=base, by_status=False, t0_score=0, t0_plan=0,
                         scored=False, name=name, booked_basis='')


def above(name, nominal, year, price_year=None):
    """The base above a nominal line in `year` ($B); price_year indexes the line from that year (else unindexed)."""
    c = T.cpi()
    line_2026 = nominal * c[2026] / c[price_year] if price_year else nominal / T.grow(year)[1]
    return T.base(name, line_2026, year, D)


def main():
    line('agi', 'agi')
    line('pref', 'preferential')
    st = {k: T.LINES[k]['points'] / 100 * T.base(k, T.LINES[k]['line'], 2040, D) for k in ('c43', 'hs3')}
    print('Static FY2040 at the booked lines: C43 $%.1fB, HS3 $%.1fB' % (st['c43'], st['hs3']))

    # C43: the JCT surtax scores' yield on the model's own base, FY2031 (lines unindexed, as drafted)
    cal = {'JCX-42-21': (0.03 * above('agi', 5e6, 2031), 16.643, 0.03),
           'JCX-46-21': (0.05 * above('agi', 10e6, 2031) + 0.03 * above('agi', 25e6, 2031), 30.413, 0.05)}
    print('\nC43, calibrated to JCT (FY2040, $B): standalone from 40.8% | stacked from 68.3% | 71.4%')
    for k, (static, score, dt) in cal.items():
        share = score / static
        print('  %s: static $%.1fB, score $%.1fB, yield %.0f%% of static' % (k, static, score, 100 * share))
        for e in E:
            other = share / R(e, 0.37, dt)     # JCT's starting rate: 39.6% + 3.8% on ordinary, 28.8% on gains
            print('    e %.2f: %5.1f | %5.1f | %5.1f' % (e, st['c43'] * other * R(e, 0.408, 0.044),
                                                     st['c43'] * other * R(e, 0.683, 0.044),
                                                     st['c43'] * other * R(e, 0.714, 0.044)))

    # HS3: Treasury's package (rates plus realization at death) on the model's base, FY2033
    static = 0.208 * above('pref', 1e6, 2033, price_year=2024)
    share = 33.758 / static
    print('\nHS3, calibrated to Treasury (FY2040, $B): static FY2033 $%.1fB, score $33.8B, yield %.1f%%'
          % (static, 100 * share))
    print('  realization elasticity: standalone from 27% | stacked from 52.8%')
    for eps in EPS:
        other = share / R(eps, 0.238, 0.208)
        print('    %.2f: %5.1f | %5.1f' % (eps, st['hs3'] * other * R(eps, 0.27, 0.186),
                                         st['hs3'] * other * R(eps, 0.528, 0.186)))
    print('  uncalibrated, the literature elasticity alone: standalone | stacked')
    for eps in EPS + (1.0,):
        print('    %.2f: %6.1f | %6.1f' % (eps, st['hs3'] * R(eps, 0.27, 0.186), st['hs3'] * R(eps, 0.528, 0.186)))


if __name__ == '__main__':
    main()
