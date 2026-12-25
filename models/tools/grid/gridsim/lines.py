"""Power lines move through stages: need identified, cost shared, permits, equipment ordered, construction, energized. Named projects come from
data/research/transmission_projects.csv; further lines start when the year's price differences between two zones pay for them, or when a law requires them."""
import numpy as np, pandas as pd, zlib
from .base import *
STAGES = ['need identified', 'cost shared', 'permits', 'equipment ordered', 'construction', 'energized']
KM = {(min(a, b), max(a, b)): i for i, (a, b, t) in enumerate(zip(LK.ia, LK.ib, LK.type)) if t == 'AC'}
KD = {(min(a, b), max(a, b)): i for i, (a, b) in enumerate(zip(LK.ia, LK.ib))}
TREG = Z.transreg.tolist(); INTER = np.array([TREG[a] != TREG[b] for a, b in zip(LK.ia, LK.ib)])
KVMW = {345: 1500, 500: 2000, 525: 2000, 765: 4500, 230: 700, 138: 300}   # transfer added by one new line, MW (labeled assumption, from ReEDS conductor ratings and typical loading limits)


def named():
    """Named projects mapped to zone pairs. A project inside one zone, or with no stated transfer gain, helps local connections, not transfers."""
    t = pd.read_csv(DATA+'/research/transmission_projects.csv'); from .geo import zone_at; out = []
    for i, r in t.iterrows():
        a, b = zone_at(r.from_lat, r.from_lon), zone_at(r.to_lat, r.to_lon); k = None
        if a is not None and b is not None and a != b: k = KD.get((min(a, b), max(a, b)))
        if r['name'] == 'Southern Spirit': a, b = ZI['TX_ERCOT_E'], ZI['MS']; k = KD[(min(a, b), max(a, b))]
        if r['name'].startswith(('Champlain', 'New England Clean')): k = None   # these bring in Canadian power: counted as imports
        mw = r.mw_transfer_added if r.mw_transfer_added == r.mw_transfer_added else None; src = 'stated' if mw else 'typical for its voltage (assumption)'
        if r['name'].startswith('ERCOT') and k is not None and {ZS[a], ZS[b]} == {'TX_ERCOT_E', 'TX_ERCOT_W'}: mw = 1320.; src = 'ERCOT plans 16,200 MW of West Texas export by 2030 against 12,240 for 2027, shared among its three 765 kV lines'
        if mw is None and k is not None and r.type in ('AC', '765AC'): mw = KVMW.get(int(r.kv) if r.kv == r.kv else 345, 1500)*.6
        y = r.expected_energized_year if r.expected_energized_year == r.expected_energized_year else r.year_high if r.year_high == r.year_high else None
        if y is None: y = {'construction': 2030, 'permits': 2033, 'cost shared': 2035}.get(r.stage_dec2026)
        assert not (k is not None and y and not mw and r.stage_dec2026 != 'cancelled'), r['name']      # every dated line on a modeled corridor needs a size
        out.append(dict(id=f'N{i}', name=r['name'], a=a, b=b, link=k, mw=float(mw or 0), mwsrc=src, miles=float(r.miles) if r.miles == r.miles else 0., kv=r.kv, type=r.type, stage=r.stage_dec2026, year=y, geo=[r.from_lat, r.from_lon, r.to_lat, r.to_lon], source=r.source_url, inter=bool(INTER[k]) if k is not None else False))
    return out


def durations(p, phi, staff, kind, y, texas=False, tx_permit=2.):
    """Years in each stage for a line starting in year y. phi: BAAJA's effect that year (0-1); staff: permitting staff as a share of target."""
    tex = kind != 'inter' and texas; pc = phi if y >= 2030 else 0.       # joint plans and cost sharing between regions start about 2030 (section 2103: rule mid-2027, filings December 2028)
    if tex: phi = 0.
    if kind == 'reconductor': d = [.5, .5, 1.5-1.2*phi, .8, 1.2, 0]                      # section 2102: no review in existing rights-of-way
    else:
        d = [1., 2.5-1.5*(0 if tex else pc if kind == 'inter' else phi), tx_permit if tex else 5.-2.5*phi, 1., 3., 0]                                    # 2103/2106 cost sharing; 2101 and title I permits: 5 years before, 2.5 under the law at full staff (baaja_paths.csv)
        if kind == 'inter': d[1] += 1.5-1.*pc
        if p['gridlaw'] and kind == 'inter' and y >= 2030: d[1] = min(d[1], 1.)
    if p['delivery'] and y >= 2028-p['delivery_lead']: d[3] = max(.3, d[3]-.7)            # CLI-14.03: transformers and switchgear ordered early in a pool
    return d


def stall(link, k, p, phi, kind, tie=False):
    """Whether a new line stalls for want of cost sharing or a permit. Same draw for the same line in every case, so cases compare cleanly."""
    u = (zlib.crc32(f'{link}-{k}'.encode()) % 1000)/1000; base = {'inter': .55, 'intra': .30, 'reconductor': .05}[kind]; return u < (.85 if tie else base*(1-.65*phi))   # ties into the Texas grid need the state's own agreement, which federal siting law does not reach
