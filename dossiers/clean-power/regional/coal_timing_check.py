"""What-if: the transition guarantee (CLI-11) if coal plants close when the grid simulator says, not when the energy model does.

Role: a test of timing for coal-timing.md in this folder. It books nothing. Everything but the year of closure stays as booked: the same
82,000 workers over 2030-40 (70,000 of them in 2030-34), the same pay, take-up and place payments (`clean_power_path.py`, part 5).
Usage, after run-all.sh has written build/:  python3 dossiers/clean-power/regional/coal_timing_check.py
"""
import copy, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'models/tools'), str(ROOT / 'models/tools/financing-protection'), str(ROOT / 'dossiers/clean-power/tools')]
import packages as K  # noqa: E402
import clean_power_path as c  # noqa: E402

# MOD-grid 0.5.0, the adopted plan: coal plants open at the end of the year, GW (its session's table, December 25, 2026). 2036, 2038 and 2039 are not
# model years. 2030's own closures are not in the table, so none are counted for 2030.
OPEN = {2030: 139.4, 2031: 137.1, 2032: 113.4, 2033: 102.8, 2034: 96.5, 2035: 94.7, 2037: 93.3, 2040: 0.0}
YEARS, LAST = range(2030, 2041), range(2030, 2057)
BOOKED = dict(c.PROFILE_BEFORE)         # as booked when this test was made, before memo 11 moved the plant workers
PLANT = round(139.4e3 * 0.18 * 1.25)      # plant workers: 0.18 a MW, plus a quarter for contractors (clean_power_path.py's own arithmetic)


def closed(late):
    """Share of the coal open in 2030 that closes in each year. late: the last 93 GW all in 2040; otherwise spread over 2038-40."""
    d = {y: 0.0 for y in YEARS}
    ys = sorted(OPEN)
    for a, b in zip(ys, ys[1:]):
        into = [b] if (b == 2040 and late) else range(a + 1, b + 1)
        for y in into:
            d[y] += (OPEN[a] - OPEN[b]) / len(into) / OPEN[2030]
    return d


def profile(moved, late):
    """The booked count of workers, with `moved` of the 2030-34 coal workers shifted to the simulator's closure years."""
    s = closed(late)
    keep = {y: BOOKED[y] - (moved / 5 if y <= 2034 else 0) for y in YEARS}
    return {y: keep[y] + moved * s[y] for y in YEARS}


def cost(p):
    """memo7()'s arithmetic, carried to 2056 with no closures after 2040 ($ billion)."""
    out = {}
    for y in LAST:
        pay = 0.5 * (c.guarantee_per_cohort(p.get(y, 0)) + c.guarantee_per_cohort(p.get(y - 1, 0))) * 1.03 ** (y - 2030)
        place = sum(c.G['tax_per_year'] * n / 8000 * max(0.0, 1 - 0.1 * (y - k)) for k, n in p.items() if k <= y) * 1.02 ** (y - 2030)
        out[y] = pay + place + (0.25 / 10 if y <= 2039 else 0.0)
    return out


def main():
    base = cost(BOOKED)
    m7 = c.memo7(BOOKED, refi_total=0.25)
    assert all(abs(base[y] - m7[y]) < 1e-9 for y in YEARS), 'the copy of memo7() has drifted'
    f, b, old, u = K.m.load()

    def debt(d):
        m = copy.deepcopy(old)
        row = next(r for r in m['rows'] if r['id'] == 'CLI-11')
        for y, v in d.items():
            for q in ('gf', 'uni'):
                row[q][str(y)] = row[q].get(str(y), 0.0) + v
        r = {x['year']: x['debt_gdp'] for x in K.m.build_case('mixed', f, b, m, u)['rows']}
        return r[2040], r[2056]

    d0 = debt({})
    row = next(r for r in old['rows'] if r['id'] == 'CLI-11')
    bk = {y: row['gf'].get(str(y), 0.0) for y in LAST}      # the booked row: after FY2040 it grows with GDP, it does not run out
    t = lambda k, a, z: sum(k[y] for y in range(a, z + 1))  # noqa: E731
    print(f'plant workers moved: {PLANT:,}; booked debt {d0[0]:.3f}, {d0[1]:.3f}')
    print(f'the booked row: FY2030-39 {t(bk, 2030, 2039):.1f}, FY2040 {bk[2040]:.2f}, FY2041-50 {t(bk, 2041, 2050):.1f}, FY2030-50 {t(bk, 2030, 2050):.1f}, FY2051-56 {t(bk, 2051, 2056):.1f}')
    print('| Case | Workers 2030-34 | 2035-37 | 2038-40 | Cost FY2030-39 | FY2040 | FY2041 | FY2042-50 | FY2030-50 | Peak | Debt FY2040, FY2056 (points): timing alone | replacing the booked row |')
    cases = [('booked closure years', BOOKED)] + [(f'{n}, last closures {"in 2040" if late else "over 2038-40"}', profile(mv, late))
                                    for n, mv in (('plant workers move', PLANT), ('plants and mines move', 70000)) for late in (False, True)]
    for name, p in cases:
        assert abs(sum(p.values()) - sum(BOOKED.values())) < 1
        k = cost(p)
        n = lambda a, z: sum(p[y] for y in range(a, z + 1))  # noqa: E731
        s = lambda a, z: sum(k[y] for y in range(a, z + 1))  # noqa: E731
        q = debt({y: k[y] - base[y] for y in LAST})
        q2 = debt({y: k[y] - bk[y] for y in LAST})
        top = max(k, key=k.get)
        print(f'| {name} | {n(2030, 2034):,.0f} | {n(2035, 2037):,.0f} | {n(2038, 2040):,.0f} | {s(2030, 2039):.1f} | {k[2040]:.1f} | {k[2041]:.1f} | {s(2042, 2050):.1f} | {s(2030, 2050):.1f} '
              f'| {k[top]:.1f} in {top} | {q[0] - d0[0]:+.3f}, {q[1] - d0[1]:+.3f} | {q2[0] - d0[0]:+.3f}, {q2[1] - d0[1]:+.3f} |')


if __name__ == '__main__':
    main()
