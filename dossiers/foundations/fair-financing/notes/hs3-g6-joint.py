#!/usr/bin/env python3
"""hs3-g6-joint.py: the figures in hs3-g6-joint.md (the joint re-estimate of HS3 and G6, December 17, 2026).

Role: reproduces the joint estimate of HS3 (gains and qualified dividends at ordinary rates above $1M of income) and
G6 (gains taxed at death), by design of G6's exemption, in FY2040, and prints the goal_cost.py --estimate commands for
each gap. Status: working estimate; books nothing. Standard library only. All figures nominal $B.

    python3 dossiers/foundations/fair-financing/notes/hs3-g6-joint.py

Inputs (each named in the note's source table):
  * CBO, Options for Reducing the Deficit: 2025 to 2034, option 51 (JCT staff), alternative 2, "Include accrued capital
    gains in the last income tax return of decedents": FY2034 $77.3B, 2025-34 $536.1B. No exemption is stated.
  * The booked G6 path (models/data/budget/accounts/policy-layer.csv, PLAN-G6): FY2034 $70.752B, FY2040 $91.603B.
  * Gale, Hall and Sabelhaus (Brookings, 2024/2025): static revenue at 23.8% of a tax on gains at death, 2021: no
    exemption $59B, $1M exemption $27B, $2.22M exemption $19B.
  * #717 (c43-hs3-check.md): Treasury's FY2025 package on the model's base, about $40B in FY2040 (the "on its own"
    column, 38-40), and the stacked-to-own ratios of HS3 at realization elasticities 0.2 / 0.35 / 0.5 (30/40, 20/40,
    9/40).
  * Penn Wharton: 2020 stacked campaign score (step-up repeal $30B, then ordinary rates above $1M $18B, 2030); 2021
    (rates to 39.6% above $1M with step-up ended, $16B in FY2031, against Treasury's package $29.1B in FY2031).
"""
import math

FY40_GDP = 20.0 / 0.000369          # $B; #717: $20B = 0.0369% of FY2040 GDP (about $54.2T)

BOOKED = {'HS3': 45.0, 'G6': 91.6}
# GX takes 15% of G6 (with G11, G9 and H1b) for overlap and avoidance (ASM-LEDGER-GX). It is kept at 15% of whatever
# the death-gains revenue is, on both sides, so the gaps below are net of it.
GX = 0.15
BOOKED['pair'] = BOOKED['HS3'] + BOOKED['G6'] * (1 - GX)

# 1. G6 at JCT's score, carried from FY2034 to FY2040: central on the booked row's own growth (4.4% a year); low 3.1% a
#    year (below nominal GDP); high 6.5% a year (between GDP and JCT's own 8.3% a year over FY2029-34).
JCT34 = 77.3
G6_PATH34, G6_PATH40 = 70.752, 91.603
JCT40 = {'lo': JCT34 * 1.20, 'mid': JCT34 * G6_PATH40 / G6_PATH34, 'hi': JCT34 * 1.065 ** 6}

# 2. Exemption: share of the no-exemption base kept, fitted to Gale, Hall and Sabelhaus (power law through the
#    $1M and $2.22M points); a portable $5M a person is read as $5-10M a couple.
B = math.log(27 / 19) / math.log(2.22)
#    Below $1M the power law fails (it passes 1.0 below about $170,000), so a floor under $1M is read on two groups
#    (December 18, for DEC-2026-12-18-01's floor; hs3-g6-heirs-memo.md, "The floor"):
#    * the estates whose tax reaches heirs below the top fifth: HEIRS_SHARE of the base (the capital key's 15%, part 8),
#      their gains spread exponentially with mean HEIRS_MEAN_M (judgment, grade D: no source measures it; range
#      $75,000-150,000), all below $1M;
#    * the rest: a Pareto tail fitted through Gale, Hall and Sabelhaus's $1M and $2.22M points (alpha about 1.44, every
#      estate above about $560,000), so a floor below that takes the floor amount from each of them.
#    At $1M and above, the power law, as before. A floor takes revenue from both groups; the heirs' share kept is
#    heirs_kept().
HEIRS_SHARE = 0.15
HEIRS_MEAN_M = {'lo': 0.075, 'mid': 0.10, 'hi': 0.15}
_K1, _K2 = (27 / 59) / (1 - HEIRS_SHARE), (19 / 59) / (1 - HEIRS_SHARE)
TOP_ALPHA = 1 - math.log(_K2 / _K1) / math.log(2.22)
TOP_MIN_M = (_K1 * TOP_ALPHA) ** (1 / (TOP_ALPHA - 1))
TOP_MEAN_M = TOP_ALPHA * TOP_MIN_M / (TOP_ALPHA - 1)


def heirs_kept(exemption_m, mu='mid'):
    """Share of the heirs-below-the-top-fifth part of the tax left above a per-person floor."""
    return math.exp(-exemption_m / HEIRS_MEAN_M[mu])


def kept(exemption_m, mu='mid'):
    if exemption_m == 0:
        return 1.0
    if exemption_m >= 1:
        return (27 / 59) * exemption_m ** (-B)
    top = (1 - exemption_m / TOP_MEAN_M if exemption_m <= TOP_MIN_M
           else (exemption_m / TOP_MIN_M) ** (1 - TOP_ALPHA) / TOP_ALPHA)
    return HEIRS_SHARE * heirs_kept(exemption_m, mu) + (1 - HEIRS_SHARE) * top


# 3. The plan's estate tax (C35 45% above a frozen $3.5M; G9 back to about $7M) against JCT's baseline (40% above about
#    $7M, pre-2025 law): the gains tax is deductible against the estate tax, so the added deduction trims G6.
ESTATE_TRIM = {'lo': 0.11, 'mid': 0.08, 'hi': 0.05}
# 4. Rates at death that no row books: HS3's 18.6 points above the $1M line, C18's 2 points and H1b's 1.2 points on all
#    deemed gains (SS-2 and the contributions left out: a design question). Kept share against JCT's, and the estate
#    deduction on the added tax (45% on the ~80% of it in taxable estates).
EXTRA_KEPT = {'lo': 0.70, 'mid': 0.85, 'hi': 0.95}
EXTRA_DEDUCT = {'lo': 0.40, 'mid': 0.36, 'hi': 0.30}
# JCT's score is already net of the estate-tax deduction in its own baseline (40% above about $7M; about half of the
# death gains in taxable estates), so the gross gains-tax yield is the score over (1 - 0.40 x that share). Dividing by
# this recovers the gross yield before the added rates are priced and deducted once (Codex review of #719, finding 1).
JCT_NET = {'lo': 0.82, 'mid': 0.79, 'hi': 0.76}


def above_line_share(exemption_m):
    """Share of the taxed death gains above the $1M income line: exempt gains do not fill the band, so on this
    gains-only reading the line falls at exemption + $1M of gains (Codex review of #719, finding 3)."""
    return kept(exemption_m + 1) / kept(exemption_m)


def rates_at_death(exemption_m, case, pts=None):
    """The added income-tax points on deemed gains at death, net of their own response and estate-tax deduction."""
    gross = JCT40[case] * kept(exemption_m) / JCT_NET[case]
    if pts is None:
        pts = 0.186 * above_line_share(exemption_m) + 0.032
    return gross * pts / 0.238 * EXTRA_KEPT[case] * (1 - EXTRA_DEDUCT[case])


# 5. HS3 on lifetime realizations with G6 in place. The rate part of Treasury's package is 0.40-0.55 of it (Penn
#    Wharton's 2020 and 2021 splits) on #717's own-column $38-40B. That part includes the ordinary rate on Treasury's
#    own deemed gains at death (above $5M a person, 20.8 points: 44.6% against 23.8%), so that premium is taken out
#    before the rest is called lifetime (Codex review of #719, finding 2). The low case pairs the small rate part with
#    the large premium. Then #717's stacked-to-own ratio (realization elasticity 0.5 / 0.35 / 0.2).
RATE_PART = {'lo': 38 * 0.40, 'mid': 39 * 0.475, 'hi': 40 * 0.55}
STACK = {'lo': 9 / 40, 'mid': 20 / 40, 'hi': 30 / 40}
_OTHER = {'lo': 'hi', 'mid': 'mid', 'hi': 'lo'}
HS3_OWN = {c: max(0.0, RATE_PART[c] - rates_at_death(5, _OTHER[c], pts=0.208 * above_line_share(5))) for c in RATE_PART}
HS3_LIFE = {c: HS3_OWN[c] * STACK[c] for c in RATE_PART}


def joint(exemption_m, case):
    base = JCT40[case] * kept(exemption_m)
    g6 = base * (1 - ESTATE_TRIM[case])
    extra = rates_at_death(exemption_m, case)
    return g6 * (1 - GX), extra * (1 - GX), HS3_LIFE[case]


DESIGNS = [('L: no exemption beyond current exclusions (as priced)', 0),
           ('F: $150,000 a person (two groups; DEC-2026-12-18-01)', 0.15),
           ('L2: $250,000 a person (two groups, low confidence)', 0.25),
           ('M: $1M a person', 1),
           ('T: $5M a person, portable (Treasury)', 5),
           ('T2: $10M a couple, read as one', 10)]


def main():
    print('FY2040 GDP about $%.0fB. Booked: HS3 $%.1fB + G6 $%.1fB less GX 15%% = $%.1fB (before GX $%.1fB)' % (
        FY40_GDP, BOOKED['HS3'], BOOKED['G6'], BOOKED['pair'], BOOKED['HS3'] + BOOKED['G6']))
    print('All figures below are net of GX\'s 15% on the death-gains parts.')
    print('JCT alternative 2 carried to FY2040: lo %.1f, mid %.1f, hi %.1f' % (JCT40['lo'], JCT40['mid'], JCT40['hi']))
    print('HS3 lifetime, own convention (before the stack ratio): ' + ', '.join('%s %.1f' % (c, HS3_OWN[c]) for c in HS3_OWN))
    print('Exemption kept shares: ' + ', '.join('$%sM %.2f' % (x, kept(x)) for x in (0, 1, 2.22, 5, 10)))
    print('\n%-52s %21s %21s %21s %21s %10s' % ('G6 design', 'G6 at JCT rates', 'rates at death', 'HS3 lifetime',
                                               'joint', 'vs booked'))
    rows = []
    for name, x in DESIGNS:
        out = {c: joint(x, c) for c in ('lo', 'mid', 'hi')}
        tot = {c: sum(out[c]) for c in out}
        gap = tot['mid'] - BOOKED['pair']
        rows.append((name, tot, gap))
        f = lambda i: '%5.1f (%5.1f-%5.1f)' % (out['mid'][i], out['lo'][i], out['hi'][i])  # noqa: E731
        print('%-52s %21s %21s %21s %5.1f (%5.1f-%5.1f) %+9.1f' % (
            name, f(0), f(1), f(2), tot['mid'], tot['lo'], tot['hi'], gap))
        if x == 0:
            no_extra = {c: out[c][0] + out[c][2] for c in out}
            rows.append(('L-: as L, gains at death at the preferential rate', no_extra, no_extra['mid'] - BOOKED['pair']))
            print('%-52s %21s %21s %21s %5.1f (%5.1f-%5.1f) %+9.1f' % (
                rows[-1][0], f(0), '0', f(2), no_extra['mid'], no_extra['lo'], no_extra['hi'], rows[-1][2]))
    print('\nThe goal_cost.py --estimate commands (yearly share of GDP from FY2030):')
    for name, tot, gap in rows:
        for label, v in (('central', tot['mid']), ('low', tot['lo']), ('high', tot['hi'])):
            d = v - BOOKED['pair']
            print('  %-44s %-7s gap %+7.1f  ->  --estimate yearly:2030:%.4f' % (name[:44], label, d, -d / FY40_GDP * 100))


if __name__ == '__main__':
    main()
