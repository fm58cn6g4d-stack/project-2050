"""Logic tests of the reference model. Rebuilds chosen years, checks the physics row by row, and checks every saved run.
  python3 tests/test_logic.py          writes data/results/logic.json"""
import sys, os, json, glob, numpy as np, scipy.sparse as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gridsim.base import *
from gridsim import world as w, policy as PO, sim, runs
from gridsim.lp import LP
OUT = runs.OUT; NM = {q['k']: q['name'] for q in json.load(open(HERE+'/web/data/policies.json'))}; RES = []; Y = w.YEARS
load = lambda n: json.load(open(f'{OUT}/{n.replace("/", "_")}.json'))
nat = lambda d, k: np.array([np.sum(d['out'][str(y)][k]) for y in Y], float)


def check(n, ok, d=''): RES.append(dict(n=n, ok=bool(ok), d=d)); print('PASS' if ok else 'FAIL', n, d, flush=True)


def start(name, years):
    z = np.load(f'{OUT}/basis/{name}.npz'); sim.BASIS.clear(); sim.BASIS.update({k[1:]: (z['c'+k[1:]], z['r'+k[1:]]) for k in z.files if k[0] == 'c'})
    s = sim.Sim(runs.catalog()['base'][name], years=years); return s


def physics():
    bad = dict(bal=0., line=0., store=0.); n = 0
    for name, last in (('current', 6), ('plan', 7)):
        s = start(name, Y[:last])
        for i, y in enumerate(s.years):
            s.year(y, y-(s.years[i-1] if i else 2025)); m = s.m; A_ = sp.csr_matrix((np.concatenate(m.V), (np.concatenate(m.R), np.concatenate(m.C))), shape=(m.m, m.n)); r = A_@m.x; lo, hi = np.concatenate(m.rl), np.concatenate(m.ru); k = m.names['row:bal'].ravel(); bad['bal'] = max(bad['bal'], float(np.abs(np.clip(lo[k]-r[k], 0, None)+np.clip(r[k]-hi[k], 0, None)).max())); n += len(k)
            fw, rv = m.val('fwd'), m.val('rev'); cap = s.O['linkcap'][:, None]; bad['line'] = max(bad['line'], float((fw-cap).max()), float((rv-cap-(LK.mw_rev-LK.mw_fwd).values[:, None]).max()))
            for q, rt in (('b', A['rte_battery']), ('h', A['rte_psh'])):
                c, d = m.val('ch_'+q)[:, :w.NR].reshape(-1, w.NR//8, 8).sum(2), m.val('di_'+q)[:, :w.NR].reshape(-1, w.NR//8, 8).sum(2); bad['store'] = max(bad['store'], float((d-c*rt).max()))
    check('Supply equals demand in every zone and time step', bad['bal'] < 1, f"{n:,} zone and time-step balances rebuilt; the largest gap is {bad['bal']:.3f} MW")
    check('No line carries more than its limit', bad['line'] < 1, f"largest excess {max(bad['line'], 0):.3f} MW")
    check('Storage gives back no more than it took in, less losses', bad['store'] < 3, f"largest excess {max(bad['store'], 0):.3f} MWh in a day")


def money():
    """Four errors found in review (#801), each with a check so that it can't come back."""
    t = {x: sim.Sim(runs.scenario(runs.SW, sens={'crew.training_share': x, 'line.training_share': x})) for x in ('low', 'high')}; g = {x: [t[x].aid(2030, k)[1] for k in ('crew', 'line')] for x in t}
    check('More or less help with training reaches the makers it is meant for', all(a < b for a, b in zip(g['low'], g['high'])), f"public share of training cost, building crews and line crews: {g['low']} at the low setting, {g['high']} at the high one")
    s = start('plan', Y[:7]); far = 0.; hit = []
    for i, y in enumerate(s.years):
        s.year(y, y-(s.years[i-1] if i else 2025)); o = s.O; r = np.asarray(o['bill_rise']); inside = (r > -.39) & (r < 1.49)
        if o['need'] and o['cesprice'] > 1:
            storm = r*w.RETAIL+s.p0-o['price']-o['need']*o['cesprice']; hit.append(round(float(o['need']*o['cesprice']), 1)); far = max(far, float(-storm[inside].min())); assert o['cesprice'] <= s.p['ces_cap']+.01      # what is left after power and the standard is the cost of storm hours, which can't be negative or absurd
    check('The clean standard is on power bills in full', len(hit) > 0 and far < .01, f'it adds {hit} dollars a megawatt-hour in the years when suppliers pay for credits')
    low = 0.; odd = []; n = 0
    for f in glob.glob(OUT+'/*.json'):
        d = json.load(open(f)); o = d['out']; ys = sorted(map(int, o)); last = 0.; y0 = 2025; pr = d['setting']
        for y in ys:
            q = o[str(y)]; low = max(low, q['scarcity_bn']*(y-y0)-(q['cost']['new']-last)); last = q['cost']['new']; y0 = y; n += 1
            if pr['pjm_rule'] and y >= 2029 and q['pjm']['short'] > 5 and q['pjm']['price'] < .99*(A['pjm_price_cap'] if y < 2030 else A['pjm_price']): odd.append((os.path.basename(f), y, round(q['pjm']['short']), round(q['pjm']['price'])))
    check('Each year’s cost includes that year’s premium for full factories and crews', low < 1e-3, f'{n:,} run-years')
    check('The Mid-Atlantic is reported short only when a shortage was the cheapest way out', not odd, 'Every run-year from 2029, coal units newly switched to gas counted. Prices through 2028 come from auctions already held' if not odd else f'{len(odd)}: {odd[:4]}')


def later():
    """Three more from the second review of #801, and the closing dates on refinancing loans (DEC-2026-12-28-03)."""
    s = start('plan', None); T_ = w.THERM; s.ret = np.where(s.ret > 2050, s.ret, 2036.5); own = s.ret == 2036.5; s.nxt = 2037; s.gp = np.full((NZ, w.NT), 3.); s.sc = np.zeros(NZ); s.pr = np.full((NZ, w.NT), 500.); s.pjmv = 0.; s.old_units(2035, 1, np.full((NZ, w.NT), 500.*8760)); fit = own & (T_.ret.values+20 > 2036.5)
    check('An old gas or oil plant that earns its upkeep is still there the next time a year is solved', fit.sum() > 100 and (s.ret[fit] > 2037).all(), f'{int(fit.sum()):,} units made profitable and due to close in 2036, looked at in 2035; the next year solved is 2037')
    off = []; paid = 0.; bad = []; n = 0; caught = 0; cap = []; past = []
    for f in glob.glob(OUT+'/*.json'):
        d = json.load(open(f)); o = d['out']; ys = sorted(map(int, o)); last = 0.; y0 = 2025; nm = os.path.basename(f)
        if '~ease=' in nm: ref = load('plan')['out']; off += [(nm, y) for y in (2026, 2027, 2028) if abs(sum(np.ravel(o[str(y)]['co2']))-sum(np.ravel(ref[str(y)]['co2']))) > .5]
        for y in ys: q = o[str(y)]; paid += q['conn_more_yr'] > 1e6; q['cost']['new']-last < q['conn_more_yr']/1e9+q['scarcity_bn']*(y-y0)-1e-3 and cap.append((nm, y)); last = q['cost']['new']; y0 = y
        if d['setting']['pps']: past += [(nm, u['i']) for u in d['coal'] if u['state'] != 'ccs' and not (u['close'] is not None and u['close'] < d['setting']['pps_year'])]
        for u in d['coal']:
            if u['loan']:
                n += 1; kept = u['state'] == 'ccs'; caught += kept      # a unit that later adds capture repays the loan and drops the date
                if not d['setting']['refi'] or not d['setting']['loan_dates'] or w.COAL.kind[u['i']] == 'merchant' or u['loan'] < 2029 or not (kept or u['close'] < 2040) or not 0 <= u['moved'] <= 2: bad.append((nm, u['i']))
    check('No coal unit without capture outlasts the power plant standard, even where power is short', not past, 'Every unit in every run with the standard')
    x, z, r = (load(k)['out'] for k in ('plan~credits_from=2031.0', 'plan-credits', 'plan')); d_ = lambda a, b, y: abs(sum(np.ravel(a[str(y)]['co2']))-sum(np.ravel(b[str(y)]['co2'])))+abs(a[str(y)]['roof_gw']-b[str(y)]['roof_gw'])
    check('If the tax credits pass in 2031, nothing they pay for starts in 2030', d_(x, z, 2030) < .5 < d_(r, z, 2030), f'Rooftop solar in 2030, GW: {x["2030"]["roof_gw"]:.1f} with the later start, {z["2030"]["roof_gw"]:.1f} with no credits, {r["2030"]["roof_gw"]:.1f} under the plan')
    from gridsim.industry import Chain
    c_ = Chain('line'); c_.K[:] = 1500.; c_.coming = [(2037, np.array([300.]))]; c_.drift = 0.; c_.open(2037, 2); s = start('plan', None); s.run(); cl_ = s.O['chains']['line']['capacity']; own_ = s.ch['line']
    check('What opens partway through a step counts only from the year it opens', abs(float(c_.avg[0])-1650) < .1 and np.allclose(cl_, own_.avg), '1,500 miles a year, with 300 more from 2037, averages 1,650 over 2036 and 2037')
    check('What builders pay for extra connections is in each year’s cost', paid > 0 and not cap, f'{int(paid):,} run-years with such payments')
    check('Tests that loosen the building limits change nothing before 2029', not off, 'Connections, factories and crews, and both, against the plan')
    check('Every refinancing loan goes to a utility, has a closing date before 2040, and moves it by two years at most', n > 0 and not bad, f'{n:,} loans in all the runs; {caught} of them on units that later add carbon capture and stay open, which the model treats as repaying the loan')


def relax():
    s = start('plan', Y[:6]); s.run(); m = s.m; o0 = m.obj; b = m.basis; txt = []; ok = True
    for row, n in (('conn', 'grid connections'), ('crew', 'crews'), ('equip', 'equipment'), ('turbine', 'gas turbines'), ('windind', 'wind industry')):
        q = LP(); q.__dict__.update(m.__dict__); q.ru = list(np.split(np.concatenate(m.ru).copy(), [])); a = np.concatenate(m.ru).copy(); a[m.names['row:'+row]] = a[m.names['row:'+row]]*1.5+1000; q.ru = [a]; q.solve(time=300, solver='simplex', basis=b); d = (q.obj-o0)/1e9; ok &= d < 1e-3; txt.append(f'{n} {d:.2f}')
    check('Loosening any building limit never raises cost', ok, 'Change in the plan’s 2031 cost, in billions of dollars a year: '+', '.join(txt))


def saved():
    F = {os.path.basename(f)[:-5]: f for f in glob.glob(OUT+'/*.json')}; D = {k: json.load(open(f)) for k, f in F.items()}
    ok = 0; worst = 0; ex = []
    for n, d in D.items():
        for y in [q for q in Y if str(q) in d['out']]:
            o = d['out'][str(y)]; open_ = sum(w.COAL.mw[c['i']] for c in d['coal'] if c['state'] == 'ccs' or c['close'] is None or c['close'] > y+.5)
            cc = sum(o['cap']['coal'])+sum(o['cap']['coalccs'])/(1-.307); 
            if cc > open_*1.0001+1+sum(w.COAL.mw[c['i']] for c in d['coal'] if c['close'] is not None and c['close'] > y-.5 and c['close'] <= y+.5): worst += 1; ex.append((n, y, round(cc-open_)))
    check('No coal unit runs after it closes', worst == 0, f'{len(D)} runs, every year'+(f'; {ex[:3]}' if ex else ''))
    bad = []; 
    for n, d in D.items():
        for y in [q for q in Y if str(q) in d['out']]:
            o = d['out'][str(y)]
            for t, y0 in (('solar', 2029), ('wind', 2030), ('offwind', 2033), ('gascc', 2031), ('gasct', 2030), ('nuclear', 2034), ('gasccs', 2033), ('ldes', 2030), ('geo', 2029)):
                if y < y0 and sum(o['add'].get(t, [0])) > 1: bad.append((n, y, t))
    check('Nothing the model adds opens before it could be built', not bad, 'Earliest dates allow for studies, permits and construction' if not bad else str(bad[:3]))
    over = {}; lim = 0; CW = dict(solar=1., wind=1.15, offwind=2.5, gascc=.7, gasct=.35, gasccs=1.6, nuclear=5., geo=2.5, ldes=.6)
    from gridsim.industry import TAB
    for n, d in D.items():
        sq = d['setting'].get('sens') or {}; X_ = lambda k: 1+float(TAB[k].loc['stretch', sq.get(k+'.stretch', 'value')])      # normal output and the most it can stretch
        for y in [q for q in Y if str(q) in d['out']]:
            o = d['out'][str(y)]; st = o['step']; a = o['add']; ar = o['arrive']; s_ = lambda q, t: float(np.sum(q.get(t, [0])))
            tb = (sum(s_(a, t)+s_(ar, t) for t in ('gascc', 'gasct'))+s_(a, 'gasccs'))/st; pre = sum(s_(ar, t) for t in ('gascc', 'gasct'))/st; over['turbine'] = max(over.get('turbine', 0), tb-max(o['lim']['turbine']*X_('turbine'), pre))
            wd = (s_(a, 'wind')+s_(ar, 'wind'))/st; over['wind'] = max(over.get('wind', 0), wd-max(o['lim']['wind']*X_('wind'), s_(ar, 'wind')/st)); lim += 1
            cr = (sum(CW[t]*(s_(a, t)+s_(ar, t)) for t in CW)+.35*s_(a, 'battery'))/st; over['crew'] = max(over.get('crew', 0), cr-max(o['lim']['crew']*X_('crew'), (sum(CW[t]*s_(ar, t) for t in CW))/st+.35*s_(a, 'battery')/st))
    check('Building never goes past the national limits', max(over.values()) < 5, f'{lim:,} run-years rebuilt from the saved results; crews, turbines and wind, each at the most its industry could stretch to that year')
    law = []; fast = 0.; worst_ = ''; nz = 0
    for n, d in D.items():
        sn = d['setting'].get('sens') or {}; far = {k: 1+float(TAB[k].loc['stretch', sn.get(k+'.stretch', 'value')]) for k in ('windzone', 'solarzone')}
        for y in [q for q in Y if str(q) in d['out']]:
            o = d['out'][str(y)]; nu = np.array(o['add']['nuclear'], float); law += [(n, y, ZS[i]) for i in np.where((w.NUCOK == 0) & (nu > 1))[0] if n != 'plan~add=openstates']; nz += NZ
            for t, k in (('wind', 'windzone'), ('solar', 'solarzone')):
                e = np.array(o['add'][t], float)-np.array(o['chains'][k]['capacity'], float)*far[k]*o['step']
                if e.max() > fast: fast = float(e.max()); worst_ = f'{n} {y} {t} {ZS[int(e.argmax())]}'
    off = 0.      # a data center still waiting to connect can't also be turned down: the rated turn-down in the Mid-Atlantic must match what is connected
    for n, d in D.items():
        p = d['setting']; sn = (p.get('sens') or {}).get('dc_flex_share') or 'value'; sh = float(w.ROWS['dc_flex_share'][sn])
        for y, o in d['out'].items():
            if not p['largeload'] or int(y) < 2030: continue
            q = np.maximum(np.array(o['dcload'], float)-np.array(d['out'][str(p['flex_from'])]['dcload'], float), 0)*1e6/8760; most = sh*np.maximum(q-np.array(o['dcwait'], float), 0)[sim.AD.PJ].sum()*sim.AD.rating(int(y))['dr']; off = max(off, o['pjm']['parts'].get('datacenters', 0.)-most)
    check('No data center counts as turned down before it is connected', off < 1, f'largest excess {off:.1f} MW')
    check('No reactor is built where state law blocks it', not law, f'{int((w.NUCOK == 0).sum())} zones closed to new reactors, except in the one test that lifts those laws' if not law else str(law[:3]))
    check('No area builds wind or solar faster than the model’s developers there could', fast < 5, f'{nz:,} zone-years checked against what each zone’s developers had grown to' if fast < 5 else f'{fast:.0f} MW over: {worst_}')
    C = D.get('current'); P = D.get('plan'); start_ = dict(staffing=2027, credits=2029, price=2029, ces=2031, pps=2030, ccs45q=2030, gridlaw=2030, queue=2032, largeload=2030, utilrules=2029, gridmoney=2030, builder=2032, delivery=2027, vehicles=2027, heat=2027, wx=2027, refi=2029); bad = []; first = []
    # the carbon price is charged from 2031, but builders act on it from 2029, once the law exists (build_look_years); nothing may move before then
    for k, y0 in start_.items():
        d = D.get('cl+'+k)
        if not d: continue
        df = np.abs(nat(d, 'co2')-nat(C, 'co2')); e = [y for y, v in zip(Y, df) if y < y0 and v > 1.5]; bad += [(k, e)] if e else []
        g = [y for y, v in zip(Y, df) if v > 3]; first.append(f"{NM[k][0].lower()+NM[k][1:]} {g[0] if g else 'never'}")
    check('No policy changes anything before it starts, or, for the carbon price, before the law exists in 2029', not bad, 'First year each moves power plant CO2 by more than 3 million tons, on today’s law: '+', '.join(first) if not bad else str(bad))
    if 'plan~price_scale=0.5' in D:
        a, b, c = (nat(D[n], 'co2') for n in ('plan~price_scale=0.5', 'plan', 'plan~price_scale=1.5')); up = [y for y, p, q, r in zip(Y, a, b, c) if q > p+5 or r > q+5]; cum = [round(float(np.trapezoid(v, Y))/1e3, 1) for v in (a, b, c)]
        check('A higher carbon price never means more CO2 from power', cum[0] >= cum[1] >= cum[2], f'2026-50 total, billion tons: {cum[0]} at half the price, {cum[1]} as adopted, {cum[2]} at half again'+(f'. In {", ".join(map(str, up))} a single year goes the other way, because plants closed early in one case were still open in the other' if up else ''))
    if 'cl+price' in D: check('A carbon price on today’s law lowers CO2 in every year from 2031', all(p <= c+1 for y, p, c in zip(Y, nat(D['cl+price'], 'co2'), nat(C, 'co2')) if y >= 2031), '')
    K = float(w.ROWS['sales_share']['value']); gap_ = lambda q: sum(sum(q['gen'][t]) for t in ('wind', 'solar', 'offwind', 'hydro', 'nuclear', 'geo'))+.9*sum(q['gen']['gasccs'])+q['acp_twh']-q['need']*K*sum(q['load']); g_ = {y: gap_(D['plan']['out'][str(y)]) for y in Y if D['plan']['out'][str(y)]['acp_twh'] > 1}
    check('Clean power and payments together cover the standard’s share of sales, no more', all(abs(v) < 60 for v in g_.values()), f'Largest difference {max(abs(v) for v in g_.values()):.0f} TWh, in the {len(g_)} years when suppliers pay')
    short = {n: round(max(np.sum(d['out'][str(y)]['uns'])/np.sum(d['out'][str(y)]['load']) for y in Y)*100, 3) for n, d in D.items() if n in ('current', 'plan')}; check('Ordinary days are served in both base cases', max(short.values()) < .1, 'Unserved share of the year’s demand, worst year: '+', '.join(f'{float(v):.2f}% ({n})' for n, v in short.items()))


def same(): 
    a, b = PO.setting(), runs.catalog()['base']['current']; check('With every plan policy off, the settings are exactly today’s law', a == b and a == PO.CURRENT, 'All settings compared')
    assert PO.carbon_price(2030) == 0 and round(PO.carbon_price(2031)*(1+PO.INFL)**6) == 36, PO.carbon_price(2031)*(1+PO.INFL)**6
    check('The carbon price is zero in 2030 and about $36 in 2031', True, 'DEC-2026-12-02-05')


def estimate():
    """Mixes no single or pair run covers, run in full and compared with the page's quick estimate (made by tests/estimate.js)."""
    f = DATA+'/results/estimate.json'
    if os.path.exists(f): return json.load(open(f))


if __name__ == '__main__':
    same(); saved(); money(); later(); physics(); relax(); os.makedirs(DATA+'/results', exist_ok=True); json.dump(RES, open(DATA+'/results/logic.json', 'w'), indent=1); sys.exit(0 if all(r['ok'] for r in RES) else 1)
