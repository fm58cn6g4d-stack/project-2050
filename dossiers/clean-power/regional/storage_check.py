#!/usr/bin/env python3
"""Why does the national energy model (MOD-energy) build so much storage, and what changes if that is corrected?

Role: a test beside the model for dossiers/clean-power/regional. It books nothing and changes no model file: it copies the
engine to a temporary folder, adds two switches to the copy, and runs the plan and current law with and without them.
Usage (from anywhere): python3 storage_check.py           # writes storage.md next to this file
                       python3 storage_check.py --check   # fails if storage.md is stale
Standard library and node only; about 5 seconds.
"""
import os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'models', 'tools'))
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.join(TOOLS, 'energy'), os.path.join(TOOLS, 'delivery')]
import model as m, baaja_run as br  # noqa: E402

# Plants that exist but are missing from the engine's count of firm capacity (GW). Sources: EIA-930 hourly files for 2025 (SRC-4644) and
# EIA-860M, November 2026 (SRC-4645); the credits are the engine's own for the nearest plant type (0.9 turbines, 0.85 long batteries).
HYDRO_SEEN = 40.2 + 6.7 + 0.4      # average output in 2025's 50 hours of highest demand net of wind and solar: hydro, other fuels, geothermal
HYDRO_ENGINE = 279 / 8.76          # the engine counts hydro and other small plants at their yearly average
PUMPED, OIL = 23.1, 26.3           # net summer capacity; neither is in the engine's fleet
MISSING = round(HYDRO_SEEN - HYDRO_ENGINE + .85 * PUMPED + .9 * OIL)
# Demand response the same count leaves out: summer 2026, U.S. areas without Texas, NERC's 2025 Long-Term Reliability Assessment (SRC-4415)
DR = round(8.280 + 2.138 + .623 + .989 + 8.184 + 2.818 + 1.608 + 3.345 + 1.358 + .670 + .756 + .030 + .287 + .237)
PEAK_ACTUAL = 759                  # EIA, July 29, 2025 (Lower 48 hourly peak; Today in Energy, August 5, 2025)
BATT = {2025: 44.1, 2026: 57.6}   # batteries operating at year end, and in November 2026 (EIA-860M)
DUE_2026 = 5.4                     # planned to open before the end of 2026 (EIA-860M)

def patched(tmp):
    """A copy of the engine with one switch: firmX, GW of firm capacity added to next year's plan. The run stops if the engine's text has moved."""
    shutil.copytree(os.path.join(TOOLS, 'energy', 'engine'), os.path.join(tmp, 'energy', 'engine'))
    shutil.copy(os.path.join(TOOLS, 'energy', 'engine.js'), os.path.join(tmp, 'energy'))
    os.makedirs(os.path.join(tmp, 'carbon')); shutil.copy(os.path.join(TOOLS, 'carbon', 'cfd-cex-2024.json'), os.path.join(tmp, 'carbon'))
    f = os.path.join(tmp, 'energy', 'engine', 'cfd-model.js'); s = open(f, encoding='utf-8').read()
    a = '+ S.stor * d.stC + mSt * stCN + S.ldes * 0.9;'
    assert s.count(a) == 1, 'the engine changed: update storage_check.py'
    open(f, 'w', encoding='utf-8').write(s.replace(a, a[:-1] + ' + (w.firmX || 0);'))

NORULE = dict(stCurt=dict(c0=1, a=0, max=0))      # the engine's own option, set so that solar brings no storage with it
WAYS = [('asis', 'As it is', {}), ('norule', 'Solar rule off', NORULE), ('fix', 'Missing plants counted', dict(firmX=MISSING)),
        ('fixdr', 'Missing plants and demand response counted', dict(firmX=MISSING + DR)), ('fixnorule', 'Missing plants counted, solar rule off', dict(NORULE, firmX=MISSING))]

def run():
    L, _ = m.scenarios(); cs = {c[0]: c for c in br.cases()}
    demand = dict(m.WORLD, txDemand=br.tx_demand(), **br.demand_world())
    base = [('L_plan', 'The plan, with BAAJA and responsive demand (`decided_L`)', cs['decided_L'][2], m.PRICE, demand), ('L_cl', 'Current law, same setting (`cl_L`)', cs['cl_L'][2], None, demand),
            ('rec_plan', "The plan, the model's results of record (`decided`)", L[-1][2], m.PRICE, m.WORLD), ('rec_cl', 'Current law, results of record (`cl`)', L[0][2], None, m.WORLD)]
    cases = [dict(id=f'{b}|{k}', label=lab, price=pr, policy={a: z for a, z in p.items() if a != '_world'}, world=dict(w, **x)) for b, lab, p, pr, w in base for k, _, x in WAYS]
    tmp, home = tempfile.mkdtemp(), m.HERE
    try:
        patched(tmp); m.HERE = os.path.join(tmp, 'energy')
        rows = m.run_engine(dict(cases=cases, mcDraws=0, mcSeed=1, world={}, keep=['creditsPower', 'unserved']))['cases']
        m.HERE = home      # the unpatched engine must give the same answer when the switch is off
        same = m.run_engine(dict(cases=[c for c in cases if c['id'].endswith('|asis')], mcDraws=0, mcSeed=1, world={}, keep=['creditsPower', 'unserved']))['cases']
        assert all(rows[k] == same[k] for k in same), 'the copy does not reproduce the model'
    finally:
        m.HERE = home; shutil.rmtree(tmp)
    return base, rows

def report():
    base, rows = run(); by = {k: {r['year']: r for r in v} for k, v in rows.items()}
    A = {k: m.accounts(v) for k, v in rows.items()}
    st = lambda k, y: by[k][y]['cap']['stor']
    dec = lambda k, f: sum(f(k, y) for y in range(2030, 2040))
    cred = lambda k: dec(k, lambda k, y: A[k][y]['credits']); c1 = lambda k: dec(k, lambda k, y: A[k][y]['c1']); acp = lambda k: dec(k, lambda k, y: A[k][y]['acp'])
    r25 = by['L_plan|asis'][2025]; c = r25['cap']; peak = r25['G'] / 8.76 * 1.5
    firm = c['nuc'] * .92 + r25['gen']['hydro'] / 8.76 + c['coal'] * .8 + c['cc'] * .87 + c['ct'] * .9 + c['wind'] * .12 + c['solar'] * max(.04, min(.35, .35 - 1.2 * c['solE'] / r25['G'])) + c['stor'] * .6
    w = ['# Storage in the national energy model: what drives it', '',
         '*Generated by `storage_check.py`; do not edit by hand. A test beside `MOD-energy`: it changes no model file and books nothing.*', '',
         '## The cause', '',
         f"The model's 2025 peak is right: {peak:.0f} GW, against {PEAK_ACTUAL} measured. With its 13% reserve it wants {peak * 1.13:.0f} GW of dependable capacity and counts only {firm:.0f}, so it starts {peak * 1.13 - firm:.0f} GW short. "
         "It fills that gap mostly with batteries, because it limits how fast gas turbines can be built. The gap isn't real. About the same amount of existing capacity is missing from its count:", '',
         '| Missing from the count | GW | Basis |', '| --- | --- | --- |',
         f"| Hydro and small plants at peak | {HYDRO_SEEN - HYDRO_ENGINE:.0f} | They averaged {HYDRO_SEEN:.0f} GW in 2025's 50 hardest hours (EIA-930); the model counts their yearly average, {HYDRO_ENGINE:.0f} |",
         f"| Pumped storage | {.85 * PUMPED:.0f} | {PUMPED} GW exist (EIA-860M), counted at 85% |", f"| Oil-fired plants | {.9 * OIL:.0f} | {OIL} GW exist (EIA-860M), counted at 90% |",
         f"| **Total** | **{MISSING}** | |", f"| Demand response (tested separately) | {DR} | Summer 2026, without Texas (NERC, SRC-4415) |", '',
         '## The check against real batteries', '', f"Batteries operating at the end of 2025: {BATT[2025]} GW. In November 2026: {BATT[2026]}, with {DUE_2026} more due by year end (EIA-860M).", '',
         '| Batteries at the end of 2026, GW | As it is | Missing plants counted | Real |', '| --- | --- | --- | --- |']
    for b, lab, *_ in base: w.append(f"| {lab} | {st(b + '|asis', 2026):.0f} | {st(b + '|fix', 2026):.0f} | about {BATT[2026] + DUE_2026:.0f} |")
    w += ['', '## What changes', '', 'Money is nominal, FY2030-39. Prices are 2025 cents a kWh.', '']
    for b, lab, *_ in base:
        plan = b.endswith('plan')
        w += [f'**{lab}**', '', '| Run | Storage 2030 / 2035 / 2040, GW | Gas plants 2035 | Clean power 2030 / 2035 / 2040 | Energy CO2 2035, Mt | Retail price 2030 / 2035 |' + (' Credits, $B | Carbon price receipts, $B | Standard\'s payments, $B |' if plan else ''),
              '| --- | --- | --- | --- | --- | --- |' + (' --- | --- | --- |' if plan else '')]
        for k, wl, _ in WAYS:
            i = f'{b}|{k}'; R = by[i]
            w.append(f"| {wl} | {st(i, 2030):.0f} / {st(i, 2035):.0f} / {st(i, 2040):.0f} | {R[2035]['cap']['cc'] + R[2035]['cap']['ct']:.0f} | " + ' / '.join(f"{100 * R[y]['cleanShare']:.1f}%" for y in (2030, 2035, 2040))
                     + f" | {R[2035]['energy']:,.0f} | {R[2030]['retail']:.2f} / {R[2035]['retail']:.2f} |" + (f' {cred(i):,.0f} | {c1(i):,.0f} | {acp(i):,.0f} |' if plan else ''))
        w.append('')
    w += [f"No run leaves load unserved ({sum(r['unserved'] for v in rows.values() for r in v):.0f} TWh in all). With the switch off, the copy reproduces the model exactly; the script stops if it doesn't."]
    return '\n'.join(w) + '\n'

if __name__ == '__main__':
    out, path = report(), os.path.join(HERE, 'storage.md')
    if '--check' in sys.argv: sys.exit(0 if open(path, encoding='utf-8').read() == out else 'storage.md is stale: run storage_check.py')
    open(path, 'w', encoding='utf-8').write(out); print(out)
