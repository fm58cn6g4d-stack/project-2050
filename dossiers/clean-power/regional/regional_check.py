"""Regional siting check: where the national clean power path could be built, and what lines between regions are worth.
Role: a design aid for README.md in this folder. It is NOT a project model of record: it books nothing and changes no MOD-energy result.
Usage: python regional_check.py <input folder from build_inputs.py> [case ... | report | fullyear case ...]   (needs numpy, pandas, scipy, highspy)
Method: one linear program per case. 14 regions, 3-hour steps, 13 weeks of 2025 (every fourth week) plus four past stress weeks. National wind,
solar, storage and clean-firm totals come from MOD-energy's `decided_L` case: ceilings in the `least` cases, required in the `plan` cases.
The program chooses where they go and which ties to add."""
import sys, json, time, os, numpy as np, pandas as pd, scipy.sparse as sp, highspy
IN = sys.argv[1].rstrip('/') + '/'
HERE = os.path.dirname(os.path.abspath(__file__))
REG = ['CAL', 'NWP', 'MTN', 'SW', 'TEX', 'CENT', 'MIDW', 'MIDA', 'NY', 'NE', 'CAR', 'SE', 'TEN', 'FLA']; R = len(REG); ix = {r: i for i, r in enumerate(REG)}
STEP, NS = 3, 56
F = pd.read_csv(IN + 'fleet.csv').set_index('region').loc[REG]; Z = dict(np.load(IN + 'profiles.npz'))
vec = lambda d, default=0.0: np.array([float(d.get(r, default)) for r in REG])

# National totals from MOD-energy, case decided_L (BAAJA in force, capacity path L, the demand world): GW, TWh, $/t.
# load = generation against 2025; solar's average output share of capacity is 0.254 there and wind's 0.38.
NAT = {2035: dict(load=5567 / 4429, wind=310.2, solar=820.6, stor=482.2, hours=5.2, firm=25.0, co2=87.3, decay=9),
       2040: dict(load=6185 / 4429, wind=444.0, solar=1377.5, stor=726.7, hours=6.6, firm=45.0, co2=125.3, decay=14)}
# The same case with the national model's count of dependable capacity corrected (`storage_check.py`, run `fix`; `fixdr` also counts demand response).
# Storage here includes the 23.1 GW of pumped storage, which the national model leaves out of its own total.
FIX = {2035: dict(NAT[2035], load=5577 / 4429, wind=328.1, solar=802.7, stor=365.4 + 23.1, hours=5.4), 2040: dict(NAT[2040], load=6198 / 4429, wind=499.9, solar=1315.0, stor=590.2 + 23.1, hours=6.7)}
FIXDR = {2040: dict(NAT[2040], load=6205 / 4429, wind=548.7, solar=1256.6, stor=517.9 + 23.1, hours=6.8)}
# The plan as booked now: MOD-energy 0.8.0, case `decided` (December 29, 2026), pumped storage added. firm: capture and new nuclear, plus the hydrogen burned (59 and 133 TWh) as plants running
# 85% of the time. coal: plants still open, mostly standing by. conv: coal plants switched to gas, counted as peaking plants where coal stands today.
# room: how far the siting limits below are raised (working choice): the plan now has so much wind that they would otherwise decide the layout by themselves.
NOW = {2035: dict(load=5532 / 4429, wind=391.8, solar=699.6, stor=246.3 + 23.1, hours=5.5, firm=25.0, co2=87.3, decay=9, coal=99.0, conv=29.0, room=1.25),
       2040: dict(load=6177 / 4429, wind=663.5, solar=1084.1, stor=415.5 + 23.1, hours=6.8, firm=48.0, co2=125.3, decay=14, coal=0.0, conv=32.9, room=1.25)}
NOW15 = {y: dict(v, room=1.5) for y, v in NOW.items()}
G25 = 4429.0
# NERC 2025 Long-Term Reliability Assessment, peak demand growth 2026-35, GW, by assessment area; ERCOT's counted at 60% (working choice:
# its own table offsets most of the new load with demand response). Growth is added as a flat block, as data centers are.
GROW = vec(dict(CAL=14.9, NWP=4.0, MTN=8.6, SW=10.6, TEX=0.6 * 59.4, CENT=11.1, MIDW=17.7, MIDA=51.0, NY=2.5, NE=2.5, CAR=4.9, SE=10.8, TEN=3.6, FLA=5.9))
# Average output of new plants (working choices, from the 2025 fleet in EIA-930 and EIA-860M; New York and New England solar borrow PJM's shape)
CFS = vec(dict(CAL=.28, NWP=.22, MTN=.28, SW=.30, TEX=.28, CENT=.26, MIDW=.225, MIDA=.21, NY=.18, NE=.18, CAR=.235, SE=.245, TEN=.225, FLA=.245))
CFW = vec(dict(CAL=.31, NWP=.31, MTN=.39, SW=.38, TEX=.38, CENT=.42, MIDW=.38, MIDA=.33, NY=.32, NE=.34)); CFO = .42
# Most that can be sited by 2035, GW (working choices); 2040 is 1.6 times this
MXS = vec(dict(CAL=80, NWP=20, MTN=75, SW=65, TEX=170, CENT=65, MIDW=150, MIDA=125, NY=22, NE=20, CAR=55, SE=60, TEN=35, FLA=90))
MXW = vec(dict(CAL=16, NWP=18, MTN=50, SW=22, TEX=80, CENT=85, MIDW=85, MIDA=26, NY=8, NE=6))
MXO = {2035: vec(dict(NY=4, NE=4, MIDA=5, CAR=1)), 2040: vec(dict(NY=9, NE=10, MIDA=11, CAR=4))}
# Costs in 2025 dollars: MOD-energy's engine (capital, upkeep, yearly cost declines, 8.5% fixed charge); offshore is a working choice.
# Storage carries the 30% investment credit (in law for starts through 2033; the plan extends it through 2039). Wind and solar totals are given, so their credits do not matter here.
FCR = .085; ann = lambda capex, fom: (capex * FCR + fom) / 1000      # $bn per GW-year
GASADD = vec(dict(NE=1.5, CAL=1.5, NY=.7, TEX=-.5, CENT=-.4))        # $/MMBtu against the national price (working choice)
# Ties: (a, b, limit a to b, limit b to a) in GW: NERC's Interregional Transfer Capability Study part 1, summer and winter averaged, interfaces added up,
# then cut to 70% because they cannot all be used at once (working choice), and never below 2025's largest observed flow. Miles are between load centers.
T0 = [('CAL', 'NWP', 4.4, 8.3, 650), ('CAL', 'MTN', 7.0, 8.2, 500), ('CAL', 'SW', 6.9, 8.2, 400), ('NWP', 'MTN', 7.1, 12.1, 500), ('MTN', 'SW', 2.2, 7.1, 550),
      ('MTN', 'CENT', 1.07, 1.12, 500), ('MTN', 'TEX', 0, 0, 550), ('SW', 'TEX', 0, 0, 500), ('SW', 'CENT', .4, .4, 550), ('TEX', 'CENT', .82, .82, 350), ('TEX', 'MIDW', 0, 0, 400),
      ('TEX', 'SE', 0, 0, 550), ('CENT', 'MIDW', 9.7, 12.2, 350), ('CENT', 'TEN', 3.8, 6.3, 450), ('MIDW', 'MIDA', 19.8, 27.0, 350), ('MIDW', 'TEN', 6.1, 16.0, 300), ('MIDW', 'SE', 3.5, 2.8, 400),
      ('TEN', 'MIDA', 6.7, 5.6, 400), ('TEN', 'CAR', 2.9, 3.0, 300), ('TEN', 'SE', 3.2, 5.6, 200), ('SE', 'FLA', 3.0, 1.4, 350), ('SE', 'CAR', 3.0, 2.6, 250), ('CAR', 'MIDA', 9.6, 9.9, 300),
      ('MIDA', 'NY', 6.4, 5.0, 150), ('NY', 'NE', 2.6, 2.2, 180)]
SEAM = {('MTN', 'CENT'), ('MTN', 'TEX'), ('SW', 'TEX'), ('SW', 'CENT'), ('TEX', 'CENT'), ('TEX', 'MIDW'), ('TEX', 'SE')}   # cross-interconnection: converters both ends
NERC = {('MTN', 'TEX'): 5.7, ('TEX', 'MIDW'): 4.6, ('TEX', 'CENT'): 4.9, ('MIDW', 'MIDA'): 1.0, ('MIDA', 'NY'): 1.8, ('MTN', 'CENT'): 1.2, ('CENT', 'MIDW'): 1.7, ('CAL', 'MTN'): 1.1,
        ('TEN', 'CAR'): .3, ('SE', 'CAR'): 2.2, ('CAR', 'MIDA'): 1.6, ('SE', 'FLA'): 1.2, ('MIDW', 'SE'): .3}   # the 27.6 GW of NERC's 35 that falls between these regions
PHASE = {('TEX', 'SE'): 3.0, ('CENT', 'MIDW'): 2.5, ('MIDW', 'MIDA'): 2.5}      # what is far enough along for 2035: Southern Spirit and Grain Belt Express (split between its two landing regions, a working choice)
PHASE8 = PHASE | {('MIDW', 'MIDA'): 8.0}      # the same with the Midwest-Mid-Atlantic lines 5.5 GW larger by 2035
# The layouts Espen chose on December 23, 2026 (ask 1): 35 GW with 20 on Texas's borders, and the same with Midwest-PJM-New York raised, 50 GW. The split within each group is a working choice.
POLICY = {('SW', 'TEX'): 4.0, ('TEX', 'CENT'): 8.0, ('TEX', 'MIDW'): 4.0, ('TEX', 'SE'): 4.0, ('MIDW', 'MIDA'): 8.0, ('MIDA', 'NY'): 2.0, ('SE', 'FLA'): 1.2, ('SE', 'CAR'): 1.0, ('CAR', 'MIDA'): 1.0, ('MTN', 'CENT'): 1.0, ('CAL', 'MTN'): .8}
POLICY50 = dict(POLICY) | {('TEX', 'CENT'): 11.0, ('MIDW', 'MIDA'): 18.0, ('MIDA', 'NY'): 4.0}
HURDLE = 7.0      # $/MWh to move power between regions: set so that a run of 2025 reproduces 2025's actual net flows best (`backcast`)
WIRE, CONV = 3000, 350      # $/MW-mile and $/kW for converters (working choices)
# Share of gas plants available: 90% in ordinary weeks; storm weeks from the events' reported outages, rounded (working choices)
AV = dict(y2025=np.full(R, .90), heat=np.full(R, .87), dome=np.full(R, .87), uri=vec(dict(TEX=.60, CENT=.70, MIDW=.80), .88), elliott=vec(dict(MIDA=.72, CAR=.78, SE=.80, TEN=.72, MIDW=.80, NY=.85, NE=.85), .90))
STRESS, DOME = ('uri', 'dome', 'heat', 'elliott'), 24      # three past events and the week of June 23, 2025 (the East's heat dome)
LIKE = {'uri': 6, 'dome': DOME, 'heat': 34, 'elliott': 49}        # the 2025 week whose hydro and nuclear output each one borrows
VOLL, DRC = 60000, 1000      # $/MWh; set high so that the design must ride through the four stress weeks (each stress week counts as 0.3 of a week a year, with load 5% higher as a safety margin)

def scaled(cf, target, mean):
    f = np.divide(target, mean, out=np.zeros(R), where=mean > 0); return np.clip(cf * f, 0, 1)

def solve(name, year, ties='none', tie_total=None, weeks=None, load=1.0, fixed=None, noTexas=False, build=False, backcast=False, flex=0.0, match=0.0, margin=.05, soften=1.0, storcost=1.0, wire=1.0, hurdle=HURDLE, nat=None, law='plan', more=None, verbose=False):
    n, t0 = (dict(load=1, wind=1e4, solar=1e4, stor=1e4, hours=2.5, firm=0, co2=0, decay=0) if backcast else (nat or NAT)[year]), time.time()
    if match:      # large loads bring their own clean supply: half the energy from solar, half from wind
        n = dict(n, solar=n['solar'] + match * 500 / 8.76 / .254, wind=n['wind'] + match * 500 / 8.76 / .38)
    weeks = list(range(1, 51, 4)) if weeks is None else weeks
    if tie_total == 0: ties = 'none'
    S25, W25 = Z['y2025_solar'].copy(), Z['y2025_wind'].copy()
    for r in ('NY', 'NE'): S25[:, ix[r]] = S25[:, ix['MIDA']]
    W25 = np.nan_to_num(W25); mS, mW = S25.mean(0), W25.mean(0)
    base = F['avg_demand_2025'].values / 1000 * G25 / (F['avg_demand_2025'].sum() / 1000 * 8.76)      # GW average, scaled to MOD-energy's 2025 generation
    grow = GROW / GROW.sum() * (n['load'] - 1) * G25 / 8.76 * load
    seg = [('y2025', w) for w in weeks] + ([] if fixed == 'year' else [(t, 0) for t in STRESS])
    stress_w = .3; ordw = 52.14 - (0 if fixed == 'year' else len(STRESS) * stress_w)
    D, S, W, H, N, A, wt = [], [], [], [], [], [], []
    for tag, w in seg:
        src, w = ('y2025', DOME) if tag == 'dome' else (tag, w)
        sl = slice(w * NS, (w + 1) * NS); dem = Z[f'{src}_demand'][sl] / 1000
        if src == 'y2025': dem = dem * (base / (F['avg_demand_2025'].values / 1000))
        else:   # storm-week load, raised by the growth in average load since that year
            half = {'uri': 'avg_demand_2021h1', 'heat': 'avg_demand_2022h2', 'elliott': 'avg_demand_2022h2'}[tag]; now = 'avg_demand_2025h1' if tag == 'uri' else 'avg_demand_2025h2'
            dem = dem + np.maximum(0, F[now].values - F[half].values) / 1000
        s, wd = Z[f'{src}_solar'][sl].copy(), np.nan_to_num(Z[f'{src}_wind'][sl])
        for r in ('NY', 'NE'): s[:, ix[r]] = s[:, ix['MIDA']]
        s = np.where(np.isnan(s), S25[:NS], s)
        D.append((dem + grow) * (1 if tag == 'y2025' else 1 + margin)); S.append(scaled(s, CFS, mS)); W.append(scaled(wd, CFW, mW))
        k = LIKE.get(tag, w); H.append(Z['y2025_hydro'][k * NS:][:NS] / 1000)
        N.append((Z['y2025_nuclear'][k * NS:(k + 1) * NS] + Z['y2025_other'][k * NS:(k + 1) * NS]) / 1000)
        A.append(.9 - (.9 - AV[tag]) * soften); wt.append((ordw / len(weeks) if tag == 'y2025' else stress_w) * STEP / 1000)      # GW x steps to TWh
    K = len(seg); T = K * NS; D, S, W, H, N = map(np.concatenate, (D, S, W, H, N)); A = np.repeat(np.array(A), NS, 0); wt = np.repeat(np.array(wt), NS)
    O = np.zeros((T, R))
    for r in ('NY', 'NE', 'MIDA', 'CAR'):
        p = W[:, ix['NE' if r in ('NE', 'NY') else 'MIDA']]; O[:, ix[r]] = np.clip(p * CFO / max(p.mean(), 1e-6), 0, .95)
    # ---- variables
    pairs = T0; L = len(pairs)
    off = 0; idx = {}
    def var(k, shape):
        nonlocal off; m = int(np.prod(shape)); idx[k] = np.arange(off, off + m).reshape(shape); off += m
    for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf'): var(k, (R,))
    var('Cl', (L,))
    for k in ('ren', 'hyd', 'coal', 'cc', 'ct', 'firm', 'ch', 'dis', 'soc', 'dr', 'uns'): var(k, (T, R))
    var('fp', (T, L)); var('fn', (T, L))
    lb, ub, c = np.zeros(off), np.full(off, np.inf), np.zeros(off); dy = year - 2026
    cap = lambda k: F[('y25_' if backcast and 'y25_' + k in F else '') + k].values / 1000      # the backcast runs the plants of 2025, not today's
    def setc(k, lo, hi, cost): lb[idx[k]], ub[idx[k]], c[idx[k]] = lo, np.maximum(lo, hi), cost
    up = (1.0 if year == 2035 else 1.6) * (1.25 if match else 1.0) * n.get('room', 1.0)
    setc('Cs', cap('solar') + cap('uc_solar'), MXS * up, ann(1350 * .98 ** (dy * .7), 19)); setc('Cw', cap('wind') + cap('uc_wind'), np.where(MXW > 0, MXW * up, 0), ann(1900 * .993 ** (dy * .7), 33))
    setc('Co', cap('offshore') + cap('uc_offshore'), MXO.get(year, 0), ann(5000, 110)); setc('Cb', cap('battery') + cap('uc_battery') + cap('pumped'), np.inf, storcost * ann(.7 * 1300 / 4 * n['hours'] * .97 ** (dy * .7), 46))
    exc, ext = cap('gas_cc') + cap('uc_gas_cc'), cap('gas_peak') + cap('uc_gas_peak') + cap('coal') / cap('coal').sum() * n.get('conv', 0)
    setc('Cc', exc, np.inf, ann(1400, 15)); setc('Ct', ext, np.inf, ann(1000, 9)); setc('Cf', 0, 8.0 * up, ann(3450, 34))
    for (r, k), gw in (more or {}).items():      # clean supply added in one region on top of the plan's national totals: k is Cs (solar), Co (offshore wind) or Cf (firm), GW
        m = {'Cs': 'solar', 'Co': 'wind', 'Cf': 'firm'}[k]; n = dict(n, **{m: n[m] + gw}); ub[idx[k][ix[r]]] += gw
        if k == 'Co': lb[idx[k][ix[r]]] += gw
    tc = np.array([(wire * WIRE * p[4] / 1000 + (CONV if p[:2] in SEAM else 0)) for p in pairs]); mc = {}
    nerc = np.array([NERC.get(p[:2], 0) for p in pairs])
    layout = lambda d: np.array([d.get(p[:2], 0) for p in pairs]); phase = layout(PHASE)
    lo, hi = {'none': (0, 0), 'phase': (phase, phase), 'phase8': (layout(PHASE8),) * 2, 'policy35': (layout(POLICY),) * 2, 'policy50': (layout(POLICY50),) * 2, 'nerc': (nerc, nerc), 'best': (0, 12.0 if year == 2035 else 20.0)}[ties]; hi = np.where([noTexas and 'TEX' in p[:2] for p in pairs], 0, hi); setc('Cl', lo, hi, ann(tc, 0.01 * tc))
    gp = 3.9 + GASADD; pm, std = (n['co2'] * .0531, 40.0) if law == 'plan' else (0.0, 0.0)      # current law has no carbon price or clean standard
    if backcast: gp, pm, std = 3.5 + GASADD, 0.0, 0.0
    def op(k, cost): c[idx[k]] = wt[:, None] * cost
    op('coal', np.full(R, 27. + (n['co2'] + std if law == 'plan' and not backcast else 0.))); ub[idx['coal']] = cap('coal') * .75 if backcast else cap('coal') / cap('coal').sum() * n.get('coal', 0) * .75      # coal is gone by 2035 in decided_L; the backcast needs it. In the plan it pays the carbon price (about a ton a MWh) and the standard
    op('cc', 6.37 * (gp + pm) + 2.1 + std); op('ct', 10.5 * (gp + pm) + 5 + std); op('firm', np.full(R, 40.)); op('dis', np.full(R, 2.)); op('dr', np.full(R, float(DRC))); op('uns', np.full(R, float(VOLL)))
    for k in ('fp', 'fn'): c[idx[k]] = wt[:, None] * hurdle
    c[idx['Cs'][0]:idx['Cl'][-1] + 1] *= 1000; # everything in $ million: capacity $bn x1000; TWh x $/MWh = $ million
    ub[idx['dr']] = .04 * D.max(0) + flex * grow; ub[idx['hyd']] = np.maximum(H.max(0) * 1.0, .01)      # flex: share of the new flat load that accepts being turned down first
    rows, cols, vals, rl, ru = [], [], [], [], []; nr = 0
    def con(terms, lo, hi):   # terms: list of (index array, coefficient array); one row per element
        nonlocal nr; m = terms[0][0].size; rid = np.arange(nr, nr + m)
        for i, v in terms: rows.append(rid); cols.append(np.asarray(i).ravel()); vals.append(np.broadcast_to(v, np.asarray(i).shape).ravel().astype(float))
        rl.append(np.broadcast_to(lo, (m,)).astype(float)); ru.append(np.broadcast_to(hi, (m,)).astype(float)); nr += m; return rid
    TT = np.arange(T)[:, None]; tile = lambda k: np.broadcast_to(idx[k], (T, len(idx[k]) if idx[k].ndim == 1 else R))
    # balance
    bal = [(idx[k], 1.) for k in ('ren', 'hyd', 'coal', 'cc', 'ct', 'firm', 'dis', 'dr', 'uns')] + [(idx['ch'], -1.)]
    b0 = con(bal, (D - N).ravel(), (D - N).ravel()).reshape(T, R); loss = .98
    for l, p in enumerate(pairs):
        a, b = ix[p[0]], ix[p[1]]
        for k, x, y in (('fp', a, b), ('fn', b, a)):
            rows += [b0[:, x], b0[:, y]]; cols += [idx[k][:, l]] * 2; vals += [np.full(T, -1.), np.full(T, loss)]
    con([(idx['ren'], 1.), (tile('Cs'), -S), (tile('Cw'), -W), (tile('Co'), -O)], -np.inf, 0.)
    con([(idx['cc'], 1.), (tile('Cc'), -A)], -np.inf, 0.); con([(idx['ct'], 1.), (tile('Ct'), -A)], -np.inf, 0.); con([(idx['firm'], 1.), (tile('Cf'), -np.full((T, R), .85))], -np.inf, 0.)
    con([(idx['ch'], 1.), (idx['dis'], 1.), (tile('Cb'), -np.ones((T, R)))], -np.inf, 0.); con([(idx['soc'], 1.), (tile('Cb'), -np.full((T, R), n['hours']))], -np.inf, 0.)
    prev = idx['soc'].reshape(K, NS, R)[:, np.r_[NS - 1, 0:NS - 1]].reshape(T, R)
    con([(idx['soc'], 1.), (prev, -1.), (idx['ch'], -STEP * .86), (idx['dis'], float(STEP))], 0., 0.)
    rid = nr; hw = H.reshape(K, NS, R).sum(1)                                  # hydro: 2025's energy for the week, moved within the week
    rows.append(rid + np.repeat(np.arange(K * R).reshape(K, 1, R), NS, 1).ravel()); cols.append(idx['hyd'].ravel()); vals.append(np.ones(T * R)); rl.append(np.zeros(K * R)); ru.append(hw.ravel()); nr += K * R
    f0 = np.array([[p[2], p[3]] for p in pairs]) * .7
    con([(idx['fp'], 1.), (tile('Cl'), -np.ones((T, L)))], -np.inf, np.tile(f0[:, 0], T)); con([(idx['fn'], 1.), (tile('Cl'), -np.ones((T, L)))], -np.inf, np.tile(f0[:, 1], T))
    nat = {}
    def total(key, vs, limit, floor=-np.inf):
        nonlocal nr
        for v in vs: rows.append(np.full(len(v), nr)); cols.append(v); vals.append(np.ones(len(v)))
        rl.append(np.array([float(floor)])); ru.append(np.array([float(limit)])); nat[key] = nr; nr += 1
    lo = .999 if build else -np.inf       # build=True: the plan's wind, solar and storage totals must all be built; otherwise they are only ceilings
    total('solar', [idx['Cs']], n['solar'], lo * n['solar']); total('wind', [idx['Cw'], idx['Co']], n['wind'], lo * n['wind']); total('stor', [idx['Cb']], n['stor'], lo * n['stor']); total('firm', [idx['Cf']], n['firm'])
    had = {k: lb[idx[k]].copy() for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf')}      # standing or under construction: not counted as a new cost
    for (r, k), gw in (more or {}).items():
        if k == 'Co': had[k][ix[r]] -= gw      # offshore wind the case adds is new, so its cost counts
    if tie_total: total('ties', [idx['Cl']], tie_total)
    if fixed is not None and not isinstance(fixed, str):
        for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf', 'Cl'): lb[idx[k]] = ub[idx[k]] = fixed[k]
    if backcast:
        for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf', 'Cl'): ub[idx[k]] = lb[idx[k]] = {'Cs': cap('solar'), 'Cw': cap('wind'), 'Co': cap('offshore'), 'Cb': cap('battery') + cap('pumped'), 'Cc': cap('gas_cc'), 'Ct': cap('gas_peak')}.get(k, 0)
    M = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nr, off)); rl, ru = np.concatenate(rl), np.concatenate(ru)
    h = highspy.Highs(); h.setOptionValue('output_flag', verbose); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off'); h.setOptionValue('threads', 1); h.setOptionValue('ipm_optimality_tolerance', 1e-6)
    lp = highspy.HighsLp(); lp.num_col_, lp.num_row_ = off, nr; lp.col_cost_, lp.col_lower_, lp.col_upper_, lp.row_lower_, lp.row_upper_ = c, lb, ub, rl, ru
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise; lp.a_matrix_.start_, lp.a_matrix_.index_, lp.a_matrix_.value_ = M.indptr, M.indices, M.data
    h.passModel(lp); h.run(); st = h.modelStatusToString(h.getModelStatus()); x = np.array(h.getSolution().col_value); du = np.array(h.getSolution().row_dual)
    g = lambda k: x[idx[k]]; E = lambda k: (g(k) * wt[:, None]).sum(0)
    other = np.concatenate([Z['y2025_other'][LIKE.get(t, w) * NS:][:NS] / 1000 for t, w in seg])
    gen = dict(nuclear=((N - other) * wt[:, None]).sum(0), other=(other * wt[:, None]).sum(0), hydro=E('hyd'), windsolar=E('ren'), firm=E('firm'), gas=E('cc') + E('ct'), coal=E('coal'))
    pot = ((S * g('Cs') + W * g('Cw') + O * g('Co')) * wt[:, None]).sum(0); tot = sum(gen.values()); dm = (D * wt[:, None]).sum(0)
    m0 = len(weeks) * NS; price = (du[b0[:m0]] / wt[:m0, None] * D[:m0] * wt[:m0, None]).sum(0) / (D[:m0] * wt[:m0, None]).sum(0)      # load-weighted marginal price in ordinary weeks, $/MWh
    kk = {t: slice(i * NS, (i + 1) * NS) for i, (t, _) in enumerate(seg) if t != 'y2025'}
    cl = {p[0] + '-' + p[1]: round(float(v), 1) for p, v in zip(pairs, g('Cl')) if v > .05}
    vcost = c[idx['ren'].min():] @ x[idx['ren'].min():] / 1000; fc = {k: float(c[idx[k]] @ (g(k) - (0 if k == 'Cl' else had[k])) / 1000) for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf', 'Cl')}
    out = dict(case=name, year=year, status=st, seconds=round(time.time() - t0), cost_bn=round(float(vcost + sum(fc.values())), 2), clean_share=round(float(1 - (gen['gas'] + gen['coal']).sum() / tot.sum()), 4), gas_twh=round(float(gen['gas'].sum())), curtailed_pct=round(float(100 * (1 - gen['windsolar'].sum() / pot.sum())), 1),
               demand_twh=round(float(dm.sum())), ties_gw=round(float(g('Cl').sum()), 1), ties=cl, tw_miles=round(float(sum(v * p[4] for p, v in zip(pairs, g('Cl'))) / 1000), 1), tie_invest_bn=round(float((g('Cl') * tc).sum() / 1000), 1),
               storm_unserved_gwh={t: {REG[i]: round(float(v) * STEP) for i, v in enumerate(g('uns')[s].sum(0)) if v * STEP > 1} for t, s in kk.items()}, storm_unserved_peak_gw={t: round(float(g('uns')[s].sum(1).max()), 1) for t, s in kk.items()},
               ordinary_unserved_gwh=round(float((g('uns') * wt[:, None])[:len(weeks) * NS].sum() * 1000), 2),
               regions={r: dict(demand_twh=round(dm[i]), peak_gw=round(float(D[:, i].max()), 1), solar_gw=round(float(g('Cs')[i]), 1), wind_gw=round(float(g('Cw')[i]), 1), offshore_gw=round(float(g('Co')[i]), 1), storage_gw=round(float(g('Cb')[i]), 1), gas_gw=round(float(g('Cc')[i] + g('Ct')[i]), 1),
                                new_gas_gw=round(float(g('Cc')[i] + g('Ct')[i] - exc[i] - ext[i]), 1), firm_gw=round(float(g('Cf')[i]), 1), gas_twh=round(float(gen['gas'][i])), coal_twh=round(float(gen['coal'][i])), price=round(float(price[i]), 1), clean_gen_share=round(float(1 - (gen['gas'][i] + gen['coal'][i]) / tot[i]), 3), clean_vs_demand=round(float((tot[i] - gen['gas'][i] - gen['coal'][i]) / dm[i]), 3),
                                net_import_twh=round(float(sum(((g('fp')[:, l] * loss * (p[1] == r) - g('fp')[:, l] * (p[0] == r)) + (g('fn')[:, l] * loss * (p[0] == r) - g('fn')[:, l] * (p[1] == r))) @ wt for l, p in enumerate(pairs))))) for i, r in enumerate(REG)})
    # what each region pays, $bn a year: new plants (before wind and solar credits), running costs, and power bought less power sold at the average of the two regions' prices
    pr = du[b0] / wt[:, None]; o_ = np.arange(T) < m0
    buy = np.zeros(R)
    for l, p in enumerate(pairs):
        a, b = ix[p[0]], ix[p[1]]; mid = np.where(o_, (pr[:, a] + pr[:, b]) / 2, 0); f = (g('fp')[:, l] - g('fn')[:, l]) * wt * mid / 1000; buy[b] += f.sum(); buy[a] -= f.sum()
    run_ = sum((g(k) * c[idx[k]]).sum(0) for k in ('coal', 'cc', 'ct', 'firm', 'dis', 'dr', 'uns')) / 1000
    out['pay'] = dict(run=run_.tolist(), buy=buy.tolist(), demand=dm.tolist(), **{k: (c[idx[k]] * (g(k) - had[k]) / 1000).tolist() for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf')})
    out['_caps'] = {k: g(k).tolist() for k in ('Cs', 'Cw', 'Co', 'Cb', 'Cc', 'Ct', 'Cf', 'Cl')}
    return out

# The energy model's current-law path with BAAJA (`cl_L`), its capacity count corrected; coal is national GW. No carbon price or clean standard.
CL = {2035: dict(FIX[2035], load=5305 / 4429, wind=256.0, solar=414.0, stor=143 + 23.1, hours=5.1, firm=11.0, co2=0, coal=91.0), 2040: dict(FIX[2040], load=5644 / 4429, wind=309.0, solar=563.0, stor=209 + 23.1, hours=6.5, firm=12.0, co2=0, coal=58.0)}
# Current law as MOD-energy 0.8.0 has it (case `cl`)
CLNOW = {2035: dict(load=5306 / 4429, wind=260.2, solar=413.9, stor=139.0 + 23.1, hours=5.1, firm=12.0, co2=0, decay=9, coal=117.9, conv=6.4), 2040: dict(load=5645 / 4429, wind=330.9, solar=500.8, stor=176.8 + 23.1, hours=6.2, firm=12.6, co2=0, decay=14, coal=102.7, conv=8.0)}
# More clean supply inside the Mid-Atlantic (PJM), on top of the plan's national totals, GW by 2035; twice as much by 2040 (working choices)
PJM = dict(solar={('MIDA', 'Cs'): 25}, offshore={('MIDA', 'Co'): 5}, firm={('MIDA', 'Cf'): 5}); PJM['all'] = {**PJM['solar'], **PJM['offshore'], **PJM['firm']}
HI = (6109 - 4429) / (5567 - 4429)      # growth in MOD-energy's high-demand case against decided_L's, 2035
P = dict(build=True)
CASES = {'2035_least_none': dict(year=2035), '2035_least_nerc': dict(year=2035, ties='nerc'), '2035_least_best35': dict(year=2035, ties='best', tie_total=35), '2035_least_cheapstor': dict(year=2035, storcost=.6),
         '2035_plan_none': dict(year=2035, **P), '2035_plan_nerc': dict(year=2035, ties='nerc', **P), '2035_plan_best35': dict(year=2035, ties='best', tie_total=35, **P), '2035_plan_phase': dict(year=2035, ties='phase', **P),
         '2035_plan_best35_hi': dict(year=2035, ties='best', tie_total=35, load=HI, **P),
         '2035_plan_best35_hi_match': dict(year=2035, ties='best', tie_total=35, load=HI, match=.542, **P),
         '2035_plan_none_flex': dict(year=2035, flex=.5, **P), '2035_plan_phase_flex': dict(year=2035, ties='phase', flex=.5, **P),
         '2035_plan_none_mild': dict(year=2035, soften=.5, **P), '2035_plan_best35_mild': dict(year=2035, ties='best', tie_total=35, soften=.5, **P),
         '2040_plan_none': dict(year=2040, **P), '2040_plan_nerc': dict(year=2040, ties='nerc', **P), '2040_plan_policy35': dict(year=2040, ties='policy35', **P), '2040_plan_policy50': dict(year=2040, ties='policy50', **P),
         '2040_plan_best35_wire2': dict(year=2040, ties='best', tie_total=35, wire=2.0, **P), '2040_plan_best35': dict(year=2040, ties='best', tie_total=35, **P), '2040_plan_best70': dict(year=2040, ties='best', tie_total=70, **P),
         '2040_plan_best70_noTX': dict(year=2040, ties='best', tie_total=70, noTexas=True, **P),
         '2040_plan_none_move5': dict(year=2040, hurdle=5.0, **P), '2040_plan_policy35_move5': dict(year=2040, ties='policy35', hurdle=5.0, **P),
         '2040_plan_none_move10': dict(year=2040, hurdle=10.0, **P), '2040_plan_policy35_move10': dict(year=2040, ties='policy35', hurdle=10.0, **P),
         '2035_plan_none_fix': dict(year=2035, nat=FIX, **P), '2035_plan_nerc_fix': dict(year=2035, ties='nerc', nat=FIX, **P),
         '2040_plan_none_fix': dict(year=2040, nat=FIX, **P), '2040_plan_nerc_fix': dict(year=2040, ties='nerc', nat=FIX, **P), '2040_plan_policy35_fix': dict(year=2040, ties='policy35', nat=FIX, **P),
         '2035_law_none_fix': dict(year=2035, nat=CL, law='current', **P), '2040_law_none_fix': dict(year=2040, nat=CL, law='current', **P),
         '2035_plan_phase_fix': dict(year=2035, ties='phase', nat=FIX, **P),
         '2035_plan_phase8_fix': dict(year=2035, ties='phase8', nat=FIX, **P),
         **{f'2035_plan_phase_fix_pjm_{k}': dict(year=2035, ties='phase', nat=FIX, more=v, **P) for k, v in PJM.items()},
         '2040_plan_policy35_fix_pjm_all': dict(year=2040, ties='policy35', nat=FIX, more={a: 2 * b for a, b in PJM['all'].items()}, **P),
         **{f'2035_plan_{k}_now': dict(dict(year=2035, ties=k.split('_')[0], nat=NOW, **P), **v) for k, v in dict(none={}, none_flex=dict(flex=.5), nerc={}, phase={}, phase_flex=dict(flex=.5), best35=dict(ties='best', tie_total=35)).items()},
         '2035_plan_best35_hi_now': dict(year=2035, ties='best', tie_total=35, load=HI, nat=NOW, **P),
         **{f'2040_plan_{k}_now': dict(dict(year=2040, ties=k.split('_')[0], nat=NOW, **P), **v) for k, v in dict(none={}, nerc={}, policy35={}, policy50={}, best35=dict(ties='best', tie_total=35), best35_wire2=dict(ties='best', tie_total=35, wire=2.0), best70=dict(ties='best', tie_total=70)).items()},
         '2035_plan_best35_now15': dict(year=2035, ties='best', tie_total=35, nat=NOW15, **P), '2040_plan_best35_now15': dict(year=2040, ties='best', tie_total=35, nat=NOW15, **P), '2040_plan_none_now15': dict(year=2040, nat=NOW15, **P), '2040_plan_policy35_now15': dict(year=2040, ties='policy35', nat=NOW15, **P),
         '2035_plan_best35_hi_match_now': dict(year=2035, ties='best', tie_total=35, load=HI, match=.542, nat=NOW, **P),
         '2035_plan_none_mild_now': dict(year=2035, soften=.5, nat=NOW, **P), '2035_plan_best35_mild_now': dict(year=2035, ties='best', tie_total=35, soften=.5, nat=NOW, **P),
         '2035_plan_phase8_now': dict(year=2035, ties='phase8', nat=NOW, **P), **{f'2035_plan_phase_now_pjm_{k}': dict(year=2035, ties='phase', nat=NOW, more=v, **P) for k, v in PJM.items()},
         '2040_plan_policy35_now_pjm_all': dict(year=2040, ties='policy35', nat=NOW, more={a: 2 * b for a, b in PJM['all'].items()}, **P),
         **{f'2040_plan_{k}_move{h}_now': dict(year=2040, ties=k, hurdle=float(h), nat=NOW, **P) for k in ('none', 'policy35') for h in (5, 10)},
         '2040_plan_best70_noTX_now': dict(year=2040, ties='best', tie_total=70, noTexas=True, nat=NOW, **P), '2035_least_none_now': dict(year=2035, nat=NOW), '2035_least_best35_now': dict(year=2035, ties='best', tie_total=35, nat=NOW),
         '2035_least_cheapstor_now': dict(year=2035, storcost=.6, nat=NOW), '2035_plan_none_now15': dict(year=2035, nat=NOW15, **P),
         '2035_law_none_now': dict(year=2035, nat=CLNOW, law='current', **P), '2040_law_none_now': dict(year=2040, nat=CLNOW, law='current', **P),
         '2040_plan_none_fixdr': dict(year=2040, nat=FIXDR, **P), '2040_plan_policy35_fixdr': dict(year=2040, ties='policy35', nat=FIXDR, **P)}
# 2025's actual net imports from the other regions, TWh, added up from EIA-930's interchange files (Canada and Mexico left out)
ACTUAL25 = vec(dict(CAL=41, NWP=-11, MTN=-13, SW=-13, TEX=1, CENT=-7, MIDW=19, MIDA=-30, NY=17, NE=4, CAR=3, SE=-14, TEN=8, FLA=3))
def backcast(h):
    """Run 2025's plants on 2025's load and weather, coal included, to test how freely power should move between regions."""
    global CFS, CFW
    CFS = np.nan_to_num(np.nanmean(Z['y2025_solar'], 0)); CFW = np.nan_to_num(np.nan_to_num(Z['y2025_wind']).mean(0))
    o = solve('backcast', 2025, backcast=True, fixed='year', weeks=list(range(0, 51, 2)), hurdle=h); m = np.array([o['regions'][k]['net_import_twh'] for k in REG])
    return dict(hurdle=h, corr=round(float(np.corrcoef(ACTUAL25, m)[0, 1]), 2), miss=round(float(abs(ACTUAL25 - m).mean()), 1), flows=dict(zip(REG, m.tolist())))

def report():
    """Write results.md from the saved cases (python regional_check.py <input folder> report)."""
    O = {k: json.load(open(IN + f'out_{k}.json')) for k in CASES if os.path.exists(IN + f'out_{k}.json')}
    n = lambda o, k: sum(r[k] for r in o['regions'].values())
    t = ['# Regional siting check: results', '', 'Role: generated by `regional_check.py` (`report`); do not edit by hand. Status: a design aid for `README.md`, not a project model of record. It books nothing.', '',
         'The `plan` cases must build all the wind, solar and storage in MOD-energy\'s `decided_L` case; the `least` cases may skip any of it. `none` adds no lines between regions, `nerc` adds NERC\'s list (27.6 GW of its 35 falls between these regions), `best35` and `best70` let the program place up to that many GW, `hi` uses the high-demand case, and `noTX` bars new Texas ties. `policy35` and `policy50` are the layouts Espen chose on December 23, 2026. `phase` holds 2035 to what is far enough along to finish, 8 GW. `flex` lets half of the new large load be turned down first, `match` makes the extra data centers bring their own wind and solar, `mild` halves the extra plant failures assumed in storms, `wire2` doubles the cost of lines, `cheapstor` cuts storage\'s cost by 40%, `fix` uses the national totals with missing plants counted (`storage.md`), `fixdr` counts demand response too, and `move5` and `move10` make moving power between regions cost $5 or $10 a MWh instead of $7.', '',
         '## Cases', '', '| Case | Clean share of generation | New ties, GW | Ties\' cost, $B | New gas plants, GW | Gas burned, TWh | Wind and solar unused | Storage, GW | Yearly cost, $B |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    t += [f"| `{k}` | {o['clean_share']:.1%} | {o['ties_gw']:.1f} | {o['tie_invest_bn']:.0f} | {n(o, 'new_gas_gw'):.0f} | {o['gas_twh']:,} | {o['curtailed_pct']}% | {n(o, 'storage_gw'):.0f} | {o['cost_bn']:.1f} |" for k, o in O.items()]
    t += ['', 'Yearly cost counts new plants, storage, ties, fuel, the carbon price and the clean standard\'s $40 payment on gas power. It leaves out the fixed costs of plants standing or under construction and lines inside a region. Every case serves all load in the sampled weeks and in the replays of the February 2021, September 2022, December 2022 and June 2025 stress weeks with load 5% higher, because leaving load unserved is priced at $60,000 a MWh; that shows what adequacy takes, not that the lights are guaranteed.', '', '## Where the new ties go, GW', '', '| Case | Ties |', '| --- | --- |']
    t += [f"| `{k}` | {', '.join(f'{a} {b}' for a, b in sorted(o['ties'].items(), key=lambda z: -z[1]))} |" for k, o in O.items() if o['ties']]
    if os.path.exists(IN + 'backcast.json'):
        B = json.load(open(IN + 'backcast.json')); b = next(x for x in B if x['hurdle'] == HURDLE)
        t += ['', '## Test against 2025', '', f"With 2025's plants, load and weather, the check should send power where it really went. A cost to move power between regions was chosen to fit best: ${HURDLE:.0f} a MWh. It is fitted to the one year it is tested on, so this shows the flows are plausible, not that forecasts are right.", '',
              '| Cost to move power, $/MWh | Average miss by region, TWh | Correlation with actual flows |', '| --- | --- | --- |'] + [f"| {x['hurdle']:g} | {x['miss']} | {x['corr']} |" for x in B]
        t += ['', '| Net imports from other regions, TWh | ' + ' | '.join(REG) + ' |', '| --- |' + ' --- |' * R, '| Actual, 2025 | ' + ' | '.join(f'{v:.0f}' for v in ACTUAL25) + ' |', f'| Check, at ${HURDLE:.0f} | ' + ' | '.join(str(b['flows'][k]) for k in REG) + ' |']
    t += ['', '## Where the new gas plants go, GW', '', '| Case | Texas | Mid-Atlantic | Midwest | Southeast, Carolinas, Tennessee, Florida | Everywhere else | Total |', '| --- | --- | --- | --- | --- | --- | --- |']
    for k, o in O.items():
        g = {a: v['new_gas_gw'] for a, v in o['regions'].items()}; q = [g['TEX'], g['MIDA'], g['MIDW'], g['SE'] + g['CAR'] + g['TEN'] + g['FLA']]
        t.append(f"| `{k}` | " + ' | '.join(f'{x:.0f}' for x in q) + f' | {sum(g.values()) - sum(q):.0f} | {sum(g.values()):.0f} |')
    t += ['', '## Wholesale energy price in ordinary weeks, $ a MWh', '', 'The cost of the next unit of power, averaged over load. It includes the carbon price and the clean standard\'s $40 payment on gas power, leaves out capacity, wires and delivery, and is not a bill. Use it to compare cases, not as a forecast.', '', '| Case | Texas | Midwest | Mid-Atlantic | New England | California |', '| --- | --- | --- | --- | --- | --- |']
    t += [f"| `{k}` | " + ' | '.join(f"{o['regions'][q]['price']:.0f}" for q in ('TEX', 'MIDW', 'MIDA', 'NE', 'CAL')) + ' |' for k, o in O.items() if '_plan_' in k]
    for k in ('2035_plan_best35', '2040_plan_policy35', '2040_plan_policy50'):
        if k in O:
            t += ['', f'## By region, `{k}`', '', '| Region | Load, TWh | Peak, GW | Solar | Wind (offshore) | Storage | Gas plants (new) | New clean firm | Net imports, TWh | Clean share |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
            t += [f"| {r} | {v['demand_twh']:.0f} | {v['peak_gw']:.0f} | {v['solar_gw']:.0f} | {v['wind_gw'] + v['offshore_gw']:.0f} ({v['offshore_gw']:.1f}) | {v['storage_gw']:.0f} | {v['gas_gw']:.0f} ({v['new_gas_gw']:.0f}) | {v['firm_gw']:.0f} | {v['net_import_twh']:.0f} | {v['clean_gen_share']:.0%} |" for r, v in O[k]['regions'].items()]
            t += ['', 'Capacity in GW at year end; totals include what stands today.']
    open(os.path.join(HERE, 'results.md'), 'w').write('\n'.join(t) + '\n')

if __name__ == '__main__':
    if sys.argv[2:] == ['report']: report(); sys.exit()
    import concurrent.futures as cf
    pick = sys.argv[2:] or list(CASES)
    if pick == ['backcast']:
        with cf.ProcessPoolExecutor(int(os.environ.get('JOBS', 3))) as ex: b = list(ex.map(backcast, [.5, 5, 7, 8, 10, 15]))
        json.dump(b, open(IN + 'backcast.json', 'w')); print(*b, sep='\n'); sys.exit()
    with cf.ProcessPoolExecutor(int(os.environ.get('JOBS', 3))) as ex:
        if pick and pick[0] == 'fullyear':     # dispatch every 2025 week with the capacities a case chose
            for k in pick[1:]:
                caps = {a: np.array(b) for a, b in json.load(open(IN + f'out_{k}.json'))['_caps'].items()}
                kw = {a: b for a, b in CASES[k].items() if a != 'tie_total'}
                fs = [ex.submit(solve, k, **dict(kw, weeks=list(range(q, 51, 8)), fixed=caps, build=False)) for q in (2, 3, 4, 6)]
                o = [f.result() for f in fs]; print(k, 'four other samples of 2025 weeks (status, clean share, GWh unserved, % unused):', [(x['status'], x['clean_share'], x['ordinary_unserved_gwh'], x['curtailed_pct']) for x in o], flush=True)
            sys.exit()
        fut = {k: ex.submit(solve, k, **CASES[k]) for k in pick}
        for k, f in fut.items():
            o = f.result(); json.dump(o, open(IN + f'out_{k}.json', 'w'))
            print(k, {a: b for a, b in o.items() if a not in ('regions', '_caps', 'case')}, flush=True)
            if '-v' in os.environ.get('SHOW', ''): print(pd.DataFrame(o['regions']).T.to_string(), flush=True)
