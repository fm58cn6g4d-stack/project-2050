"""What it would cost the federal government to spread coal closures over the 2030s (CLI-11.07's refinancing, with closing dates).

Role: the arithmetic for memo 11 (../memos/11-coal-closing-dates.md). It books nothing. Workers and places use coal_timing_check.py's method.
Input: late-coal-units.csv, the 175 units MOD-grid 0.5.1 keeps on coal until the 2040 limit under the adopted plan, with the test's closing dates
(the grid simulator session's runs, December 25, 2026; its scripts are at commit 16933fd, models/tools/grid/data/results/coal-dates/).
Usage, after run-all.sh has written build/:  python3 dossiers/clean-power/regional/coal_spread_cost.py
"""
import collections, csv
from pathlib import Path
import coal_timing_check as t

UNITS = list(csv.DictReader(open(Path(__file__).with_name('late-coal-units.csv'), encoding='utf-8')))
OPEN30 = t.OPEN[2030]
# GW that closes on its own in the adopted plan, by the year whose jobs it ends. A unit closing at the end of a year ends jobs in the next one.
OWN = {2031: 2.3, 2032: 23.7, 2033: 10.6, 2034: 6.3, 2035: 1.8, 2036: 0.7, 2037: 0.7, 2039: 7.7}
BOOK = dict(low=250, central=400, high=650)         # $ a kW still owed at closure. High: the 2020 fleet average (Dennin and Muller 2024, from RMI);
#                                                     central and low allow for ten or more years of further write-down (judgment)
SUBSIDY = dict(low=0.0, central=0.0055, high=0.02)  # share of the loan. OMB's section 1706 rates ran from -3.92% to +0.55% (FY2025-27); high is judgment
TERM, RATE = 20, 0.0425                             # years, level payments; Treasury's rate plus 3/8 point (working assumption)


def gw(f=lambda u: True):
    return sum(float(u['mw']) for u in UNITS if f(u)) / 1e3


def utility(u):
    return u['owner'] != 'merchant'


def closes(dated, keep=1.0):
    """GW by the year its jobs end. dated(u): the unit closes on the test's date, otherwise at the end of 2039. keep: jobs lost at a unit that switches to gas."""
    d = collections.Counter(OWN)
    for u in UNITS:
        d[int(u['closes_end_of']) + 1 if dated(u) else 2040] += float(u['mw']) / 1e3 * (keep if u['gas_switch'] == 'y' else 1)
    return d


def workers(d):
    """The booked count, with plant workers moved from 2030-34 to these closures (0.18 a MW plus a quarter for contractors)."""
    return {y: t.BOOKED[y] - (t.PLANT / 5 if y <= 2034 else 0) + d.get(y, 0) * 1e3 * 0.18 * 1.25 for y in t.YEARS}


def outstanding(perkw):
    """Loans still owed at the end of each year, $ billion: lent as utility units close, level payments."""
    pay = RATE / (1 - (1 + RATE) ** -TERM)
    lent = collections.Counter()
    for u in UNITS:
        if utility(u):
            lent[int(u['closes_end_of'])] += float(u['mw']) * perkw / 1e6
    return {y: sum(v * max(0.0, (1 + RATE) ** (y - k) - pay * ((1 + RATE) ** (y - k) - 1) / RATE) for k, v in lent.items() if 0 <= y - k < TERM) for y in range(2033, 2061)}


def main():
    sw = lambda u: u['gas_switch'] == 'y'  # noqa: E731
    print(f'late units {len(UNITS)}, {gw():.1f} GW; switch to gas {gw(sw):.1f}; utility, co-op and public {gw(utility):.1f} ({gw(lambda u: utility(u) and sw(u)):.1f} switch); '
          f'merchant {gw(lambda u: not utility(u)):.1f} ({gw(lambda u: not utility(u) and sw(u)):.1f} switch); own closures check {sum(OWN.values()) + gw():.1f} of {OPEN30}')
    st = collections.Counter()
    for u in UNITS:
        st[u['state']] += float(u['mw']) / 1e3
    print('states: ' + ', '.join(f'{k} {v:.1f}' for k, v in st.most_common(8)))
    print('| Case | jobs at gas switches | Workers 2030-34 | 2035-37 | 2038-39 | 2040 | FY2030-39 | FY2040 | FY2041-50 | FY2030-50 |')
    n = lambda p, a, z: sum(p[y] for y in range(a, z + 1))  # noqa: E731
    for keep in (1.0, 0.0):
        for name, f in (('no dates', lambda u: False), ('utilities', utility), ('utilities, half sign up', None), ('all late units', lambda u: True)):
            if f is None:
                a, b = closes(lambda u: False, keep), closes(utility, keep)
                d = {y: (a.get(y, 0) + b.get(y, 0)) / 2 for y in t.YEARS}
            else:
                d = closes(f, keep)
            p = workers(d); k = t.cost(p)
            print(f'| {name} | {"lost" if keep else "kept"} | {n(p, 2030, 2034):,.0f} | {n(p, 2035, 2037):,.0f} | {n(p, 2038, 2039):,.0f} | {p[2040]:,.0f} | {n(k, 2030, 2039):.1f} | {k[2040]:.1f} | {n(k, 2041, 2050):.1f} | {n(k, 2030, 2050):.1f} |')
    for c in BOOK:
        loan = gw(utility) * BOOK[c] / 1e3
        o = outstanding(BOOK[c]); top = max(o, key=o.get)
        print(f'{c}: loans ${loan:.0f}B (${gw(lambda u: utility(u) and not sw(u)) * BOOK[c] / 1e3:.0f}B if only plants that shut for good qualify); budget cost at {SUBSIDY[c]:.2%} ${loan * SUBSIDY[c]:.2f}B '
              f'(booked ${t.c.G["refi_subsidy"]}B); a tenth ${loan / 10:.1f}B; most owed ${o[top]:.0f}B in {top}; FY2040 ${o[2040]:.0f}B; FY2056 ${o[2056]:.1f}B')
    m = gw(lambda u: not utility(u))
    print(f'closing payments, {m:.1f} GW of merchant units: ' + ', '.join(f'${x} a kW ${m * x / 1e3:.1f}B' for x in (100, 200, 400)))


if __name__ == '__main__':
    main()
