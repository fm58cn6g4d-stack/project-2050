"""What it would cost the federal government to spread coal closures over the 2030s (CLI-11.07's refinancing, with dates).

Role: the arithmetic for the coal closing dates memo. It books nothing. Workers and places use coal_timing_check.py's method.
Usage, after run-all.sh has written build/:  python3 dossiers/clean-power/regional/coal_spread_cost.py
"""
import coal_timing_check as t

LATE = t.OPEN[2037]                       # GW the simulator closes only because of the 2040 rule
UTILITY = 0.76                            # utility, co-op and public share of coal with no closing date before 2031 (models/tools/grid/data/coal_units.csv)
YEARS = range(2033, 2040)                 # state approval and notice come first; 2032 is already the simulator's busiest year
BOOK = dict(low=250, central=400, high=650)       # $ a kW still owed at closure. High: the 2020 fleet average (Dennin and Muller 2024, from RMI);
#                                                   central and low allow for ten or more years of further write-down (judgment)
SUBSIDY = dict(low=0.0, central=0.0055, high=0.02)  # share of the loan: OMB's section 1706 rates were -3.92% to +0.55% (FY2025-27); high is judgment
TERM = 20                                 # years, level payments
RATE = 0.0425                             # Treasury rate plus 3/8 point (working assumption)


def fill():
    """GW of late plants closing each year, sized so that all closures together are level over YEARS."""
    own = {y: v * t.OPEN[2030] for y, v in t.closed(False).items() if y < 2038}
    level = (LATE + sum(own.get(y, 0) for y in YEARS)) / len(YEARS)
    return {y: level - own.get(y, 0) for y in YEARS}


def spread(share):
    """Share of 2030 coal closing each year: the simulator's earlier closures, `share` of the late plants on the dates in fill(), the rest over 2038-40."""
    s = t.closed(False)
    f = fill()
    return {y: (s[y] if y < 2038 else 0.0) + (share * f.get(y, 0) + ((1 - share) * LATE / 3 if y >= 2038 else 0)) / t.OPEN[2030] for y in t.YEARS}


def workers(share, moved):
    s = spread(share)
    return {y: t.BOOKED[y] - (moved / 5 if y <= 2034 else 0) + moved * s[y] for y in t.YEARS}


def outstanding(total):
    """Loans still owed at the end of each year, $ billion: lending as plants close, level payments."""
    pay = RATE / (1 - (1 + RATE) ** -TERM)
    out = {}
    for y in range(2033, 2061):
        out[y] = sum(total * fill()[k] / LATE * max(0.0, (1 + RATE) ** (y - k) - pay * ((1 + RATE) ** (y - k) - 1) / RATE) for k in YEARS if 0 <= y - k < TERM)
    return out


def main():
    print('Late plants closing, GW: ' + ', '.join(f'{y} {v:.1f}' for y, v in fill().items()))
    print('Workers and places, $ billion, on the plant-worker and the plant-and-mine-worker cases')
    print('| Case | Workers 2030-34 | 2035-37 | 2038-40 | busiest year | FY2030-39 | FY2040 | FY2030-50 |')
    n = lambda p, a, z: sum(p[y] for y in range(a, z + 1))  # noqa: E731
    for label, moved in (('plant', t.PLANT), ('plant and mine', 70000)):
        for name, p in (('no dates', t.profile(moved, False)), ('utilities only', workers(UTILITY, moved)), ('all late plants', workers(1.0, moved))):
            assert abs(sum(p.values()) - sum(t.BOOKED.values())) < 1
            k = t.cost(p); top = max(p, key=p.get)
            print(f'| {label}: {name} | {n(p, 2030, 2034):,.0f} | {n(p, 2035, 2037):,.0f} | {n(p, 2038, 2040):,.0f} | {p[top]:,.0f} in {top} | {n(k, 2030, 2039):.1f} | {k[2040]:.1f} | {n(k, 2030, 2050):.1f} |')
    print(f'\nRefinancing the {LATE * UTILITY:.0f} GW of late plants that utilities, co-ops and public power own')
    for c in BOOK:
        loan = LATE * UTILITY * BOOK[c] / 1e3
        o = outstanding(loan); top = max(o, key=o.get)
        print(f'{c}: loans ${loan:.0f}B; budget cost at {SUBSIDY[c]:.2%} ${loan * SUBSIDY[c]:.2f}B (booked ${t.c.G["refi_subsidy"]}B); a tenth for workers and places ${loan / 10:.1f}B; '
              f'most owed ${o[top]:.0f}B in {top}; FY2040 ${o[2040]:.0f}B; FY2056 ${o[2056]:.1f}B')
    gw = LATE * (1 - UTILITY)
    print(f'\nClosing payments for {gw:.0f} GW of merchant plants: ' + ', '.join(f'${x} a kW ${gw * x / 1e3:.1f}B' for x in (100, 200, 400)))


if __name__ == '__main__':
    main()
