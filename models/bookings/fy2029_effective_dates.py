#!/usr/bin/env python3
"""R22 step 3b: the decided taxes' effective-date options, priced on the whole federal budget.

Analysis, and the source of the booked option's figures (booking(); option 2+ with G11, DEC-2026-12-01-02). It moves the decided tax rows' first-year cash under each effective-date option
(dossiers/foundations/fair-financing/notes/fy2029-receipt-timing.md; memo G31) and carries the change through the
canonical fiscal engine's debt_roll on the booked recovery-budget case (fy2029_cash.bridge). After the booking, the
options' whole-budget tables are measured on a plan that already includes option 2+ with G11 (G31P): read them as each option's
effect on top of it, or use the memo's pre-booking figures. It writes nothing
unless --json is given. Run `bash models/tools/run-all.sh` first (it reads build/fiscal-model.json).

Conventions (all stated in the note):
- Central reading: the booked FY2030+ paths are fiscal-year cash in a steady payment pattern, so only the first
  fiscal year is mistimed. A tax first applying in tax year 2030 pays share s of the booked FY2030 amount in FY2030;
  the rest never arrives inside the window. A tax applying from tax year 2029 pays s29 of its TY2029 liability in
  FY2029 and the rest in FY2030, on top of s of FY2030's amount; FY2031 on is as booked.
- TY2029 liability = booked FY2030 amount x GDP(2029)/GDP(2030).
- Upper bound: the booked paths are tax-year liabilities, so cash lags in every year: (1 - s) x the year's growth.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'models/bookings'))
import fy2029_cash as C  # noqa: E402

YEARS = range(2029, 2057)

# First-fiscal-year share s: the part of a calendar tax year's liability paid by September 30 of that year, for a
# tax known before the year begins. "src" rows use the source's own first-year profile (FY1 / full year); the rest
# keep #532's inference from IRS payment rules.
SHARES = {
    'G1': (.59, 'src', 'CBO Options 2025-34, corporate rate +1 point (JCT): 7.5 / 12.7; Treasury FY2025 Green Book 28%: 74.6 / 125.1 = 0.60'),
    'HS4': (.59, 'src', 'as G1 (CBO corporate rate option); expensing repeal not separately profiled'),
    'G7': (.59, 'src', 'CBO Options 2025-34, foreign income at the full rate (JCT): 21.4 / 36.5'),
    'G5': (.52, 'src', 'Treasury FY2025 Green Book, buyback excise 4% and CAMT 21%: (3.9 + 10.1) / (15.0 + 11.8)'),
    'G3': (.85, 'src', 'CBO Options 2025-34, top four brackets +2 points (JCT): 45.1 / 53.0 (Treasury and JCT 39.6% profiles are distorted by the 2026 TCJA expiry)'),
    'G9': (.68, 'src+inf', 'income part at G3\'s 0.85 (CBO); estate part (about a fifth, ledger note) at 0'),
    'C18': (.63, 'src', 'CBO Options 2025-34 blend: brackets 0.85, gains +2 points 0.29, LIFO 0.50, weighted roughly by ten-year size'),
    'C39': (.62, 'src', 'Treasury FY2017 Green Book, 28% limit on itemized deductions: 31.1 / 50.4'),
    'C35': (0.0, 'src', 'Treasury FY2017 Green Book, 2009 estate parameters: first fiscal year 0'),
    'G11': (0.0, 'src', 'Treasury FY2025 Green Book, billionaire minimum income tax: no receipts in its first fiscal year'),
    'H1b': (.27, 'src', 'Treasury FY2025 Green Book, NIIT and Medicare rates to 5%: 8.4 / 31.3 (no CBO or JCT profile)'),
    'H1a': (.65, 'src', 'JCT JCX-46-21, NIIT on business income: 12.7 / 19.5; CBO Options 2025-34 (S corporations): 24.5 / 37.1 = 0.66'),
    'HS3': (.29, 'src', 'CBO Options 2025-34, gains and dividends +2 points (JCT): 2.4 / 8.3 (JCT 2021 gains to 25%: 0.84)'),
    'G10': (.41, 'src', 'CBO Options 2025-34, financial transactions tax 0.01% (JCT): 10.3 / 25.0'),
    'HS1': (.41, 'src', 'as G10 (the same tax at 0.1%)'),
    'G6': (.05, 'inf', 'final and estate returns after death'),
    'HS2': (0.0, 'inf', 'annual return on a year-end valuation'),
    'C43': (.40, 'inf', 'mostly non-wage income'),
    'C40': (.65, 'inf', 'corporate estimates'),
    'C41': (0.0, 'inf', 'annual Form 4720'),
}
INFERRED_532 = dict(G1=.70, H1b=.50, G3=.55, G11=0, G5=.42, G6=.05, G7=.70, G9=.50, G10=.72, HS1=.85, HS2=0, HS3=.38,
                    HS4=.70, C18=.50, C35=0, C39=.30, C40=.65, C41=0, C43=.40, H1a=.50)
GX_PARENTS = ('G11', 'G6', 'G9', 'H1b')
HI_H1A = [41.42, 42.99, 44.61, 46.3, 48.04, 12.46]   # funds-parameters.csv hi_h1a_bn, FY2030-35

CORP_PRORATED_FRACTION = 10 / 12   # a blended (prorated) rate from March 1, 2029, after February enactment
IND_RETRO_FY2029 = .5              # retroactive individual taxes: half the normal first-year share reaches FY2029
                                   # (withholding tables change after enactment; prior-year safe harbors hold)
FTT_OCT_FY2030 = 12 / 9            # an October 1, 2029 start gives FY2030 twelve months instead of nine

R1_CORP = ('G1', 'G7', 'HS4')
R1_IND = ('G9', 'HS3', 'H1a')
TOP_IND = ('G3', 'C18', 'C39', 'C43', 'H1b')
FTT = ('G10', 'HS1')
OPTIONS = {
    '1': dict(label='Tax year 2030 for every decided tax'),
    '2': dict(label="R1's taxes from tax year 2029", corp=R1_CORP, ind=R1_IND, wealth=True, ftt=FTT),
    '2+': dict(label='Option 2, with the other top-bracket rows also from tax year 2029',
               corp=R1_CORP, ind=R1_IND + TOP_IND, wealth=True, ftt=FTT),
    '2+G11': dict(label="Option 2+, with G11's first deemed realization at December 31, 2029 (as booked)",
                  corp=R1_CORP, ind=R1_IND + TOP_IND, wealth=True, mtm=True, ftt=FTT),
    '3': dict(label="The wealth tax's first valuation at December 31, 2029", wealth=True),
    '3+': dict(label='Option 3, with G11\'s first deemed realization at December 31, 2029 too', wealth=True, mtm=True),
    '4': dict(label='Option 3, plus the corporate rates prorated from enactment; individual taxes from tax year 2030',
              corp=R1_CORP, wealth=True),
}


def load():
    fiscal = C.module('ed_fiscal', 'models/tools/budget/engine/fiscal-model.py')
    m = json.loads((ROOT / 'build/fiscal-model.json').read_text())
    data = json.loads((ROOT / 'models/data/recovery-budget.json').read_text())
    rows = {r['id']: r for r in m['rows'] + list(m['opt_rows'].values())}
    A = {i: {y: -float(rows[i]['uni'][str(y)]) for y in YEARS} for i in SHARES if i != 'H1a'}
    A['H1a'] = {y: (HI_H1A[y - 2030] if 2030 <= y <= 2035 else 0) - float(rows['H1a']['uni'][str(y)]) for y in YEARS}
    with (ROOT / 'models/data/inputs/settlement-paths.csv').open() as fh:
        s04 = next({y: -float(r['y%d' % y]) for y in YEARS} for r in csv.DictReader(fh) if r['id'] == 'S04')
    gdp = {r['year']: r['gdp_bn'] for r in data['cases']['mixed']['rows']}
    return fiscal, data, A, s04, gdp


def receipts_lost(A, s04, gdp, opt, shares, upper=False):
    """Receipts below the booked path (+ = fewer receipts), by row and fiscal year; FY2029 gains are negative."""
    corp, ind, ftt = set(opt.get('corp', ())), set(opt.get('ind', ())), set(opt.get('ftt', ()))
    g = gdp[2029] / gdp[2030]
    out = {}
    for i, a in A.items():
        s = shares[i]
        d = {y: 0.0 for y in YEARS}
        L29 = a[2030] * g
        if i in corp:
            d[2029] = -s * CORP_PRORATED_FRACTION * L29
            d[2030] = (1 - s) * a[2030] - (1 - s) * CORP_PRORATED_FRACTION * L29
        elif i in ind:
            s29 = s * IND_RETRO_FY2029
            d[2029] = -s29 * L29
            d[2030] = (1 - s) * a[2030] - (1 - s29) * L29
        elif i in ftt:
            d[2030] = (1 - min(1, s * FTT_OCT_FY2030)) * a[2030]
        elif (i == 'HS2' and opt.get('wealth')) or (i == 'G11' and opt.get('mtm')):
            d[2030] = 0.0   # first valuation at December 31, 2029, paid with the April 2030 return
        else:
            d[2030] = (1 - s) * a[2030]
        if upper:
            for y in range(2031, 2057):
                d[y] = (1 - s) * (a[y] - a[y - 1])
        out[i] = d
    out['GX'] = {y: -.15 * sum(out[p][y] for p in GX_PARENTS) for y in YEARS}
    # S04's stack cap trims only HS2 (settlement_booking.risk_case), so it moves with HS2.
    hs2 = out['HS2']
    out['S04'] = {y: (hs2[y] / A['HS2'][2030] * s04[2030] if y <= 2030 else
                      (s04[y] - s04[y - 1] if upper else 0.0)) for y in YEARS}
    return out


def price(fiscal, data, A, s04, gdp, shares, upper=False):
    res = {}
    sourced = {i: v[0] for i, v in SHARES.items()}
    br0 = receipts_lost(A, s04, gdp, OPTIONS[BOOKED_OPTION], sourced)
    booked = {y: sum(r[y] for r in br0.values()) for y in YEARS}
    for key, opt in OPTIONS.items():
        rows = receipts_lost(A, s04, gdp, opt, shares, upper)
        delta = {y: sum(r[y] for r in rows.values()) for y in YEARS}
        # G31P (the booked option) is in the booked plan: measure each option net of it, so the booked option
        # reproduces the booked plan and the others show their own whole-budget results (Codex on #543)
        net = {y: delta[y] - booked[y] for y in YEARS}
        br = {r['year']: r for r in C.bridge(data, net, fiscal)}
        res[key] = dict(label=opt['label'], receipts_lost={y: delta[y] for y in YEARS},
                        by_row={i: {y: r[y] for y in (2029, 2030)} for i, r in rows.items()},
                        hi_side={y: rows['H1a'][y] for y in (2029, 2030)},
                        deficit={y: br[y]['deficit_bn'] for y in (2029, 2030, 2031, 2040, 2056)},
                        booked_deficit={y: br[y]['booked_deficit_bn'] for y in (2029, 2030, 2031, 2040, 2056)},
                        debt_pct={y: br[y]['debt_pct_gdp'] for y in (2029, 2030, 2031, 2040, 2056)},
                        booked_debt_pct={y: br[y]['booked_debt_bn'] / br[y]['gdp_bn'] * 100 for y in (2029, 2030, 2040, 2056)})
    return res


BOOKED_OPTION = '2+G11'   # DEC-2026-12-01-02: G31 option 2 with the other top-bracket rows too, and G11 ("G11 yes")


def booking():
    """The booked option's cash (R22 booking, tier 3), measured against the plan before it: the general fund's FY2029
    receipts gained (incl. H1a's TY2029 receipts, which precede DEC-2026-11-16-02's FY2030-35 credit to HI), the
    general fund's FY2030 receipts lost (G31P, a base-revenue timing row), and HI's extra FY2030 H1a receipts.
    Reads the rows' own paths, never G31P, so it gives the same answer before and after the booking."""
    fiscal, data, A, s04, gdp = load()
    rows = receipts_lost(A, s04, gdp, OPTIONS[BOOKED_OPTION], {i: v[0] for i, v in SHARES.items()})
    total = {y: sum(r[y] for r in rows.values()) for y in (2029, 2030)}
    hi30 = -rows['H1a'][2030]
    return dict(gf_fy2029_bn=total[2029], gf_fy2030_lost_bn=total[2030] + hi30, hi_fy2030_added_bn=hi30,
                later_years_bn=sum(abs(r[y]) for r in rows.values() for y in range(2031, 2057)))


def build():
    fiscal, data, A, s04, gdp = load()
    sourced = {i: v[0] for i, v in SHARES.items()}
    return dict(status='analysis only; not booked', shares={i: dict(share=v[0], basis=v[1], note=v[2]) for i, v in SHARES.items()},
                central=price(fiscal, data, A, s04, gdp, sourced),
                upper=price(fiscal, data, A, s04, gdp, sourced, upper=True),
                inferred_532_central=price(fiscal, data, A, s04, gdp, INFERRED_532))


def table(res):
    lines = ['| Option | FY2029 receipts gained | FY2030 receipts lost | FY2029 deficit | FY2030 deficit | FY2040 deficit | FY2056 debt, % GDP |',
             '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
    b = next(iter(res.values()))
    lines.append(f"| Booked plan | | | {b['booked_deficit'][2029]:,.1f} | {b['booked_deficit'][2030]:,.1f} | {b['booked_deficit'][2040]:,.1f} | {b['booked_debt_pct'][2056]:.2f} |")
    for k, r in res.items():
        lines.append(f"| {k} | {-r['receipts_lost'][2029]:,.1f} | {r['receipts_lost'][2030]:,.1f} | {r['deficit'][2029]:,.1f} | "
                     f"{r['deficit'][2030]:,.1f} | {r['deficit'][2040]:,.1f} | {r['debt_pct'][2056]:.2f} |")
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--json', type=Path, help='write the full results here')
    args = ap.parse_args()
    d = build()
    for case in ('central', 'upper', 'inferred_532_central'):
        print(f'\n{case}\n' + table(d[case]))
    if args.json:
        args.json.write_text(json.dumps(d, indent=1, sort_keys=True, default=str) + '\n')


if __name__ == '__main__':
    main()
