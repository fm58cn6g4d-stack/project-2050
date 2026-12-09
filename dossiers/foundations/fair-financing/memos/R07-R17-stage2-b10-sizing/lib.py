"""Shared loader for the batch 10 sizing scripts (t1-t12): the cache of per-row household contributions (cache.py), B3
by year, the upper tier's amounts on the 2029 tax units, and the debt roll-forward on the booked path (fiscal_path.py).
Role: analysis behind memo R07-R17-stage2-b10-b3-guard (part 2). Status: a record of the sizing; books nothing.
The tree it reads is P2050_ROOT (default: this repository); the cache is B10_CACHE (default: cache.pkl beside this
file). See README.md."""
import os, pickle, sys, json, csv
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
WT = Path(os.environ.get('P2050_ROOT', HERE.parents[4])).resolve()
CACHE = Path(os.environ.get('B10_CACHE', HERE / 'cache.pkl'))
os.chdir(WT)
sys.path[:0] = [str(WT/'models/bookings'), str(WT/'models/tools'), str(WT/'models/tools/household')]
C = pickle.load(open(CACHE, 'rb'))
YEARS = list(range(2030, 2040))
S = C['S']; N = len(S)
w = np.array([h['weight'] for h in S]); WS = w.sum()
exp_ = np.array([h['expanded'] for h in S])
idx = {h['hh']: i for i, h in enumerate(S)}
gph = C['gph']; LINE = C['B3_LINE']
rows = list(C['contrib'])
CON = {r: np.array(C['contrib'][r]) for r in rows}
AF = C['af']
thr = {y: LINE * np.maximum(exp_ * gph[y], 1.0) for y in YEARS}
thr_avg = LINE * np.maximum(exp_ * C['grow'], 1.0)
def net_year(y, af=None, scale=None):
    af = af or AF
    v = np.zeros(N)
    for r in rows:
        k = af[r][y] * (scale.get(r, 1.0) if scale else 1.0)
        if k: v += k * CON[r]
    return v
NETY = {y: net_year(y) for y in YEARS}
NETAVG = sum(CON[r] for r in rows)
def b3(net, t):
    return 100 * w[net < -t].sum() / WS
def by_year(extra=None, nety=None):
    nety = nety or NETY
    return {y: b3(nety[y] + (extra[y] if extra else 0), thr[y]) for y in YEARS}
# ---- the tier
import rules as RU
L29 = C['L29']
U = C['U']
rb = json.loads((WT/'models/data/recovery-budget.json').read_text())
GDP = {r['year']: r['gdp_bn'] for r in rb['cases'][rb['adoption']['selected_architecture_case']]['rows']}
def unit_amounts(P):
    """per-unit 2029 $ (in units list order)"""
    out = np.zeros(len(U))
    cap, lo0, hi0 = RU.inc1_upper_amounts(L29, P) if P.get('indexed', True) else (P['pay_cap'], P['po_start'], P['po_end'])
    for i, u in enumerate(U):
        if u['kids'] or max(u['age_h'], u['age_s'] or 0) >= 65: continue
        pay_h = max(u['wage_h'] + u['se_h'], 0); pay_s = max(u['wage_s'] + u['se_s'], 0)
        if P.get('w2_only'): pay_h = max(u['wage_h'], 0); pay_s = max(u['wage_s'], 0)
        if P.get('flat') is not None:
            nw = (pay_h >= P.get('min_pay', 1)) + (pay_s >= P.get('min_pay', 1))
            amt = P['flat'] * nw if P.get('per_worker', True) else (P['flat'] if nw else 0)
            # optional phase-in on pay
            if P.get('phase_in'):
                amt = min(amt, P['phase_in'] * (min(pay_h, cap) + min(pay_s, cap)))
        else:
            floor = P.get('pay_floor', 0)
            amt = P['rate'] * (max(min(pay_h, cap) - floor, 0) + max(min(pay_s, cap) - floor, 0))
        lo, hi = (2*lo0, 2*hi0) if u['t_fs'] == 'joint' else (lo0, hi0)
        agi = u['t_agi']
        if P.get('agi_min') is not None and agi < (2 if u['t_fs']=='joint' else 1) * P['agi_min']: amt = 0  # (not used)
        left = 1.0 if agi <= lo else 0.0 if agi >= hi else (hi - agi) / (hi - lo)
        out[i] = amt * left
    return out
UW = np.array([u['weight'] for u in U])
UHH = [idx.get(u['hh'], -1) for u in U]
def hh_amounts(ua):
    v = np.zeros(N)
    for i, j in enumerate(UHH):
        if j >= 0 and ua[i]: v[j] += ua[i]
    return v
def cost29(ua):
    return (UW * ua).sum() / 1e9
def tier_extra(hha, prof):
    """{y: per-household $ in year y}; prof {y: multiplier (rate path relative)}"""
    return {y: hha * gph[y] * prof.get(y, 0) for y in YEARS}
def cost_path(c29, prof):
    return {y: c29 * prof.get(y, 0) * GDP[y] / GDP[2029] for y in range(2030, 2057)}
# ---- debt: fiscal_path roll-forward of the booked path
import fiscal_path as FP
BK = FP.Booked(); BASE = FP.simulate(BK)
def debt(cost):
    s = FP.simulate(BK, {y: -c for y, c in cost.items() if c})
    return {y: s[y]['debt_gdp'] for y in (2040, 2050, 2056)}, {y: s[y]['debt_gdp'] - BASE[y]['debt_gdp'] for y in (2040, 2050, 2056)}
# ---- vectorised tier
_k = np.array([bool(u['kids']) for u in U]); _old = np.array([max(u['age_h'], u['age_s'] or 0) >= 65 for u in U])
ELIG = ~_k & ~_old
PH = np.maximum(np.array([u['wage_h'] + u['se_h'] for u in U]), 0); PS = np.maximum(np.array([u['wage_s'] + u['se_s'] for u in U]), 0)
JT = np.array([u['t_fs'] == 'joint' for u in U]); AGI = np.array([u['t_agi'] for u in U])
IDX = RU.inc1_upper_amounts(L29, dict(RU.INC1_UPPER, pay_cap=20000))[0] / 20000.0    # 2026 -> 2029 (approx, for flat amounts)
HHI = np.array(UHH)
def ua_vec(pay_cap=20000, po_start=90000, po_end=130000, pay_floor=0, flat=None, joint_mult=2.0, rate=0.01):
    """per unit, 2029 $, amounts given in 2026 $ (indexed by the cap's factor). flat: $ per worker (2026 $) instead of a share."""
    cap, lo, hi = RU.inc1_upper_amounts(L29, dict(RU.INC1_UPPER, pay_cap=pay_cap, po_start=po_start, po_end=po_end))
    fl = RU.inc1_upper_amounts(L29, dict(RU.INC1_UPPER, pay_cap=pay_floor))[0] if pay_floor else 0
    if flat is None:
        amt = rate * (np.clip(PH - fl, 0, cap - fl) + np.clip(PS - fl, 0, cap - fl))
    else:
        amt = flat * IDX * ((PH >= max(fl,1)).astype(float) + (PS >= max(fl,1)).astype(float))
    lo_ = np.where(JT, joint_mult * lo, lo); hi_ = np.where(JT, joint_mult * hi, hi)
    left = np.clip((hi_ - AGI) / (hi_ - lo_), 0, 1)
    return np.where(ELIG, amt * left, 0.0)
def hh_vec(ua):
    m = HHI >= 0
    return np.bincount(HHI[m], weights=ua[m], minlength=N)
def solve_year(y, hha, target=10.0, hi=None):
    """smallest multiplier k on hha (per-hh 2029 $ at the design's unit rate) with B3_y <= target"""
    base = NETY[y]; t = thr[y]; g = gph[y]
    if b3(base, t) <= target: return 0.0
    lo_, hi_ = 0.0, (hi or 1.0)
    while b3(base + hi_ * hha * g, t) > target:
        hi_ *= 2
        if hi_ > 1e4: return float('inf')
    for _ in range(40):
        m = (lo_ + hi_) / 2
        if b3(base + m * hha * g, t) <= target: hi_ = m
        else: lo_ = m
    return hi_
def evaluate(ua, kpath, hold_after=True):
    """kpath {y: multiplier for FY2030-39}; after 2039 held at the FY2039 multiplier. returns dict"""
    hha = hh_vec(ua); c29 = (UW * ua).sum() / 1e9
    prof = {y: kpath.get(y, 0) for y in YEARS}
    for y in range(2040, 2057): prof[y] = kpath.get(2039, 0) if hold_after else 0
    by = {y: b3(NETY[y] + prof[y] * hha * gph[y], thr[y]) for y in YEARS}
    win_avg = b3(NETAVG + hha * sum(prof[y] * gph[y] for y in YEARS) / 10, thr_avg)
    cp = {y: c29 * prof[y] * GDP[y] / GDP[2029] for y in range(2030, 2057)}
    lv, d = debt(cp)
    return dict(by=by, avg=win_avg, cost=cp, lv=lv, d=d, c29=c29)
