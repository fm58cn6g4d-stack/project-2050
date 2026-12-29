"""Which coal plants CLI-11.07's refinancing loans should reach, when a plant switches to gas instead of shutting.

Role: the energy model runs behind memo 11 (../memos/11-coal-closing-dates.md). It books nothing and changes no committed file.
Usage, from the repository root:  python3 dossiers/clean-power/regional/coal_loan_options.py

It runs a copy of the energy model's engine (MOD-energy 0.5.0) in a temporary folder. The copy adds a list of every closing (year,
owner, whether the plant switched, whether it got a loan) and one test rule: a loan that asks a switching plant to stop burning gas
by a set year. An owner then takes the loan if the switch still pays with that end date; otherwise the owner switches without a loan.
Switched plants that took the loan close at the end date; the rest keep running.
"""
import collections, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
E = ROOT / 'models/tools/energy'
sys.path.insert(0, str(E))
import coal_owners as co  # noqa: E402
import coal_timing_check as t  # noqa: E402  (the guarantee's arithmetic; needs build/ from run-all.sh)
import model as m  # noqa: E402

PATCH = [
    ('const switches = u => {', 'const switches = (u, ge = gasEnd) => {'),
    ('n = Math.min(R.convLife, gasEnd - y - R.notice)', 'n = Math.min(R.convLife, ge - y - R.notice)'),
    ("const willSwitch = switches(u) > 0, refi = c.refi && u.kind !== 'merchant' && (R.refiSwitch || !willSwitch) ? R.refiShift : 0;",
     "const willSwitch = switches(u) > 0, okEnd = R.loanEnd ? !willSwitch || switches(u, R.loanEnd) > 0 : true, "
     "refi = c.refi && u.kind !== 'merchant' && okEnd && (R.refiSwitch || !willSwitch) ? R.refiShift : 0; u.okEnd = okEnd;"),
    ('const cx = switches(u); u.mw -= g;',
     "const cx = switches(u); (out.ev = out.ev || []).push([y + 1, u.kind, g / 1000, cx ? 1 : 0, c.refi && u.kind !== 'merchant' && (cx ? R.refiSwitch && u.okEnd : true) ? 1 : 0, why]); u.mw -= g; "
     "if (R.loanEnd && cx && c.refi && u.kind !== 'merchant' && R.refiSwitch && u.okEnd) { out.endGw = (out.endGw || 0) + g / 1000; out.endHeat = (out.endHeat || 0) + g / 1000 * u.hr * 1.05; }"),
    ('if (pol.gasEnd && y + 1 >= pol.gasEnd) {',
     "if (CR.loanEnd) { S.cgEnd = (S.cgEnd || 0) + (nc.endGw || 0); S.cgEndHeat = (S.cgEndHeat || 0) + (nc.endHeat || 0); "
     "if (y + 1 >= CR.loanEnd && S.cgEnd > 0) { const keep = S.cg - S.cgEnd; if (keep > 1e-9) S.cgHr = (S.cg * S.cgHr - S.cgEndHeat) / keep; "
     "capNew -= S.cgEnd * w.fom.coal * 0.67 / 1000; S.cg = Math.max(0, keep); S.cgEnd = 0; S.cgEndHeat = 0; } }\n"
     "        if (pol.gasEnd && y + 1 >= pol.gasEnd) {"),
]
PER_KW = dict(low=250, central=400, high=650)       # $ still owed a kW (coal_spread_cost.py)
SUBSIDY = dict(low=0.0, central=0.0055, high=0.02)  # share of the loan (the same)
GONE = 0.7                                          # part of the debt that is for coal equipment a switching plant shuts: judgment, tested at 0.4 and 1


def engine(tmp):
    d = Path(tmp)
    shutil.copytree(E / 'engine', d / 'energy/engine'); shutil.copy(E / 'engine.js', d / 'energy/engine.js')
    (d / 'carbon').mkdir(); shutil.copy(ROOT / 'models/tools/carbon/cfd-cex-2024.json', d / 'carbon')
    p = d / 'energy/engine/cfd-model.js'; s = p.read_text(encoding='utf-8')
    for a, b in PATCH:
        assert s.count(a) == 1, f'the engine has changed; update this script: {a[:60]}'
        s = s.replace(a, b)
    p.write_text(s, encoding='utf-8')
    return d / 'energy/engine.js'


def run(js, rules=None, policy=None, price=None):
    cfg = m.config(); case = next(c for c in cfg['cases'] if c['id'] == 'decided')
    case = {k: v for k, v in case.items() if k not in ('mc', 'households')}
    case['policy'] = dict(case['policy'], **(policy or {}))
    if price is not None:
        case['price'] = price
    w = dict(cfg['world'], coalUnits=co.world(m.A, **(rules or {})))
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
        json.dump(dict(cases=[case], mcDraws=0, mcSeed=1, world=w, keep=['coalOwners']), f)
    try:
        out = subprocess.run(['node', str(js), f.name], check=True, capture_output=True, text=True).stdout
    finally:
        os.unlink(f.name)
    return {r['year']: r for r in json.loads(out)['cases']['decided']}


def closings():
    """The decided set's coal closings, GW by the first year without the plant, and utilities' part of 2040's (clean_power_path.py's CLOSINGS)."""
    with tempfile.TemporaryDirectory() as tmp:
        s = summary(run(engine(tmp)))
    return {y: round(v, 2) for y, v in s['by'].items()}, round(s['last_ut'], 2)


def summary(r):
    ev = [x for y in r for x in ((r[y].get('coalOwners') or {}).get('ev') or []) if x[0] >= 2030]
    g = lambda f: sum(x[2] for x in ev if f(x))  # noqa: E731
    ut = lambda x: x[1] != 'merchant'  # noqa: E731
    by = collections.Counter()
    for x in ev:
        by[x[0]] += x[2]
    lent = {y: g(lambda x: x[0] == y and x[4] and not x[3]) + GONE * g(lambda x: x[0] == y and x[4] and x[3]) for y in range(2030, 2041)}
    return dict(lent=lent, switch=g(lambda x: x[3]), switch_ut=g(lambda x: x[3] and ut(x)), shut_loan=g(lambda x: x[4] and not x[3]), sw_loan=g(lambda x: x[4] and x[3]),
                last=g(lambda x: x[0] == 2040), last_ut=g(lambda x: x[0] == 2040 and ut(x)), last_sw=g(lambda x: x[0] == 2040 and x[3]), sw_by={y: sum(x[2] for x in ev if x[3] and x[0] == y) for y in range(2030, 2041)}, by=dict(sorted(by.items())))


def jobs(by, keep=1.0, sw=None):
    """Workers who lose jobs, by year, and the guarantee's cost ($ billion): the booked count with its plant workers moved from 2030-34 to these closings.
    by: GW by the first year without the plant. keep: share of jobs lost where a plant switches to gas (sw: GW of switches by year)."""
    gw = {y: by.get(y, 0) - (1 - keep) * (sw or {}).get(y, 0) for y in t.YEARS}
    p = {y: t.BOOKED[y] - (t.PLANT / 5 if y <= 2034 else 0) + gw[y] * 1e3 * 0.18 * 1.25 for y in t.YEARS}
    return p, t.cost(p)


def show(name, by, sw):
    for keep in (1.0, 0.0):
        p, k = jobs(by, keep, sw); n = lambda d, a, z: sum(d[y] for y in range(a, z + 1))  # noqa: E731
        print(f'   {name}; jobs at gas switches {"lost" if keep else "kept"}: workers 2030-34 {n(p, 2030, 2034):,.0f}, 2035-37 {n(p, 2035, 2037):,.0f}, 2038-39 {n(p, 2038, 2039):,.0f}, 2040 {p[2040]:,.0f}; '
              f'cost FY2030-39 {n(k, 2030, 2039):.1f}, FY2040 {k[2040]:.1f}, FY2030-50 {n(k, 2030, 2050):.1f}')


def main():
    with tempfile.TemporaryDirectory() as tmp:
        js = engine(tmp)
        none = {str(y): 0.0 for y in range(2025, 2061)}
        V = [('no loans at all', {}, {'coalRefi': False}), ('1. switchers do not qualify', dict(refiSwitch=False), {}), ('2. they qualify, coal equipment only', {}, {}),
             ('3a. they qualify if gas ends by 2045', dict(loanEnd=2045), {}), ('3b. they qualify if gas ends by 2040', dict(loanEnd=2040), {})]
        res = {n: run(js, a, b) for n, a, b in V}
        for n, r in res.items():
            s = summary(r); print(n)
            print('   GW: switch %.1f (utility, co-op, public %.1f); loans to plants that shut %.1f, that switch %.1f; close in 2040 %.1f (utility %.1f; switch %.1f)' % tuple(s[k] for k in ('switch', 'switch_ut', 'shut_loan', 'sw_loan', 'last', 'last_ut', 'last_sw')))
            print('   closings by year', {y: round(v, 1) for y, v in s['by'].items()}, '| coal open', {y: round(r[y]['cap']['coal']) for y in (2030, 2035, 2037, 2039)})
            for k in PER_KW:
                g = [GONE] if k == 'central' else [0.4 if k == 'low' else 1.0]
                loan = (s['shut_loan'] + s['sw_loan'] * g[0]) * PER_KW[k] / 1e3
                print(f'   {k}: loans ${loan:.1f}B, federal cost ${loan * SUBSIDY[k]:.2f}B, a tenth ${loan / 10:.1f}B')
            q, n20 = 0.0425, 20; pay = q / (1 - (1 + q) ** -n20)
            owed = {y: sum(v * PER_KW['central'] / 1e3 * max(0.0, (1 + q) ** (y - k) - pay * ((1 + q) ** (y - k) - 1) / q) for k, v in s['lent'].items() if 0 <= y - k < n20) for y in (2035, 2040, 2045, 2056)}
            print('   loans still owed, central, $B', {y: round(v, 1) for y, v in owed.items()})
            print('   retail', {y: round(r[y]['retail'], 2) for y in (2030, 2035, 2040, 2045)}, '| power CO2', {y: round(r[y]['power']) for y in (2030, 2035, 2039, 2040, 2045)}, '2031-45', round(sum(r[y]['power'] for y in range(2031, 2046))))
            print('   switched plants open, GW', {y: round(r[y]['cap']['cg'], 1) for y in (2039, 2040, 2041, 2044, 2045, 2046, 2050)}, '| gas turbines and engines, all', {y: round(r[y]['cap']['ct'], 1) for y in (2039, 2041, 2044, 2046, 2050)}, '| retail 2050', round(r[2050]['retail'], 2))
        print('Jobs, on version 2')
        s = summary(res['2. they qualify, coal equipment only']); by = s['by']
        b0, k0 = dict(t.BOOKED), t.cost(t.BOOKED)
        print('   booked: workers', {y: round(v) for y, v in b0.items()}, 'cost FY2030-39 %.1f, FY2040 %.1f, FY2030-50 %.1f' % (sum(k0[y] for y in range(2030, 2040)), k0[2040], sum(k0[y] for y in range(2030, 2051))))
        show('no dates', by, s['sw_by'])
        for part, nm in ((0.5, 'half of utilities take a date'), (1.0, 'all utilities take a date')):
            m_ = s['last_ut'] * part; d = dict(by); d[2040] -= m_
            for y in range(2034, 2041):  # closed at the end of 2033 to 2039: the jobs end in the next year
                d[y] = d.get(y, 0) + m_ / 7
            show(nm, d, s['sw_by'])
        pay = lambda q, n: q / (1 - (1 + q) ** -n)  # noqa: E731
        for q in (0.08, 0.09, 0.10):
            print(f'   customers: a utility return of {q:.0%} before tax against 4.25%, 20 years: ${1000 * (pay(q, 20) - pay(0.0425, 20)):.0f}M less a year for each $1B refinanced')
        print('How much switched plants run (share of the year), and power CO2 (Mt)')
        P = [('both rules', {}, None), ('no carbon price', {}, none), ('no clean standard', {'ces': None}, None), ('neither', {'ces': None}, none)]
        for n, p, price in P:
            r = run(js, {}, p, price); s = summary(r)
            print(f'   {n:18}', {y: '%.1f%%' % (100 * r[y]['gen'].get('cg', 0) / (r[y]['cap']['cg'] * 8.76)) for y in (2030, 2033, 2035, 2040, 2045)}, 'CO2', {y: round(r[y]['power']) for y in (2030, 2035, 2040, 2045)},
                  'price', r[2035]['price'], 'switch %.0f GW' % s['switch'])

        print('Without the price and the standard, power CO2 2031-50 (Mt)')
        for n, ru in (('2. no end date', {}), ('3a. gas ends by 2045', dict(loanEnd=2045)), ('3b. gas ends by 2040', dict(loanEnd=2040))):
            r = run(js, ru, {'ces': None}, none); s = summary(r)
            print(f'   {n:22}', round(sum(r[y]['power'] for y in range(2031, 2051))), 'switch %.1f, with a loan %.1f' % (s['switch'], s['sw_loan']), 'open', {y: round(r[y]['cap']['cg'], 1) for y in (2039, 2040, 2045, 2050)})


if __name__ == '__main__':
    main()
