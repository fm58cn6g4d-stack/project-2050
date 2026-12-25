"""What-if: the debt effect of option C, line by line (BAAJA in every case, the clean standard on sales, payments following the model after FY2040).

Role: the check behind the figures Espen saw on December 24, 2026, kept so the booking run can be compared with it. It books nothing. It
applies changes to the budget model's booked case (`build_case`, case `mixed`), not the full booking pipeline. Run it on a build made
BEFORE option C is booked (on main at b64306d7, FY2056 debt 100.945%), after `run-all.sh` has written `build/`:

    python3 dossiers/clean-power/regional/baaja_debt_check.py

It compares MOD-energy 0.4.0's `results.json` with 0.3.0's case `decided`, whose yearly figures are kept below.
"""
import copy, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'models/tools'), str(ROOT / 'models/tools/financing-protection'), str(ROOT / 'models/bookings')]
import packages as K  # noqa: E402
import clean_power_booking as cb  # noqa: E402

OFFSET, W, TAIL = 0.244, range(2030, 2040), range(2040, 2057)
OLD = {'c1': {'2031': 57.59,
        '2032': 71.12,
        '2033': 97.52,
        '2034': 121.02,
        '2035': 141.33,
        '2036': 158.89,
        '2037': 174.14,
        '2038': 173.28,
        '2039': 172.23,
        '2040': 171.13,
        '2041': 170.37,
        '2042': 172.17,
        '2043': 183.3,
        '2044': 191.91,
        '2045': 197.14,
        '2046': 202.15,
        '2047': 207.31,
        '2048': 212.59,
        '2049': 217.91,
        '2050': 223.15},
 'credits': {'2030': 85.21,
             '2031': 99.47,
             '2032': 124.66,
             '2033': 128.45,
             '2034': 127.44,
             '2035': 92.85,
             '2036': 98.47,
             '2037': 95.68,
             '2038': 82.41,
             '2039': 87.86,
             '2040': 65.66,
             '2041': 59.36,
             '2042': 50.53,
             '2043': 27.98,
             '2044': 14.94,
             '2045': 9.51,
             '2046': 4.66,
             '2047': 0.0,
             '2048': 0.0,
             '2049': 0.0,
             '2050': 0.0},
 'r1': {'2030': 6.46, '2031': 1.27, '2032': 0.64, '2033': 0.67, '2034': 0.71, '2035': 0.75, '2036': 0.2, '2037': 0.26}}   # MOD-energy 0.3.0, case decided, nominal $B by year: credits, carbon price receipts, CLI-1R1
R1 = {2030: 6.63, 2031: 0.45, 2032: 0.46, 2033: 0.47, 2034: 0.48, 2035: 0.49, 2036: 0.5, 2037: 0.51}   # CLI-1R1 on 0.4.0


def main():
    P = json.loads((ROOT / 'models/tools/energy/results.json').read_text())['provisions']
    new = lambda pid, y: abs(P[pid]['by_year'][str(min(y, 2050))])  # noqa: E731
    f, b, old, u = K.m.load()
    row = {r['id']: r for r in old['rows']}
    bk = lambda i, y: row[i]['gf'].get(str(y), 0.0)  # noqa: E731
    g = f.growth_index(b, 'gdp')

    def debt(changes):
        m = copy.deepcopy(old)
        rows = {r['id']: r for r in m['rows']}
        for ch in changes:
            for i, path in ch.items():
                for y, v in path.items():
                    for q in ('gf', 'uni'):
                        rows[i][q][str(y)] = rows[i][q].get(str(y), 0.0) + v
        r = {x['year']: x['debt_gdp'] for x in K.m.build_case('mixed', f, b, m, u)['rows']}
        return [r[y] for y in (2040, 2050, 2056)]

    pay = {y: -new('CLI-3A.02', y) * (g[y] / g[2050] if y > 2050 else 1) - bk('C3A', y) for y in [*W, *TAIL]}
    payments = {'C3A': pay, 'CXA': {y: -OFFSET * v for y, v in pay.items()}}
    k = sum(bk('CLI-1', y) for y in W) / sum(OLD['credits'][str(y)] for y in W)          # the booking's level against the model's
    credits = {'CLI-1': {y: k * (new('CLI-1A-model', y) - OLD['credits'][str(y)]) for y in range(2030, 2051)}}
    rq = lambda y: new('CLI-4R.01', y) if y < 2041 else new('CLI-4R.01', 2040) * g[y] / g[2040]  # noqa: E731
    small = {'CLI-4R': {y: rq(y) - bk('CLI-4R', y) for y in [*W, *TAIL]}, 'CLI-1R1': {y: v - OLD['r1'][str(y)] for y, v in R1.items()}}
    c1 = dict(cb.path_module().compute()['c1'])
    c1.update({y: -bk('C1T', y) / 0.2 for y in TAIL})
    d = {y: c1[y] * (new('REV-C1A', y) / OLD['c1'][str(min(y, 2050))] - 1) for y in range(2031, 2057)}      # change in receipts
    carbon = {'CX': {y: OFFSET * v for y, v in d.items()}, 'CLI-5': {y: -0.2 * v for y, v in d.items() if y < 2040},
              'C1T': {y: -0.2 * v for y, v in d.items() if y >= 2040}}
    base = debt([])
    print('%-52s %8s %8s %8s' % ('Debt, % of GDP', 'FY2040', 'FY2050', 'FY2056'))
    for name, ch in (('Booked', []), ('Payments and their offset', [payments]), ('+ clean-energy credits (CLI-1), to FY2050', [payments, credits]),
                     ('+ retrofit and R1 credits', [payments, credits, small]), ('+ carbon price, its offset and transition share', [payments, credits, small, carbon])):
        print('%-52s %8.2f %8.2f %8.2f   (%+.2f at FY2056)' % (name, *debt(ch), debt(ch)[2] - base[2]))


if __name__ == '__main__':
    main()
