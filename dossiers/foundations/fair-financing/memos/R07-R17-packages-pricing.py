#!/usr/bin/env python3
"""Scratch pricing of memo R07-R17-packages (read-only on the repository; prints results; books nothing).

Role: the reproducible record behind `R07-R17-packages.md` and `../notes/r07-r17-unbooked.md`. Status: analysis, not part
of the common rebuild. Part 1 solves each package's VAT step with `models/tools/goal_cost.py --estimate` (the quick
estimate); part 2 reads the household tests (B3, D3, A2) for each package, as memo B3-levers' script does.
Run from the repository root after the common rebuild (part 2 reads build/ledger.json):
    python3 dossiers/foundations/fair-financing/memos/R07-R17-packages-pricing.py [target] [corrections scale] [nohh] [c5scale]
target defaults to 97 (% of GDP in FY2056); the scale multiplies the audit's corrections C1-C7 (1 = central, about
+4.8 points; 1.8 = the high end, about +9; 0.4 = the low end, about +2; 0 = without them); "nohh" skips part 2; "c5scale" runs the C5 sensitivity (the price step grows with the VAT rate).
"""
import subprocess, re, sys, json
UNBOOKED = ['once:2032:-27.8', 'once:2033:-49.6', 'once:2034:-52.8', 'once:2035:-41.6', 'once:2036:-28.5', 'once:2037:-13.3', 'once:2035:-95.7', 'once:2036:-81.9', 'once:2037:-75.3', 'once:2038:-50.5', 'once:2039:-10.3', 'yearly:2032:0.002', 'once:2029:1.5', 'once:2030:5', 'once:2031:5', 'once:2032:5', 'once:2033:-5', 'once:2034:-5', 'once:2035:-5', 'yearly:2031:0.016', 'yearly:2032:0.010', 'yearly:2033:0.010', 'yearly:2034:0.039', 'yearly:2035:0.039', 'yearly:2037:0.014', 'yearly:2040:0.014', 'yearly:2045:0.012', 'yearly:2050:0.009', 'yearly:2036:0.025', 'once:2031:3.25', 'once:2031:-16', 'once:2032:3.9', 'once:2033:9.4', 'once:2034:9.4', 'once:2035:9.4', 'once:2031:-0.1', 'once:2032:-0.9', 'once:2033:-1.7', 'once:2034:-1.2', 'once:2035:-0.2', 'once:2031:0.2', 'once:2032:0.2', 'once:2033:0.2', 'once:2034:0.2', 'once:2035:0.2', 'once:2036:0.2', 'once:2037:0.2', 'once:2038:0.2', 'once:2030:-3', 'once:2031:-2', 'once:2033:2.5', 'once:2034:2.5', 'once:2030:0.15', 'once:2031:0.15', 'once:2032:0.15', 'once:2033:0.15', 'once:2034:0.15', 'once:2035:0.15', 'once:2036:0.15', 'once:2037:0.15', 'once:2038:0.15', 'once:2039:0.15', 'once:2029:0.15', 'once:2030:0.25', 'once:2031:0.3', 'once:2032:0.3', 'once:2033:0.25', 'once:2034:0.15', 'once:2035:0.1', 'once:2032:-0.81', 'once:2033:-1.01', 'once:2034:-1.24', 'once:2035:-1.47', 'once:2036:-1.53', 'once:2037:-1.60', 'once:2038:-1.25', 'once:2039:-0.65', 'once:2030:2', 'once:2036:-2', 'yearly:2029:0.00083', 'once:2029:1.25', 'once:2030:-0.35']   # the unbooked list, central case (notes/r07-r17-unbooked.md)
# The estimation-bias audit's corrections C1-C7 (dossiers/foundations/notes/estimation-bias-audit.md part 4), each
# calibrated to the audit's own FY2040 and FY2056 points: together about +2.0 and +4.8.
CORRECTIONS = {'C1': ['yearly:2030:0.13'],      # G1 to JCT's score: +1.5 / +3.8
               'C2': ['yearly:2030:0.027'],     # G5's buyback half to JCT: +0.3 / +0.8
               'C3': ['yearly:2041:0.088'],     # flat-rate rows grow with GDP after FY2039: 0 / +1.5
               'C4': ['yearly:2041:-0.10'],     # the health line at its own cap after FY2039: 0 / -1.7
               'C5': ['yearly:2035:0.059'],     # the VAT's price step, net: +0.4 / +1.4
               'C6': ['once:2036:215'],         # CLI-1 to the energy model's count: +0.5 / +0.5
               'C7': ['yearly:2030:-0.052']}    # the child benefit to the outside score: -0.6 / -1.5
SCALE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
def scaled(items, f):
    out = []
    for i in items:
        k, y, a = i.split(':')
        out.append('%s:%s:%.5f' % (k, y, float(a) * f))
    return out
CORR = scaled(sum(CORRECTIONS.values(), []), SCALE)
LEVERS = {'SURMOVE': ['once:2037:-169.7', 'once:2038:-176.1', 'once:2039:-182.7'],   # the AGI surtax from FY2037, not FY2040
          'SUR3': ['yearly:2037:-0.175'],                                           # a third surtax point from FY2037
          'G11L': ['yearly:2031:-0.04'],                                            # G11 below billionaires, central
          'ENV': ['yearly:2033:-0.05', 'yearly:2035:-0.05'],                        # do fewer things well, an envelope
          'R75': ['yearly:2040:-0.309']}                                            # base rate +0.75 from FY2040 (G28)
PACKAGES = {'P1': ['SURMOVE', 'G11L'], 'P2': ['SURMOVE', 'SUR3', 'G11L', 'ENV'], 'P3': ['SURMOVE', 'G11L', 'ENV', 'R75']}
def vat(v): return ['yearly:2035:%.4f' % (-0.0595 * v), 'yearly:2036:%.4f' % (-0.0595 * v)]   # 0.119% of GDP a point, phased in
def est(items):
    a = []
    for i in items: a += ['--estimate', i]
    out = subprocess.run(['python3', 'models/tools/goal_cost.py'] + a, capture_output=True, text=True).stdout
    return float(re.search(r'→ about ([\d.]+)%', out).group(1)), out.split('. About')[-1].strip()
target = float(sys.argv[1]) if len(sys.argv) > 1 else 97.0
# "c5scale": the C5 sensitivity. The audit sized the VAT's price step (C5) at the booked 2.88%; here it grows in
# proportion to the rate, so a VAT step of m points adds C5 x m / 2.88 more.
def c5extra(m):
    if 'c5scale' not in sys.argv:
        return []
    return ['yearly:2035:%.5f' % (0.059 * SCALE * m / 2.88)]
SOLVED = {}
for name, ls in PACKAGES.items():
    base = UNBOOKED + CORR + sum((LEVERS[l] for l in ls), [])
    lo, hi = 0.0, 15.0
    for _ in range(14):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if est(base + vat(m) + c5extra(m))[0] > target else (lo, m)
    SOLVED[name] = round(hi, 2)
    print(name, 'VAT +%.2f' % hi, '(rate %.2f%%)' % (2.88 + hi), '|', est(base + vat(hi) + c5extra(hi))[1])
print('starting point (list and corrections, no package) |', est(UNBOOKED + CORR)[1])
if 'nohh' in sys.argv:
    sys.exit(0)

# ---- part 2: the household tests
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT/'models/bookings'), str(ROOT/'models/tools'), str(ROOT/'models/tools/financing-protection'), str(ROOT/'models/tools/household')]
import household_distribution as HD
import take_home_views as THV
import fiscal_revision as FR
D, opts, drop, rows, R_, hh, HFm, PP = HD.setup()
B = hh.B; H = B['households']
base = HD.household_bases(B, HFm, PP)
old = {}
for u in B['units']:
    if max(u['age_h'], u['age_s'] or 0) >= 65: old[u['hh']] = True
grow = (PP.per_household('gdp', 2034, 2029) + PP.per_household('gdp', 2035, 2029)) / 2
grp = lambda h: h['children'] == 0 and h['wages'] > 0 and not old.get(h['hh'])
def b3(netv, line=0.03):
    S = [h for h in H if grp(h) and h['g5'] <= 4]; w = sum(h['weight'] for h in S)
    return round(100 * sum(h['weight'] for h in S if netv[h['hh']] < -line * max(h['expanded'] * grow, 1.0)) / w, 2)
def fifths(netv):
    out = {}
    for g in range(1, 6):
        S = [h for h in H if h['g5'] == g]; w = sum(h['weight'] for h in S)
        out['Q%d' % g] = round(sum(h['weight'] * netv[h['hh']] for h in S) / w)
    return out
def scaled(changes, extra_rows=None):
    rr = {k: dict(v) for k, v in rows.items()}
    for rid, f in changes.items():
        rr[rid] = dict(rr[rid], parts=[(k, tn * f) for k, tn in rr[rid]['parts']])
    for rid, r in (extra_rows or {}).items(): rr[rid] = r
    net, _ = HD.spread(D, rr, H, base)
    return net
HD.ROW_CHANNEL['SURX'] = 'taxes'
net0, _ = HD.spread(D, rows, H, base)
res = {'booked': dict(b3=b3(net0), d3=fifths(net0))}
VAT0, R0 = FR.VAT_RATE, FR.FP.R_BOOKED
print('booked VAT', VAT0, 'R', R0, res['booked'])
# A2 machinery
th_rows = THV.build()
mat = FR.Mature(); th = FR.TakeHome(mat)
bkp = FR.booking(); top0 = sum(bkp[k][2040] for k in FR.BOOKED_MIX)
def a2_with(R=None, vat=None, top=None):
    R = R0 if R is None else R; vat = VAT0 if vat is None else vat; top = top0 if top is None else top
    b0 = {r['u']['tid']: r['today'] - r['plan'] - r['extra'] for r in th.units_detail(R0, VAT0, top0)}
    b1 = {r['u']['tid']: r['today'] - r['plan'] - r['extra'] for r in th.units_detail(R, vat, top)}
    n = a = 0.0; d = 0.0; dn = 0.0
    for x in th_rows['rows']:
        if x['q'] == 'Q5': continue
        t = x['u']['tid']; v = x['views']['a2'] + b1[t] - b0[t]
        n += x['w']; a += x['w'] * (v >= 0); d += x['w'] * (b1[t] - b0[t])
    return round(100 * a / n, 1), round(d / n)
res['booked']['a2'] = a2_with()
print('a2 booked', res['booked']['a2'], 'top0', top0)
# surtax row: 2 points above $100K/$200K, FY2037-39, on the 'surtax' proxy key, scaled from DEDg (95B/yr) -> 190B/yr
ded_tn = rows['DEDg']['parts'][0][1]
def surtax_row(points):
    return {'SURX': dict(side='cost', parts=[('surtax', ded_tn * 95 * points / 95 / 1.0 * (1.0))], label='surtax')}
L = {}
def sx(points): return {'SURX': dict(side='cost', parts=[('surtax', ded_tn * points)], label='s')}
for name, dv, sur, a2kw in (('P1', SOLVED['P1'], 2, {}), ('P2', SOLVED['P2'], 3, {'top': top0 + 95}), ('P3', SOLVED['P3'], 2, {'R': R0 + 0.75})):
    f = (VAT0 + dv) / VAT0
    net = scaled({'VATg': f, 'VATRg': f}, sx(sur))
    a2 = a2_with(vat=VAT0 + dv, **a2kw)
    res[name] = dict(b3=b3(net), b3_2pct=b3(net, 0.02), d3=fifths(net), a2=a2)
    print(name, res[name], flush=True)
