#!/usr/bin/env python3
"""hs3-g6-option-d.py: option D for the tax on gains at death (G6): spare small estates, spouses and the family home.

Role: the figures in hs3-g6-heirs-memo.md, "Option D". Status: analysis; books nothing. Standard library only.
It reads hs3-g6-joint.py (the joint re-estimate and its two-group curve below $1M) and prints, for each piece and for D
whole: the FY2040 death-gains revenue (G6 net of GX plus G6D), the share of the tax on the capital key that the household
run reads (heirs below the top fifth pay 15% of that part), the deferral's year factors, and the goal_cost.py --estimate
lines.

    python3 dossiers/foundations/fair-financing/notes/hs3-g6-option-d.py

Pieces (each a judgment where no source measures it; grades in the memo):
  1. A floor that phases out: the exemption is FLOOR for gains up to FLOOR, then falls by RATE for each dollar of gains
     above it, reaching zero at FLOOR * (1 + 1/RATE). Read on hs3-g6-joint.py's two groups (heirs' estates, exponential
     around HEIRS_MEAN_M; the rest a Pareto tail with every estate above about $560,000).
  2. A surviving spouse defers (Treasury's FY2022 design, Canada's rollover): gains passing to a spouse are taxed at the
     second death on carryover basis. SPOUSE_SHARE of the tax is deferred; the survivor lives on for an exponential span
     with mean SURVIVOR_YEARS; the death-gains tax grows at G6's 4.4% a year. Nothing deferred before FY2030 returns.
  3. The family home: gains on a principal residence above today's $250,000 a person are HOME_SHARE of the no-exemption
     base, spread as a Pareto tail (alpha HOME_ALPHA) above $250,000; a cap C spares the excess up to C.
"""
import importlib.util
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("hs3_g6_joint", os.path.join(HERE, "hs3-g6-joint.py"))
J = importlib.util.module_from_spec(_s)
_s.loader.exec_module(J)

L, A, XM, MT = J.HEIRS_SHARE, J.TOP_ALPHA, J.TOP_MIN_M, J.TOP_MEAN_M
SPOUSE_SHARE = {'lo': 0.30, 'mid': 0.40, 'hi': 0.50}      # memo option C's judgment
SURVIVOR_YEARS = 10                                        # memo option C's "about ten years"
GROWTH = J.G6_PATH40 / J.G6_PATH34                         # G6's own path, FY2034-40
G = GROWTH ** (1 / 6)
HOME_SHARE = {'lo': 0.04, 'mid': 0.08, 'hi': 0.12}         # judgment, grade D: no source on file
HOME_ALPHA = 2.0                                           # half the excess sits above $500,000 of gain
YEARS = list(range(2030, 2057))


def _integ(f, pdf, lo, hi, n=4000):
    h = (hi - lo) / n
    return sum(f(lo + (i + .5) * h) * pdf(lo + (i + .5) * h) for i in range(n)) * h


def exemption(g, floor, rate):
    if g <= floor:
        return floor
    return max(0.0, floor - rate * (g - floor)) if rate else floor


def floor_shares(floor, rate, mu='mid'):
    """(share of the no-exemption base still taxed; the heirs' estates' own taxed share)."""
    if floor == 0:
        return 1.0, 1.0
    m = J.HEIRS_MEAN_M[mu]
    low = _integ(lambda g: max(0.0, g - exemption(g, floor, rate)), lambda g: math.exp(-g / m) / m, 0, 40 * m) / m
    end = floor * (1 + 1 / rate) if rate else 1e9
    top_ex = _integ(lambda g: min(g, exemption(g, floor, rate)), lambda g: A * XM ** A / g ** (A + 1), XM,
                    max(XM, min(end, 50)) + 1e-9) if end > XM else 0.0
    return L * low + (1 - L) * (1 - top_ex / MT), low


def home_spared(cap):
    """Share of the home gains above $250,000 a person that a cap spares (None: no cap; 0: today's exclusion only)."""
    if cap is None:
        return 1.0
    if cap <= 0.25:
        return 0.0
    return 1 - (0.25 / cap) ** (HOME_ALPHA - 1)


def line_exemption(floor, rate):
    """The exemption left to an estate whose taxed gains reach $1M, where HS3's ordinary rate starts on the last return.
    A flat floor keeps it all; under a phase-out it is zero once the floor is gone below $1M of gains (D: gone at
    $450,000, or $900,000 with the doubled portable floor)."""
    if not floor:
        return 0.0
    if not rate:
        return floor
    g = (1 + floor * (1 + rate)) / (1 + rate)      # gains g with g - exemption(g) = $1M
    return exemption(g, floor, rate)


def design(floor=0.0, rate=1.0, cap=0.0, mu='mid', home='mid', portable=False, paid=False):
    """FY2040 death-gains revenue by case, the base's kept share and the capital-key share k for the household run.
    The home relief falls on the larger estates (modest homes sit under today's exclusion). With portable, the spouse
    share of estates (SPOUSE_SHARE, taxed at the second death) gets the couple's two floors and two home caps: twice
    the floor, phasing out at the same rate, and twice the cap (automatic portability of both; DEC-2026-12-18-01;
    Codex review of #730, finding 2).
    The ordinary rate's band (HS3's 18.6 points above $1M) is read on the exemption left at $1M of taxed gains, not
    the floor: under a phase-out it is zero there, so the band starts at $1M of gains (Codex review of #730, finding
    3). Its share is the taxed gains above that line over this design's taxed base before the home relief, which
    takes from both in proportion.
    With paid, each case gives instead the gains tax paid (G6, G6D) before any estate-tax deduction trims it: what an
    estate deducts, so what a higher estate rate is deducted against (Codex review of #730: the estate step's
    deduction is on the payments, not on the revenue already net of the deduction at today's rates)."""
    kept, low = floor_shares(floor, rate, mu)
    above = J.kept(line_exemption(floor, rate) + 1)
    spared = home_spared(cap)
    if portable and floor:
        s = SPOUSE_SHARE['mid']
        kept2, low2 = floor_shares(2 * floor, rate, mu)
        kept, low = (1 - s) * kept + s * kept2, (1 - s) * low + s * low2
        above = (1 - s) * above + s * J.kept(line_exemption(2 * floor, rate) + 1)
        spared = (1 - s) * spared + s * home_spared(2 * cap if cap else cap)
    line_share = above / kept
    hs = HOME_SHARE[home] * spared
    kept_all = kept - hs
    k = L * low / kept_all / L
    out = {}
    for c in ('lo', 'mid', 'hi'):
        base = J.JCT40[c] * kept_all
        g6 = base * (1 - J.ESTATE_TRIM[c]) * (1 - J.GX)
        gross = J.JCT40[c] * kept_all / J.JCT_NET[c]
        pts = 0.186 * line_share + 0.032
        extra = gross * pts / 0.238 * J.EXTRA_KEPT[c] * (1 - J.GX)
        out[c] = (gross * (1 - J.GX), extra) if paid else (g6, extra * (1 - J.EXTRA_DEDUCT[c]))
    return out, kept_all, k


def deferral_factors(share=None):
    """Collected share of the death-gains tax by year, FY2030-56, with spousal deferral."""
    d = SPOUSE_SHARE['mid'] if share is None else share
    p = lambda j: (1 - math.exp(-1 / SURVIVOR_YEARS)) * math.exp(-j / SURVIVOR_YEARS)   # second death j years later
    f = {}
    for t in YEARS:
        back = sum(p(t - s) * G ** (s - t) for s in range(2030, t + 1))
        f[t] = 1 - d + d * back
    return f


def estimate_lines(cost40_bn, factors=None):
    """goal_cost.py --estimate items: a FY2040-sized yearly cost as a share of FY2040 GDP, shaped by year (the
    death-gains tax and GDP grow at about the same rate, so the share is held; factors scale it)."""
    base = cost40_bn / J.FY40_GDP * 100
    if factors is None:
        return ['yearly:2030:%.5f' % base]
    out, prev = [], 0.0
    for t in YEARS:
        v = round(base * factors[t], 5)
        if abs(v - prev) >= 0.00005 or t == 2030:
            out.append('yearly:%d:%.5f' % (t, v - prev))
            prev = v
    return out


def main():
    ref, _, _ = design()
    ref40 = sum(ref['mid'])
    print('Death-gains revenue at no exemption (G6 net + G6D), FY2040: $%.1fB' % ref40)
    rows = [('B: flat $150,000 floor', dict(floor=0.15, rate=0)),
            ('D as booked (DEC-2026-12-18-01)', dict(floor=0.15, rate=0.5, cap=0.5, portable=True))]
    for fl in (0.15, 0.2, 0.25):
        for rt in (1.0, 0.5):
            rows.append(('floor $%dk phasing out at %g' % (fl * 1000, rt), dict(floor=fl, rate=rt)))
    for cap, name in ((None, 'no cap'), (2, '$2M'), (1, '$1M'), (0.5, '$500K')):
        rows.append(('home, ' + name, dict(cap=cap)))
    for name, kw in rows:
        out, kept, k = design(**kw)
        v = {c: sum(out[c]) for c in out}
        print('%-34s revenue $%5.1fB (%.1f-%.1f)  cost $%5.1fB  kept %.3f  k %.3f  rate in band %s' % (
            name, v['mid'], v['lo'], v['hi'], ref40 - v['mid'], kept, k,
            '%.0f%%' % (27 * (1 + kw['rate'])) if kw.get('rate') else '-'))
    f = deferral_factors()
    print('Deferral, collected share by year: ' + ', '.join('%d %.2f' % (t, f[t]) for t in (2030, 2034, 2039, 2040, 2050, 2056)))


if __name__ == '__main__':
    main()
