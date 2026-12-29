"""Does the trend run rest on one source? The population model takes each state's share from UVA's projections. This repeats the plan's trend run with state totals from the two county projections instead
(models/tools/population/run.py --states counties), and looks at the same storm weeks. It is a check: nothing else reads it, and the other runs and their fingerprint stay as they are.
  python3 -m gridsim.people_states people <people-without-uva.csv>      # writes data/people_zone_without_uva.csv
  python3 -m gridsim.people_states run                                  # one full run
  python3 -m gridsim.people_states compare                              # writes data/results/people_states.json"""
import hashlib, json, os, sys, numpy as np, pandas as pd
from .base import *
from . import world as w, runs, people as Q
NAME, FILE = 'plan~people=trend_without_uva', DATA+'/people_zone_without_uva.csv'; Q.RUNS[NAME] = ('plan', dict(setting='trend'))
COLS = [f'expected_trend_{y}' for y in (2030, 2040, 2050)]


def people(f):
    """Add counties up to zones, as etl/p1_people.py does. Connecticut's old counties are all one zone; Alaska and Hawaii are off the map."""
    p = pd.read_csv(f, dtype={'fips': str}); cz = pd.read_csv(DATA+'/county_zone.csv', dtype=str).set_index('FIPS').r; z = p.fips.map(cz); z[p.fips.str[:2] == '09'] = 'CT'; out = z.isna()
    assert set(p.fips[out].str[:2]) == {'02', '15'}; t = p[['people_2024', *COLS]].groupby(z).sum(); t.index.name = 'zone'; assert (t.people_2024.reindex(ZS).values == Q.PZ.people_2024.values).all(), '2024 people must match'
    t.to_csv(FILE); print((t.sum()/1e6).round(2).to_dict())


def use(): T = pd.read_csv(FILE).set_index('zone').reindex(ZS); Q.PZ = Q.PZ.assign(**{c: T[c].values for c in COLS})


def print_of(): return hashlib.sha256(Q.PV.encode()+open(FILE, 'rb').read()).hexdigest()[:10]      # this run's own fingerprint: the usual people inputs and the other people file


def run():
    use(); mark = print_of(); r = Q.one(NAME); print(r); assert r[1] != 'ERROR'; f = f'{runs.OUT}/{NAME}.json'; o = json.load(open(f)); o['states_version'] = mark; json.dump(o, open(f+'.tmp', 'w'), separators=(',', ':')); os.replace(f+'.tmp', f)


def compare():
    from . import people_compare as C, week as k; reg = C.reg; T = pd.read_csv(FILE).set_index('zone').reindex(ZS); out = dict(regions=list(w.REG), dollars=2026, runs={})
    for n in ('plan', 'plan~people=trend', NAME):
        assert Q.done(n) if '~' in n else runs.done(n), n; d = json.load(open(f'{runs.OUT}/{n}.json')); assert n != NAME or d.get('states_version') == print_of(), 'the people file changed since this run; run it again'; nat = C.X.pack(n)[0]['nat']; r = out['runs'][n] = {}
        for y in (2035, 2040, 2050):
            o = d['out'][str(y)]; s = [C.storm((n, y, m))[3] for m in k.WNAMES[:4]]
            r[y] = dict(load=reg(o['load']).round(1).tolist(), short=np.max(s, 0).round(1).tolist(), clean=nat['clean'][w.YEARS.index(y)], cost=round(nat['cost_total'][w.YEARS.index(y)]*C.USD, 1))
    out['people_2050'] = {'plan~people=trend': reg(Q.PZ.expected_trend_2050.values).round().tolist(), NAME: reg(T.expected_trend_2050.values).round().tolist()}
    json.dump(out, open(DATA+'/results/people_states.json', 'w'), indent=0); F = w.REG.index('FRCC')
    for n, r in out['runs'].items(): print(n, {y: (v['load'][F], v['short'][F], v['clean'], v['cost']) for y, v in r.items()})


if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'people': people(sys.argv[2])
    elif a == 'run': run()
    else: compare()
