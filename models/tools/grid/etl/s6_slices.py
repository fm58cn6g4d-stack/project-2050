"""Time slices for the forward model: 8 representative days from 2016-2023 (weighted to a full year) and 4 stress events of two days each, in 3-hour
blocks, for demand, wind, solar and temperature by zone. Stress events: Winter Storm Uri (February 15-16, 2021), Winter Storm Elliott (December 23-24,
2022), and the worst low-wind, low-sun winter pair of days in the record (found here), and each interconnection's hottest pair of summer days; plus a western heat wave (September 5-6, 2022) in the week library.
Writes slices.npz (raw) and data/slices.json; week library weeks.npz with full 168-hour stress weeks and a normal and hot week."""
import json, sys, numpy as np, pandas as pd
sys.path.insert(0, '..')
from gridsim.base import *
E_ = pd.read_csv(DATA+'/zone_energy.csv').twh_2025.values
W = np.load(RAW+'/demand_wy_shape.npy'); T = np.stack([temps(y) for y in range(2016, 2024)])
CF = {t: np.load(RAW+f'/cf_{t}.npy') for t in ('wind', 'solar', 'offwind')}; C = {t: json.load(open(RAW+f'/cf_{t}_cols.json')) for t in CF}
nat = (W*E_[None, :, None]).sum(1)/E_.sum(); D = lambda x: x.reshape(8, 365, 24)
def fleet(t, k=1):   # a national shape: resource-weighted mean of new-site columns
    b = pd.read_csv(DATA+f'/vre_bins_{t}.csv'); b = b[b.bin <= 2]; j = [C[t].index(f'{z}|{i}') for z, i in zip(b.zone, b.bin)]; w = np.minimum(b.gw_potential.values, 20*E_[[ZI[z] for z in b.zone]]/100); return np.einsum('j,yjh->yh', w/w.sum(), CF[t][:, j])
reg = {'E': ['PJM', 'NYISO', 'ISONE'], 'S': ['SERTP', 'FRCC'], 'M': ['MISO', 'SPP'], 'T': ['ERCOT'], 'W': ['CAISO', 'NorthernGrid', 'WestConnect']}; ri = {k: np.where(Z.transreg.isin(v))[0] for k, v in reg.items()}
F = []
for k, i in ri.items():
    F.append(1.6*np.einsum('z,yzh->yh', E_[i]/E_[i].sum(), W[:, i]))
    for t, g in (('wind', 1.), ('solar', 1.)):
        j = [n for n, c in enumerate(C[t]) if c.endswith(('|1', '|2')) and ZI[c.split('|')[0]] in set(i)]; F.append(g*CF[t][:, j].mean(1))
X = np.concatenate([D(f)[..., ::1].reshape(8*365, 8, 3).mean(-1) for f in F], 1)
wi, so = fleet('wind'), fleet('solar'); net = nat-.55*wi/wi.mean()-.25*so/so.mean(); d2 = D(net).mean(-1).reshape(-1); wint = np.array([(k % 365) < 59 or (k % 365) > 333 for k in range(8*365)])
pair = d2[:-1]+d2[1:]; pair[~wint[:-1]] = -9; uri = 5*365+45; ell = 6*365+356
for u in (uri, ell): pair[u-4:u+5] = -9
worst = int(pair.argmax()); name = lambda k: str((pd.Timestamp(f'{2016+k//365}-01-01')+pd.Timedelta(days=k % 365+(1 if (2016+k//365) % 4 == 0 and k % 365 >= 59 else 0))).date()); print('worst low-wind low-sun winter pair', name(worst))
ev = {'Winter Storm Uri': uri, 'Winter Storm Elliott': ell, 'Low-wind, low-sun winter days': worst, 'Western heat wave': 6*365+247, }
# representative days: k-medoids on the features, 8 clusters, seeded
rng = np.random.default_rng(1); S = X[:, X.std(0) > 1e-3]; S = S/S.std(0); N = len(S); K = 8; best = None
for tr in range(12):
    m = rng.choice(N, K, replace=False)
    for _ in range(25):
        a = ((S[:, None]-S[m][None])**2).sum(-1); l = a.argmin(1); n2 = np.array([m[k] if not (l == k).any() else np.where(l == k)[0][((S[l == k]-S[l == k].mean(0))**2).sum(1).argmin()] for k in range(K)])
        if (n2 == m).all(): break
        m = n2
    c = a.min(1).sum()
    if best is None or c < best[0]: best = (c, m.copy(), np.bincount(l, minlength=K))
m, w = best[1], best[2]/N*365; o = np.argsort(m % 365); m, w = m[o], w[o]; days = list(m)+[uri, uri+1, ell, ell+1, worst, worst+1]
# summer peak: each interconnection's own hottest-demand pair of days (they trade almost nothing with each other, so they can be shown together)
hot = {}
for ic in ('eastern', 'western', 'texas'):
    j = np.where(Z.interconnect == ic)[0]; pk = (W[:, j]*E_[j][None, :, None]).sum(1).reshape(8, 365, 24).max(-1).reshape(-1); ok = np.array([150 < k % 365 < 270 for k in range(8*365)]); q = (pk[:-1]+pk[1:])*ok[:-1]; hot[ic] = int(q.argmax()); print('hottest pair', ic, name(hot[ic]))
print('representative days', [(name(k), round(x, 1)) for k, x in zip(m, w)])
one = lambda A, k: A[k//365][..., (k % 365)*24:(k % 365+1)*24].reshape(A.shape[1], 8, 3).mean(-1)
def cut(A, zcol=None):
    zc = np.arange(len(Z)) if zcol is None else zcol; ic = Z.interconnect.values[zc]; H = [np.stack([one(A, hot[c]+d)[i] for i, c in enumerate(ic)]) for d in (0, 1)]
    return np.stack([one(A, k) for k in days]+H, 1).reshape(A.shape[1], -1)
load = cut(W); R = 8*8; wt = np.repeat(w, 8)*3
load[:, :R] *= (8760/ (load[:, :R]@wt))[:, None]    # each zone's yearly energy is exact
out = dict(load=load, temp=cut(T), wt=wt, month=np.repeat([MON[(k % 365)*24] for k in days]+[7, 7], 8), days=np.array(days))
for t in CF:
    c = cut(CF[t], np.array([ZI[x.split('|')[0]] for x in C[t]])); mean = CF[t].mean((0, 2)); f = mean/np.maximum(c[:, :R]@wt/8760, 1e-4)
    for _ in range(4): c[:, :R] = np.clip(c[:, :R]*np.clip(f, .6, 1.6)[:, None], 0, 1); f = mean/np.maximum(c[:, :R]@wt/8760, 1e-4)
    out[t] = c; print(t, 'energy error after scaling', float(np.abs(c[:, :R]@wt/8760/mean-1).max()))
np.savez(RAW+'/slices.npz', **out); json.dump(dict(rep=[dict(date=name(k), days=float(x)) for k, x in zip(m, w)], stress=[dict(name=k, date=name(v)) for k, v in ev.items() if k != 'Western heat wave']+[dict(name='Summer peak', date=', '.join(f'{c} {name(v)}' for c, v in hot.items()))]), open(DATA+'/slices.json', 'w'), indent=1)
wk = {'Winter Storm Uri': uri-3, 'Winter Storm Elliott': min(ell-3, 7*365-7), 'Western heat wave': ev['Western heat wave']-3, 'Low-wind, low-sun winter days': worst-3, 'A typical spring week': 7*365+105, 'A typical hot week': 7*365+205}
g = lambda A, k: A.transpose(1, 0, 2).reshape(A.shape[1], -1)[:, k*24:(k+7)*24]
np.savez(RAW+'/weeks.npz', names=np.array(list(wk)), start=np.array([name(k) for k in wk.values()]), month=np.array([MON[(k % 365)*24] for k in wk.values()]), load=np.stack([g(W, k) for k in wk.values()]), temp=np.stack([g(T, k) for k in wk.values()]), **{t: np.stack([g(CF[t], k) for k in wk.values()]) for t in CF})
