#!/usr/bin/env python3
"""R22 step 4: FY2029 existing-program appropriations options after the CR, priced on the whole federal budget.

Analysis, and the source of the booked placeholder (booking(); option D, DEC-2026-12-01-04; memo G32). Each option is incremental FY2029 budget authority ABOVE CBO's February 2026
baseline for named discretionary accounts: CBO's baseline already assumes a full-year FY2029 appropriation at its
projected level, and a CR's cash is part of that full year, so neither is added again (federal-budget-integration.md,
"Spending and funding coverage"). Source lines are keyed by CBO's (date, tin, disc_or_mand, category): without
category the key has 99 duplicates (federal-budget-sources.md). Writes nothing unless --json is given.
"""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'models/bookings'))
import fy2029_cash as C  # noqa: E402

SRC = ROOT / 'models/data/cbo/budget_spending_detail_annual_fy_2026-02.csv'
KEY = ('date', 'tin', 'disc_or_mand', 'category')

# Account groups (CBO tin, all Discretionary / Nondefense). Spend-out: 'fast' for salaries and per-household
# payments, 'grants' for CBO's nondefense profile (spendout-discretionary-cbo.csv).
GROUPS = {
    'delivery': dict(label='Benefit delivery and administration', spend='fast', tins=[
        ('028-0406-0-1-609', 'SSA: SSI administration'), ('028-8006-0-7-651', 'SSA: administrative expenses, OASI trust fund'),
        ('028-8007-0-7-651', 'SSA: administrative expenses, DI trust fund'), ('020-0912-0-1-803', 'IRS: Taxpayer Services'),
        ('020-0919-0-1-803', 'IRS: Technology and Operations Support'), ('075-8005-0-7-571', 'CMS: program management, HI trust fund'),
        ('075-8004-0-7-571', 'CMS: program management, SMI trust fund'), ('016-8042-0-7-603', 'DOL: state UI and employment service administration'),
        ('016-8042-0-7-504', 'DOL: employment services (UI trust fund)'), ('012-3508-0-1-605', 'USDA: nutrition programs administration')]),
    'housing': dict(label='Housing assistance', spend='fast', tins=[
        ('086-0302-0-1-604', 'HUD: tenant-based rental assistance (vouchers)'), ('086-0303-0-1-604', 'HUD: project-based rental assistance'),
        ('086-0481-0-1-604', 'HUD: public housing fund'), ('086-0192-0-1-604', 'HUD: homeless assistance grants'),
        ('086-0320-0-1-604', 'HUD: housing for the elderly'), ('086-0237-0-1-604', 'HUD: housing for persons with disabilities'),
        ('012-0137-0-1-604', 'USDA: rural rental assistance')]),
    'health': dict(label='Health access', spend='grants', tins=[
        ('075-0350-0-1-551', 'HRSA: health resources and services (health centers, workforce)'),
        ('075-0350-0-1-552', 'HRSA: health resources and services (maternal and child health)'),
        ('075-0390-0-1-551', 'Indian Health Service'), ('075-1362-0-1-551', 'SAMHSA')]),
    'family': dict(label='Families: nutrition, energy, child care and Head Start', spend='grants', tins=[
        ('012-3510-0-1-605', 'USDA: WIC'), ('075-1502-0-1-609', 'HHS: LIHEAP'),
        ('075-1515-0-1-609', 'HHS: child care block grant'), ('075-1536-0-1-506', 'HHS: children and families services (Head Start)')]),
}
FAST = [0.80, 0.17, 0.03]   # assumption: salaries and per-household payments; not a CBO profile

OPTIONS = {
    'A': dict(label='Convert the CR to a full-year bill at CBO\'s baseline; no increases', pct={}),
    'B': dict(label='Delivery first: benefit delivery and administration +15%', pct=dict(delivery=.15)),
    'C': dict(label='B, plus housing assistance and health access +10%', pct=dict(delivery=.15, housing=.10, health=.10)),
    'D': dict(label='C, plus nutrition, energy, child care and Head Start +10%', pct=dict(delivery=.15, housing=.10, health=.10, family=.10)),
}


def accounts():
    rows = list(csv.DictReader(SRC.open()))
    dup = Counter(tuple(r[k] for k in KEY) for r in rows)
    if max(dup.values()) > 1:
        raise ValueError('source-line key is not unique')
    out = {}
    for r in rows:
        if r['disc_or_mand'] == 'Discretionary' and r['category'] == 'Nondefense':
            out[(int(r['date'][2:]), r['tin'])] = (float(r['budget_authority']) / 1000, float(r['outlays']) / 1000)
    return out


def spend_profile(kind):
    if kind == 'fast':
        return FAST
    with (ROOT / 'models/data/budget/spendout-discretionary-cbo.csv').open() as f:
        s = [float(r['share']) for r in csv.DictReader(f) if r['group'] == 'nondefense']
    return [x / sum(s) for x in s]


def outlays(ba, kind, passage, years):
    """Cash from incremental BA enacted in month `passage` of 2029, renewed each year in `years`. In FY2029 only
    the months after enactment remain; the unspent first-year share moves to the next year (as fy2029_cash)."""
    prof = spend_profile(kind)
    out = {}
    for y in years:
        frac = (10 - passage) / 12 if y == 2029 else 1.0
        for lag, sh in enumerate(prof):
            out[y + lag] = out.get(y + lag, 0) + ba[y] * sh * (frac if lag == 0 else 1)
        out[y + 1] = out.get(y + 1, 0) + ba[y] * prof[0] * (1 - frac)
    return out


def price(passage=4, continued=False):
    acct = accounts()
    fiscal = C.module('ap_fiscal', 'models/tools/budget/engine/fiscal-model.py')
    data = json.loads((ROOT / 'models/data/recovery-budget.json').read_text())
    years = range(2029, 2039) if continued else [2029]
    base = {g: {y: sum(acct.get((min(y, 2036), t), (0, 0))[0] for t, _ in v['tins']) *
                (acct_growth(acct, v) ** max(0, y - 2036)) for y in range(2029, 2039)} for g, v in GROUPS.items()}
    res = {}
    for k, o in OPTIONS.items():
        delta, ba29 = {}, 0.0
        booked = booking()['outlays_bn']   # the one-year D booked as APP-29, netted in both the one-year and continued cases
        for g, p in o['pct'].items():
            ba = {y: p * base[g][y] for y in years}
            ba29 += ba[2029]
            for y, v in outlays(ba, GROUPS[g]['spend'], passage, years).items():
                delta[y] = delta.get(y, 0) + v
        # APP-29 (option D) is in the booked plan: measure every option net of it, so D reproduces the booked plan and
        # A removes it; the tables keep each option's gross outlays (Codex on #543)
        net = {y: delta.get(y, 0) - booked.get(y, 0) for y in set(delta) | set(booked)}
        br = {r['year']: r for r in C.bridge(data, net, fiscal)}
        res[k] = dict(label=o['label'], ba_fy2029=ba29, outlays={y: delta.get(y, 0) for y in (2029, 2030, 2031)},
                      outlays_total=sum(delta.values()),
                      deficit={y: br[y]['deficit_bn'] for y in (2029, 2030, 2040, 2056)},
                      booked_deficit={y: br[y]['booked_deficit_bn'] for y in (2029, 2030, 2040, 2056)},  # the plan as booked, with APP-29
                      debt_pct={y: br[y]['debt_pct_gdp'] for y in (2029, 2030, 2040, 2056)},
                      booked_debt_pct={y: br[y]['booked_debt_bn'] / br[y]['gdp_bn'] * 100 for y in (2029, 2030, 2040, 2056)})
    return res, base


BOOKED_OPTION, BOOKED_PASSAGE = 'D', 4   # DEC-2026-12-01-04: D as a placeholder, revisited with the R24 engine


def booking():
    """The booked placeholder (APP-29): option D, one year of added FY2029 BA enacted in April 2029, its outlays by year."""
    acct = accounts()
    out, ba29 = {}, 0.0
    for g, p in OPTIONS[BOOKED_OPTION]['pct'].items():
        ba = {2029: p * sum(acct[(2029, t)][0] for t, _ in GROUPS[g]['tins'])}
        ba29 += ba[2029]
        for y, v in outlays(ba, GROUPS[g]['spend'], BOOKED_PASSAGE, [2029]).items():
            out[y] = out.get(y, 0) + v
    return dict(ba_fy2029_bn=ba29, outlays_bn=dict(sorted(out.items())))


def acct_growth(acct, group):
    a = sum(acct.get((2036, t), (0, 0))[0] for t, _ in group['tins'])
    b = sum(acct.get((2035, t), (0, 0))[0] for t, _ in group['tins'])
    return a / b if b else 1.0


def context():
    acct = accounts()
    nd = lambda y: sum(v[0] for (yy, _), v in acct.items() if yy == y)
    lines = {g: [(t, name, acct[(2029, t)][0]) for t, name in v['tins']] for g, v in GROUPS.items()}
    return dict(nondefense_ba={y: nd(y) for y in (2026, 2028, 2029)}, lines=lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--json', type=Path)
    args = ap.parse_args()
    ctx = context()
    print('Nondefense discretionary BA ($B):', {y: round(v, 1) for y, v in ctx['nondefense_ba'].items()})
    for g, ls in ctx['lines'].items():
        print(f"\n{GROUPS[g]['label']}: FY2029 baseline BA ${sum(x[2] for x in ls):.1f}B")
        for t, name, v in ls:
            print(f'  {t}  {name}: {v:.2f}')
    out = {}
    for name, kw in (('april_one_year', dict(passage=4)), ('february_one_year', dict(passage=2)),
                     ('april_continued', dict(passage=4, continued=True))):
        res, _ = price(**kw)
        out[name] = res
        print(f'\n{name}\n| Option | FY2029 BA | Outlays FY2029 | FY2030 | FY2031 | Deficit FY2029 | FY2030 | FY2040 | FY2056 | Debt FY2029 | FY2030 | FY2040 | FY2056 |')
        b = res['A']
        print('| Booked | | | | | ' + ' | '.join(f"{b['booked_deficit'][y]:,.1f}" for y in (2029, 2030, 2040, 2056)) + ' | ' +
              ' | '.join(f"{b['booked_debt_pct'][y]:.2f}" for y in (2029, 2030, 2040, 2056)) + ' |')
        for k, r in res.items():
            print(f"| {k} | {r['ba_fy2029']:.1f} | " + ' | '.join(f"{r['outlays'][y]:.1f}" for y in (2029, 2030, 2031)) + ' | ' +
                  ' | '.join(f"{r['deficit'][y]:,.1f}" for y in (2029, 2030, 2040, 2056)) + ' | ' +
                  ' | '.join(f"{r['debt_pct'][y]:.2f}" for y in (2029, 2030, 2040, 2056)) + f" | total outlays {r['outlays_total']:.1f}")
    if args.json:
        args.json.write_text(json.dumps(dict(context=ctx, results=out), indent=1, default=str) + '\n')


if __name__ == '__main__':
    main()
