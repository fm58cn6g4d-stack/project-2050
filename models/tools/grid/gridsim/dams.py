"""The four lower Snake River dams: what the Northwest needs when they go. Asked by the Water 2050 work, December 30, 2026; their removal is a workshop scenario, not adopted policy, and the dates are adjustable (OUT). Not part of any main run; books nothing.
Three parts:
  1. what the dams really make in cold, dry weeks (Army Corps hourly record, etl/x5_snake_hourly.py);
  2. one cold, still January week in a dry year, hour by hour in three-hour steps, on the grid the plan has built by 2037, with the dams and without, for several limits on how much power neighbors can send;
  3. the cheapest additions that leave the region no worse off than with the dams, or that close its whole shortage.
Region: Washington, Oregon, Idaho and Montana. The rest of the country runs in the same week, with its own weather.
Water: January 2024, the driest January for these four states' hydropower since 2001 (EIA), and a harder test. Weather: January 2-8, 2017 (coldest) and January 3-9, 2016 (stillest), of the eight winters on file.
  python3 -m gridsim.dams      # writes data/results/dams.json"""
import json, sys, time, numpy as np, pandas as pd
from .base import *
from . import week as K, world as w, lp, sim
SN = pd.read_csv(DATA+'/snake_dams.csv').set_index('key').value.astype(float)
NAMES = ('WA', 'OR', 'ID', 'MT'); NW = [ZI[z] for z in NAMES]; DAMS_MW = 3033.
OUT = {'Lower Granite': 2036, 'Little Goose': 2036, 'Lower Monumental': 2037, 'Ice Harbor': 2037}      # the last summer each stops before: a guess from Water 2050
DRY = np.array([SN[f'hydro_jan2024_{z}'] for z in NAMES])      # average MW, January 2024
TOP = SN['hydro_peak_jan2024']/sum(w.HCAP[i] for i in NW)      # most that hydro gave in any hour of that January, as a share of its size
LOSS = dict(record=(SN['dams_jan2024_avg'], SN['dams_jan2024_max']), study=(2284., 2284.))      # average and top MW lost: as recorded January 12-16, 2024; and the 2022 study's dependable figure, as if held all week (an upper limit)
IMPORT = dict(firm=3750., record=SN['imports_jan2024_max'], lines=np.inf)      # E3 2026's firm imports; the highest hour of January 12-16, 2024; whatever the lines and neighbors allow
WEEKS = {'cold': ('January 2-8, 2017', 2017, 1), 'still': ('January 3-9, 2016', 2016, 2)}
KINDS = ('gasct', 'gascc', 'batt', 'ldes', 'geo', 'wind', 'solar', 'line'); CLEAN = ('batt', 'ldes', 'geo', 'wind', 'solar')
EXT = [i for i, (a, b) in enumerate(zip(LK.ia, LK.ib)) if (a in NW) != (b in NW) and LK.type[i] in ('AC', 'DC')]
H = [None]


class LP(lp.LP):
    """week.py's weekly model, with a limit on imports, and plants and lines to add."""
    def solve(s, **k):
        h = H[0]
        if h is not None: h(s)
        return super().solve(**k)


K.LP = LP


def load_weeks():
    W = np.load(RAW+'/demand_wy_shape.npy', mmap_mode='r'); T = np.stack([temps(y) for y in range(2016, 2024)]); A = dict(load=W, temp=T, **{t: np.load(RAW+f'/cf_{t}.npy', mmap_mode='r') for t in ('wind', 'solar', 'offwind')}); K.WK = dict(K.WK); K.WNAMES = list(K.WNAMES)
    for n, (_, y, d) in WEEKS.items():
        for q, a in A.items(): K.WK[q] = np.concatenate([K.WK[q], np.asarray(a[y-2016][:, d*24:(d+7)*24])[None]])
        K.WK['month'] = np.append(K.WK['month'], MON[d*24]); K.WNAMES.append(n)


def costs(y=2037):
    """$ a MW-year to own each addition, no tax credits, 2025 dollars. A battery holds 4 hours. A line: the shortest today's kind from each neighbor (links.csv), 500 kV, 1,500 MW."""
    a = A['wacc'] if not isinstance(A['wacc'], str) else float(A['wacc']); c = {t: w.capex(t, y)*w.crf(a, w.LIFE[t])+w.FOM[t] for t in ('gasct', 'gascc', 'ldes', 'geo', 'wind', 'solar')}; c['batt'] = (w.capex('batt_p', y)+4*w.capex('batt_e', y))*w.crf(a, 20)+w.FOM['batt_p']
    ln = np.array([((LK.ac_cost_musd[i] if LK.type[i] == 'AC' else LK.dc_cost_musd[i])+.39*1500)/1500*1e6*w.crf(a, 40)*1.01 for i in EXT]); return c, ln


def system(run, y=2037): return K.system(json.load(open(f'{RAW}/runs10/{run}.json')), y)


def inputs(sy, week, loss, dry=1.):
    sh = K.shapes(week)
    if week != 'year': t = K.r3(K.WK['temp'][K.WNAMES.index(week)], 3); sh['av'] = {q: 1-np.interp(t, *FO[PM[q]]) for q in w.AV}; sh['gasx'] = 2.
    q = K.inputs(sy, sh); q['sh'] = sh; q['hy'] = q['hy'].copy(); q['hcap'] = q['hcap'].copy()
    if week == 'year':
        if loss: d = np.array([SN[f'dams_month_{m+1}'] for m in range(12)]); q['hy'][NW[0]] -= d[sh['month']]; q['hcap'][NW[0]] -= DAMS_MW*.9
    else:
        for i, e in zip(NW, DRY*dry): q['hy'][i] = e; q['hcap'][i] = w.HCAP[i]*TOP
        if loss: q['hy'][NW[0]] -= LOSS[loss][0]; q['hcap'][NW[0]] -= LOSS[loss][1]
    return q


def solve(sy, q, imports=np.inf, add=None, limit=None, energy=0., fix=None):
    """One week. add: kinds that may be added; limit: (most unserved GWh, most in any three hours, GW) for the region; energy: TWh a year of clean power the additions must make; fix: additions already made {kind: MW by zone}."""
    T = q['load'].shape[1]; L = EXT; got = {}

    def hook(s):
        N = s.names; B = N['row:bal']; a_, b_ = N['a'][L], N['b'][L]; sign = np.where(np.isin(LK.ib.values[L], NW), 1., -1.)[:, None]; imp = s.rows('imp', (T,), -np.inf, imports-w.IMP[NW][:, q['sh']['month']].sum(0))      # the limit counts Canada too, whose power is already in the region's fixed supply
        s.add(imp[None], a_, sign); s.add(imp[None], b_, -sign)
        if add or fix:
            c, ln = costs(); sh = q['sh']; kinds = add or (); zr = np.arange(4); nz = np.array(NW); one = lambda k: (0. if k not in kinds else np.inf)
            def size(k, n, cost, room=np.inf):
                f = (fix or {}).get(k); v = s.var('N_'+k, (n,), 0. if f is None else f, np.minimum(one(k), room) if f is None else np.asarray(f)+np.minimum(one(k), room), np.maximum(cost, 1.)); got[k] = v; return v
            for k in ('gasct', 'gascc'):
                n = size(k, 4, c[k], np.array([np.inf, 0., np.inf, np.inf])); p = s.var('p_'+k, (4, T), 0, np.inf, .1*q['mc'][K.TT.index(k+'_new')][nz]*3); r = s.rows('r_'+k, (4, T), -np.inf, 0); s.add(r, p, 1.); s.add(r, n[:, None], -sh['av'][k][nz]); s.add(B[nz], p, 1.)      # Oregon law bars new gas plants (ORS 469.413)
            n = size('geo', 4, c['geo'], np.maximum(sim.GEO[nz]-sy['geo'][nz], 0)); s.add(B[nz], n[:, None], .9)
            for k in ('wind', 'solar'): n = size(k, 4, c[k]); s.add(B[nz], n[:, None], sh['new'][k][nz])
            for k, hr, rt in (('batt', 4., A['rte_battery']), ('ldes', 100., .45)):
                n = size(k, 4, c[k]); z = np.sqrt(rt); C, D, E = [s.var(k+x, (4, T), 0, np.inf, .4) for x in 'cde']
                for v, m in ((C, 1.), (D, 1.), (E, hr)): r = s.rows(k+'cap', (4, T), -np.inf, 0); s.add(r, v, 1.); s.add(r, n[:, None], -m)
                r = s.rows(k+'bal', (4, T), 0, 0); s.add(r, E, 1.); s.add(r[:, 1:], E[:, :-1], -1.); s.add(r[:, 0], *((n, -hr) if k == 'ldes' else (E[:, -1], -1.))); s.add(r, C, -3*z); s.add(r, D, 3/z); s.add(B[nz], C, -1.); s.add(B[nz], D, 1.)      # long storage starts the week full
            n = size('line', len(L), ln); f, g = [s.var('l'+x, (len(L), T), 0, np.inf, 1.) for x in 'fg']; ia, ib, ls = LK.ia.values[L], LK.ib.values[L], LK.loss.values[L][:, None]
            for v in (f, g): r = s.rows('lcap', (len(L), T), -np.inf, 0); s.add(r, v, 1.); s.add(r, n[:, None], -1.)
            s.add(B[ia], f, -1.); s.add(B[ib], f, 1-ls); s.add(B[ib], g, -1.); s.add(B[ia], g, 1-ls)      # a new line's power comes on top of the import limit
        if energy: k = s.rows('clean', (1,), energy*1e6/1e3, np.inf); [s.add(k[0], got[t], YIELD[t][NW]/1e3) for t in ('wind', 'solar')]; s.add(k[0], got['geo'], .9*8.76)
        if limit:
            U = [N['u']]+[N[f'u{i}'] for i in range(1, 9)]; k = s.rows('gwh', (1,), -np.inf, limit[0]*1e3/3); h = s.rows('gw', (T,), -np.inf, limit[1]*1e3)
            for u in U: s.add(k[0], u[NW], 1.); s.add(h[None], u[NW], 1.)
            s.c = [np.concatenate(s.c).copy()]; s.c[0][np.concatenate([u[NW].ravel() for u in U])] = 1.      # the limit, not a price, says how much shortage is allowed
    keep = []; H[0] = lambda s: (hook(s), keep.append(s)); r = K.solve(sy, q); H[0] = None; m = keep[0]; u = r['short'][NW].sum(0); sg = np.where(np.isin(LK.ib.values[L], NW), 1., -1.); r['imp'] = sg@r['flow'][L]
    r['added'] = {k: m.x[v] for k, v in got.items()}; r['sum'] = dict(short_gwh=round(u.sum()*3/1e3, 1), short_gw=round(u.max()/1e3, 2), hours=int((u > 20).sum()*3), others_gwh=round((r['short'].sum()-r['short'][NW].sum())*3/1e3, 1), load=round(q['load'][NW].sum(0).mean()/1e3, 1), load_top=round(q['load'][NW].sum(0).max()/1e3, 1), hydro=round(r['hydro'][NW].sum(0).mean()/1e3, 1), wind_solar=round(q['vre'][NW].sum(0).mean()/1e3, 1), imports=round(r['imp'].mean()/1e3, 1), imports_top=round(r['imp'].max()/1e3, 1), status=r['status']); return r


_y = K.shapes('year'); YIELD = {t: _y['new'][t]@_y['wt'] for t in ('wind', 'solar')}      # MWh a year from a new MW, zone by zone
TWH = sum(SN[f'dams_month_{m+1}']*DAYS[m]*24 for m in range(12))/1e6      # what the dams make in an average year
SETS = dict(any=KINDS, nofuel=CLEAN+('line',), noline=('gasct', 'gascc')+CLEAN, clean_noline=CLEAN, lines=('line',), proven=('batt', 'geo', 'wind', 'solar'))


def mix(r):
    o = {k: round(float(r['added'][k].sum())/1e3, 2) for k in r['added'] if r['added'][k].sum() > 5}; c, ln = costs(); cost = sum(r['added'][k].sum()*c[k] for k in r['added'] if k != 'line')+(r['added']['line']@ln if 'line' in r['added'] else 0); where = {k: {n: round(float(x)/1e3, 2) for n, x in zip(NAMES if k != 'line' else [f'{LK.a[i]}-{LK.b[i]}' for i in EXT], r['added'][k]) if x > 5} for k in o}
    return dict(gw=o, where=where, own_cost_musd=round(float(cost)/1e6))


# ---- the whole plan, 2026 to 2050, without the dams
SIZE = {'Lower Granite': 802., 'Little Goose': 810., 'Lower Monumental': 810., 'Ice Harbor': 513.}      # EIA-860M, what this model's hydropower holds
RUN = 'plan~dams=out'


class Out(sim.Sim):
    def year(s, y, step, probe=False):
        if not hasattr(s, 'h0'): s.h0, s.c0 = w.HYD.copy(), w.HCAP.copy()
        f = sum(SIZE[k] for k, q in OUT.items() if q <= y)/sum(SIZE.values()); w.HYD, w.HCAP = s.h0.copy(), s.c0.copy(); w.HYD[NW[0]] -= f*np.array([SN[f'dams_month_{m+1}']*DAYS[m]*24 for m in range(12)]); w.HCAP[NW[0]] -= f*sum(SIZE.values()); return super().year(y, step, probe)


def rerun():
    from . import runs, policy as PO, adequacy as AD, industry as I
    t = time.time(); runs.timed(60.); AD.scale(); sim.BASIS.clear(); z = np.load(f'{runs.OUT}/basis/plan.npz'); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'}); s = Out(runs.scenario(PO.SWITCHES)); s.run(); o = runs.pack(s); o['dams'] = OUT; json.dump(o, open(f'{runs.OUT}/{RUN}.json', 'w'), separators=(',', ':')); print(RUN, round(time.time()-t), [round(float(s.out[y]['clean_share']), 4) for y in (2035, 2037, 2040, 2050)])


if __name__ == '__main__' and sys.argv[1:] == ['plan']: rerun()


def spells(n=10):
    """The coldest five-day spells in Washington and Oregon, 2016 to 2023 (temperature data in this repository's raw files), and what the four dams made in each: start, average, best ten hours, best hour, MW."""
    T = np.stack([temps(y) for y in range(2016, 2024)])[:, NW[:2]].mean(1).reshape(-1, 24).mean(1); t = np.convolve(T, np.ones(5)/5, 'valid'); f = pd.read_pickle(RAW+'/lsr/four.pkl'); o = []
    for _ in range(n):
        k = int(t.argmin()); y, d = 2016+k//365, k % 365; a = pd.Timestamp(f'{y}-01-01')+pd.Timedelta(days=d+(1 if y % 4 == 0 and d >= 59 else 0)); x = f[a:a+pd.Timedelta(days=5)-pd.Timedelta(hours=1)]; o.append((str(a.date()), round(float(t[k]), 1), round(x.mean()), round(x.rolling(10).mean().max()), round(x.max()))); t[max(0, k-9):k+10] = 99
    return sorted(o)


CASES = {'main': ('plan', 'cold', 1., 'record'), 'firm_imports': ('plan', 'cold', 1., 'firm'), 'full_lines': ('plan', 'cold', 1., 'lines'), 'still_week': ('plan', 'still', 1., 'record'), 'drier': ('plan', 'cold', .83, 'record'), 'todays_law': ('current', 'cold', 1., 'record')}      # drier: about 10 GW of hydropower all week, E3's example of 1993 water


def case(k):
    from .dollars import USD
    load_weeks(); run, wk, dry, im = CASES[k]; sy = system(run); x = IMPORT[im]; o = dict(run=run, week=WEEKS[wk][0], water=dry, imports_gw=None if x == np.inf else round(x/1e3, 2), short={}, closed={}, same={}); lim = {}
    for q in (None, 'record', 'study'): o['short'][q or 'dams'] = solve(sy, inputs(sy, wk, q, dry), x)['sum']
    lim = dict(closed=(0, 0), same=(o['short']['dams']['short_gwh'], o['short']['dams']['short_gw']))
    for tgt in lim:
        for s in ('noline', 'lines', 'clean_noline', 'proven'):
            o[tgt][s] = {}
            for q in ((None,) if tgt == 'closed' else ())+('record', 'study'):
                m = mix(solve(sy, inputs(sy, wk, q, dry), x, add=SETS[s], limit=lim[tgt], energy=0 if s == 'lines' or not q else TWH)); m['own_cost_musd'] = round(m['own_cost_musd']*USD); o[tgt][s][q or 'dams'] = m
    return k, o


def main():
    from multiprocessing import get_context
    from . import export as X
    with get_context('spawn').Pool(3) as p: C = dict(p.map(case, list(CASES), chunksize=1))
    P, D = [json.load(open(f'{RAW}/runs10/{n}.json')) for n in ('plan', RUN)]; assert D['version'] == P['version']; N = [X.pack(n)[0]['nat'] for n in ('plan', RUN)]; from .dollars import USD; J = []
    for y in (2037, 2040, 2043, 2046, 2050):
        i = w.YEARS.index(y); a, b = P['out'][str(y)], D['out'][str(y)]; cap = lambda o, z: {t: sum(o['cap'][t][q] for q in z)/1e3 for t in o['cap']}; west = [q for q in range(NZ) if Z.interconnect[q] == 'western']
        J.append(dict(year=y, clean=[N[0]['clean'][i], N[1]['clean'][i]], co2=[N[0]['co2'][i], N[1]['co2'][i]], cost_bn=[round(q['cost_total'][i]*USD, 2) for q in N], **{n: {t: round(cap(b, z)[t]-cap(a, z)[t], 2) for t in cap(a, z) if abs(cap(b, z)[t]-cap(a, z)[t]) > .05} for n, z in (('northwest_gw', NW), ('west_gw', west), ('all_gw', range(NZ)))}))
    out = dict(dollars=2026, removed=OUT, twh_a_year=round(TWH, 2), loss_mw=LOSS, spells=spells(), cases=C, plan_without=J); json.dump(out, open(DATA+'/results/dams.json', 'w'), separators=(',', ':'), default=float)
    print(*out['spells'], sep='\n')
    for k, o in C.items():
        print(k, {q: (v['short_gwh'], v['short_gw']) for q, v in o['short'].items()})
        for t in ('closed', 'same'): print('  ', t, *[(s, {q: (m['gw'], m['own_cost_musd']) for q, m in v.items()}) for s, v in o[t].items()], sep='\n      ')
    for j in J: print(j)


if __name__ == '__main__' and len(sys.argv) == 1: main()
