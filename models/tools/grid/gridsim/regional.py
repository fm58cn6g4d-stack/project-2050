"""Sets the plan's results beside the regional design (dossiers/clean-power/regional/results.md: cases 2035_plan_best35 and 2040_plan_policy35, the layout Espen chose), in its 14 regions.
Zones follow state and grid-operator lines, so edges differ a little from its balancing areas.   python3 -m gridsim.regional"""
import json
from .base import *
from . import world as w
from .runs import OUT
STATE = dict(CA='CAL', WA='NWP', OR='NWP', MT='MTN', ID='MTN', WY='MTN', UT='MTN', NV='MTN', CO='MTN', AZ='SW', NM='SW', NC='CAR', SC='CAR', TN='TEN', FL='FLA', GA='SE', AL='SE', MS='SE')
GRID = dict(ERCOT='TEX', SPP='CENT', MISO='MIDW', PJM='MIDA', NYISO='NY', ISONE='NE')


def region(z):
    t = Z.transreg[ZI[z]]
    return GRID[t] if t in GRID and ST[z] not in ('MT', 'WY') else STATE.get(ST[z], 'MIDW')


RG = [region(z) for z in ZS]; CLEAN = ('wind', 'solar', 'offwind', 'hydro', 'nuclear', 'geo')
if __name__ == '__main__':
    O = json.load(open(OUT+'/plan.json'))['out']; d = pd.read_csv(DATA+'/regional_draft.csv'); R = []
    for r in d.itertuples():
        i = np.array([g == r.id for g in RG]); q = dict(id=r.id, n=r.name, zones=[z for z, k in zip(ZS, i) if k])
        for y, s in ((2035, '35'), (2040, '40')):
            o = O[str(y)]; c = lambda *t: float(sum(np.array(o['cap'][x], float)[i].sum() for x in t)/1e3); g = {k: float(np.array(v, float)[i].sum()) for k, v in o['gen'].items()}
            q['here'+s] = dict(load=round(float(np.array(o['load'], float)[i].sum())), solar=round(c('solar')), wind=round(c('wind', 'offwind')), storage=round(c('battery', 'ldes', 'psh')), clean=round((sum(g[k] for k in CLEAN)+.9*g['gasccs'])/sum(g.values())*100))
            q['draft'+s] = {k: int(getattr(r, k+s)) for k in ('load', 'solar', 'wind', 'storage', 'clean')}
        R.append(q); print(q['n'], q['zones'], q['here35'], q['draft35'])
    json.dump(R, open(HERE+'/web/data/regional.json', 'w'), ensure_ascii=False, separators=(',', ':'))
