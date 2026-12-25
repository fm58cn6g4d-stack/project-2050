"""Does the coal closing rule fit the last decade? Replays the simulator's rule (gridsim/sim.py, coal_decide) on each coal plant's own output and fuel cost and on hub power prices, 2014-2023,
and compares what it would have closed in 2016-2025 with what closed. The yearly pace limit was chosen with this test, so agreement in total is a fit, not a blind check; the timing by year and the split by owner weren't fitted.
  python3 tests/test_coal_history.py          needs GRID_RAW/hist (EIA-923 for 2014-2023, EIA's ICE hub prices for 2014-2025) and GRID_RAW/eia (EIA-860M, EIA-923 for 2024-25); writes data/results/coal_history.json
Simplifications: one price hub stands for each state; owners' prices are 85% of the hub's weekday daytime price, up to 105% for plants that run least; spare capacity is worth $30 a kilowatt-year everywhere; merchant fuel costs,
which EIA withholds, are the state's average. Scrubber upkeep is set at half the fleet having one."""
import os, io, json, zipfile, numpy as np, pandas as pd
from multiprocessing import get_context
RAW = os.environ['GRID_RAW']; H = RAW+'/hist/'; E = RAW+'/eia/'; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = pd.read_csv(HERE+'/data/assumptions.csv').set_index('key'); Y = range(2014, 2026)
CPI = dict(zip(Y, [236.7, 237.0, 240.0, 245.1, 251.1, 255.7, 258.8, 271.0, 292.7, 304.7, 313.7, 321.0]))      # consumer prices, yearly average (BLS CPI-U; 2025 rounded)
HUB = {**{s: ('PJM', 1) for s in 'PA NJ MD DE VA WV OH DC'.split()}, **{s: ('IND', 1) for s in 'IN MI IL KY MO'.split()}, **{s: ('IND', .85) for s in 'WI MN IA AR LA MS KS NE OK SD ND'.split()}, **{s: ('PJM', .95) for s in 'NC SC GA AL FL TN'.split()}, 'TX': ('ERCOT', 1), **{s: ('MIDC', 1) for s in 'MT WY UT ID WA OR'.split()}, **{s: ('PV', 1) for s in 'AZ NM NV CO CA'.split()}, **{s: ('NE', 1) for s in 'MA NH CT ME RI VT NY'.split()}}
REG = {**{s: 'PJM' for s in 'PA NJ MD DE VA WV OH DC KY'.split()}, **{s: 'MISO' for s in 'IN MI IL WI MN IA MO AR LA MS'.split()}, **{s: 'SPP' for s in 'KS NE OK SD ND'.split()}, 'TX': 'ERCOT', **{s: 'Southeast' for s in 'NC SC GA AL TN FL'.split()}, **{s: 'Northwest' for s in 'MT WY UT ID WA OR NV'.split()}, **{s: 'Southwest' for s in 'AZ NM CO'.split()}, **{s: 'Northeast' for s in 'MA NH CT ME NY'.split()}}


def plants(y):
    z = zipfile.ZipFile(H+f'f923_{y}.zip' if y < 2024 else E+f'923_{y}.zip'); x = pd.ExcelFile(io.BytesIO(z.read(next(q for q in z.namelist() if '2_3_4_5' in q))))
    def sheet(k):
        s = next(q for q in x.sheet_names if q.startswith(k)); r = pd.read_excel(x, s, header=None, nrows=12); h = next(i for i in range(12) if r.iloc[i].astype(str).str.strip().str.lower().isin(['plant id']).any()); d = pd.read_excel(x, s, header=h); d.columns = [' '.join(str(c).split()).lower() for c in d.columns]; return d
    a = sheet('Page 1 Gen'); col = lambda f: next(c for c in a.columns if f(c)); a = a[a[col(lambda c: 'aer' in c or 'mer fuel' in c)].isin(['COL', 'WOC'])]; num = lambda d, c: pd.to_numeric(d[c], errors='coerce')
    a = a.assign(mwh=num(a, col(lambda c: c.startswith('net generation'))).fillna(0), btu=num(a, col(lambda c: c.startswith('elec fuel consumption mmbtu'))).fillna(0)); G = a.groupby('plant id')[['mwh', 'btu']].sum(); G['st'] = a.groupby('plant id')[col(lambda c: 'state' in c)].first()
    b = sheet('Page 5'); b = b[b['fuel_group'].astype(str).str.strip().eq('Coal')]; b = b.assign(q=num(b, 'quantity')*num(b, 'average heat content'), c=num(b, 'fuel_cost')); b = b[b.c.notna() & b.q.gt(0)]; b = b.assign(v=b.c*b.q/100); st = next(c for c in b.columns if 'state' in c and 'mine' not in c)
    f = lambda k: (lambda s: s.v/s.q)(b.groupby(k)[['v', 'q']].sum()); ok = lambda s: s.where(s.between(.7, 6)); G['fuel'] = ok(f('plant id').reindex(G.index)).fillna(ok(G.st.map(f(st)))).fillna(b.v.sum()/b.q.sum()); return G.rename_axis('pid').reset_index().assign(year=y)


def hub(y):
    d = pd.read_excel(H+f'ice{y}.xls'+('' if y < 2017 else 'x')); c = d.columns; d = d[d[c[0]].notna()]; h = d[c[0]].str.lower(); k = np.select([h.str.contains(t) for t in ('pjm', 'indiana', 'nepool', 'mid c', 'palo', 'ercot')], ['PJM', 'IND', 'NE', 'MIDC', 'PV', 'ERCOT'], ''); t = pd.to_datetime(d[c[2]])
    q = pd.DataFrame(dict(k=k, m=t.dt.month, y=t.dt.year, v=pd.to_numeric(d[c[6]], errors='coerce'))); return q[q.y.eq(y)].groupby(['k', 'm']).v.mean().groupby('k').mean().rename(y)      # months weigh the same however many days traded


def units():
    r = [pd.read_excel(E+'860m_nov.xlsx', s, header=2) for s in ('Operating', 'Retired')]; U = pd.concat([d[d.Technology.astype(str).str.contains('Coal')] for d in r]).rename(columns={'Plant ID': 'pid', 'Generator ID': 'gid', 'Net Summer Capacity (MW)': 'mw', 'Operating Year': 'y0', 'Plant State': 'st', 'Sector': 'sector', 'Retirement Year': 'gone'})
    U['mw'], U['gone'] = pd.to_numeric(U.mw, errors='coerce'), pd.to_numeric(U.gone, errors='coerce'); U = U[U.sector.isin(['Electric Utility', 'IPP Non-CHP', 'IPP CHP']) & U.mw.gt(25) & U.st.isin(REG)].reset_index(drop=True); U['kind'] = np.where(U.sector.str.startswith('IPP'), 'merchant', 'utility'); U['reg'] = U.st.map(REG); return U


def main():
    with get_context('spawn').Pool(3) as p: G = pd.concat(p.map(plants, Y, chunksize=1)); I = pd.concat(p.map(hub, Y), axis=1).T
    U = units(); I['ERCOT'] = I.ERCOT.fillna(I.IND*.9); alive = lambda y: U[(U.y0 <= y) & ~(U.gone <= y)]; G = G[G.st.isin(HUB) & G.mwh.gt(0)].merge(pd.concat([alive(y).groupby('pid').mw.sum().reset_index().assign(year=y) for y in Y]), on=['pid', 'year'])
    f = G.year.map(lambda y: CPI[2025]/CPI[y]); cf = (G.mwh/G.mw/8760).clip(0, 1); price = np.array([I.loc[y, HUB[s][0]]*HUB[s][1] for y, s in zip(G.year, G.st)])*(.85+.2*(1-cf)); G['earn'] = ((price-G.fuel*(G.btu/G.mwh).clip(8.5, 14))*f-A.value['vom_coal'])*G.mwh/G.mw/1e3+30.
    e = G.pivot_table(index='pid', columns='year', values='earn').reindex(columns=Y).ffill(axis=1); a0 = alive(2015); a0 = a0[a0.pid.isin(e.index)].reset_index(drop=True); fom = lambda y: (A.value['fom_coal_a']+A.value['fom_coal_capex']+.126*(y-a0.y0.values)+5.7*.5)*1.30; mar = {y: a0.pid.map(e[y]).values-fom(y) for y in Y}
    def replay(pace, merchant=0., utility=None):
        tol = np.where(a0.kind.eq('merchant'), merchant, A.value['coal_stick_iou'] if utility is None else utility); neg = np.zeros(len(a0)); gone = np.full(len(a0), np.inf); mw = a0.mw.values
        for y in range(2014, 2024):
            neg = np.where(mar[y] < -tol, neg+1, 0); c = (neg >= 2) & np.isinf(gone)
            for r in a0.reg.unique():
                m = a0.reg.values == r; lim = pace*mw[m & (gone > y)].sum()+300; j = np.where(c & m)[0]; j = j[np.argsort((mar[y]+tol)[j])]; t = 0
                for i in j:
                    if t+mw[i] <= lim: t += mw[i]; gone[i] = y+A.value['coal_notice']
        return gone
    act = a0.gone.between(2016, 2025).values; mw = a0.mw.values/1e3; T = lambda m: round(float(mw[m].sum()), 1); K = {k: a0.kind.eq(k).values for k in ('merchant', 'utility')}
    def row(n, g): c = (g >= 2016) & (g <= 2025); return dict(name=n, total=T(c), **{k: T(c & v) for k, v in K.items()}, hit=round(T(c & act)/max(T(c), .1), 2), years={y: T(g == y) for y in range(2016, 2026)})
    P = [row('What closed', a0.gone.values), row(f"The rule at {A.value['coal_pace']:.0%} a year", replay(A.value['coal_pace']))]+[row(f'The rule at {x:.0%} a year', replay(x)) for x in (A.low['coal_pace'], .22)]+[row('The rule, no loss tolerated by utilities', replay(A.value['coal_pace'], utility=0.)), row('The rule, twice the loss tolerated', replay(A.value['coal_pace'], utility=60.))]
    b = pd.DataFrame({y: alive(y-1).groupby('reg').mw.sum() for y in range(2015, 2026)}); s = (pd.DataFrame({y: U[U.gone == y].groupby('reg').mw.sum() for y in range(2015, 2026)}).reindex(b.index).fillna(0)/b).where(b > 5000).values; s = s[~np.isnan(s)]
    o = dict(rows=P, start_gw=T(mw > 0), share_all=round(T(act)/T(mw > 0), 2), regional_pace=dict(median=round(float(np.median(s)), 3), p90=round(float(np.quantile(s, .9)), 3), max=round(float(s.max()), 3)), national_best=round(float((U[U.gone.between(2015, 2025)].groupby('gone').mw.sum()/pd.Series({y: alive(y-1).mw.sum() for y in range(2015, 2026)})).max()), 3))
    json.dump(o, open(HERE+'/data/results/coal_history.json', 'w'), indent=1); [print(r) for r in P]; print({k: v for k, v in o.items() if k != 'rows'})


if __name__ == '__main__': main()
