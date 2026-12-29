"""Power demand that follows where people live, from Project 2050's population model (etl/p1_people.py). It changes the finished model from the outside, like extras.py, so the main runs and their
fingerprint stay as they are.
What moves with people: homes and local businesses, car charging, and heat pumps. What stays: data centers, industry, freight trucks, transit and rooftop panels.
In the default ("hold") national demand is the reference run's, year by year, so a difference shows only the effect of location.
  python3 -m gridsim.people check          # demand only, no runs"""
import sys, os, json, numpy as np, pandas as pd
from .base import *
from . import world as w, policy as PO
PZ = pd.read_csv(DATA+'/people_zone.csv').set_index('zone').reindex(ZS); SALES = pd.read_csv(DATA+'/sector_sales_2025.csv').set_index('State'); MILES = pd.read_csv(DATA+'/vehicle_miles_2024.csv').set_index('state').million_vehicle_miles
STZ = np.array([ST[z] for z in ZS]); GROSS = 1.05      # sales to power delivered to the zone, as in etl/s3_demand.py
SETTINGS = ('trend', 'stations', 'danger'); LEVELS = ('expected', 'lower', 'higher')


def people(y, setting='trend', level='expected'):
    """People by zone, on straight lines between the population model's years."""
    X = [2024, 2030, 2040, 2050]; V = np.stack([PZ.people_2024.values, *[PZ[f'{level}_{setting}_{q}'].values for q in X[1:]]]).astype(float); return np.array([np.interp(y, X, V[:, i]) for i in range(NZ)])


def _by_state(v):
    """A state figure shared among its zones by people in 2024: the same use per person across a state (estimated). Maryland's zone includes D.C."""
    n = PZ.people_2024.values; tot = pd.Series(n).groupby(STZ).transform('sum').values; return np.array([v.get(s, 0)+(v.get('DC', 0) if s == 'MD' else 0) for s in STZ])*n/tot


DC25 = w.dc_zone(2025)/1e6; HOMES, SHOPS = _by_state(SALES.homes)*GROSS, _by_state(SALES.businesses)*GROSS
LOCAL = np.maximum(SHOPS-DC25, .35*SHOPS)      # businesses less data centers, which the sales data count mostly as businesses; never below 35% where a zone's data centers also show up under industry (assumption)
BASE = w.E25/1e6-DC25; FOLLOW = np.minimum(HOMES+LOCAL, .95*BASE); STAY = BASE-FOLLOW
CARS = _by_state(MILES)      # vehicle-miles, all vehicles


def shares(y, mode, setting='trend', level='expected'):
    """Shares of homes-and-business use, cars and heat pumps by zone. mode: 'power' as the main runs have it, 'placed' with people where they live now, 'moves' with people as they move."""
    m = people(y, setting, level)/people(2025, setting, level) if mode == 'moves' else np.ones(NZ); f = FOLLOW*m; f = f/f.sum()
    if mode == 'power': return f, w._rs, w.HP_Z
    n = people(2025, setting, level)*m; h = n*w._hdd; c = CARS*m; return f, c/c.sum(), h/h.sum()


def demand(y, p, dc=None, factor=None, roof_gw=None, mode='moves', setting='trend', level='expected', hold=None, _d=w.demand):
    """w.demand with its homes, businesses, cars and heat pumps placed by people. hold: the reference run's national homes-business-industry use that year, TWh, after prices."""
    L, parts, dc_ = _d(y, p, dc=dc, factor=factor, roof_gw=roof_gw); g = (1+w.BASEG(p['demand']))**(y-2025); fac = np.ones(NZ) if factor is None else factor
    f, c, h = shares(y, mode, setting, level); b0 = BASE*g*fac; b1 = (STAY+FOLLOW.sum()*f)*g*fac; b1 = b1*((b0.sum() if hold is None else hold)/b1.sum())
    ev0 = w.NAT.loc[('cl_L', 2025), 'ev_twh']; tr = w.NAT.loc[('decided_L' if p['vehicles'] else 'cl_L', y), 'truck_twh']; car = parts['ev']-ev0-tr
    L = L+(b1-b0)[:, None]*1e6*w.S_['load']/8760+car*1.05e6*(c-w._rs)[:, None]*w.EV_S[None]+parts['hp']*1.05e6*(h-w.HP_Z)[:, None]*w.HP_S
    return L, dict(parts, base=float(b1.sum())), dc_


def table(y, p, **k):
    """TWh by zone and kind, before any answer to prices."""
    g = (1+w.BASEG(p['demand']))**(y-2025); mode = k.get('mode', 'moves'); f, c, h = shares(y, mode, k.get('setting', 'trend'), k.get('level', 'expected')); pt = w.demand(y, p)[1]; ev0 = w.NAT.loc[('cl_L', 2025), 'ev_twh']; tr = w.NAT.loc[('decided_L' if p['vehicles'] else 'cl_L', y), 'truck_twh']
    return pd.DataFrame(dict(local=FOLLOW.sum()*f*g, stay=STAY*g, dc=w.dc_zone(y)/1e6, cars=(pt['ev']-ev0-tr)*1.05*c, trucks=tr*1.05*w._rs, heat=pt['hp']*1.05*h), index=ZS)


def check():
    """Demand by region, setting and year, before any answer to prices. Writes data/results/people_demand.csv."""
    p = PO.setting(**{'baaja': False, **{q: PO.ON[q] for q in PO.SWITCHES}}); R = np.array([w.REG[i] for i in w.RI]); out = []
    for y in (2030, 2035, 2040, 2050):
        base = w.demand(y, p)[0]
        for name, k in (('as in 0.6.0', dict(mode='power')), ('placed with people', dict(mode='placed')), *((q, dict(setting=q)) for q in SETTINGS)):
            L = demand(y, p, **k)[0]; t = table(y, p, **k); n = people(y, k['setting']) if 'setting' in k else people(2025)
            assert abs(((L-base)[:, :w.NR]@w.WT).sum()) < 1 and abs(t.values.sum()-table(y, p, mode='power').values.sum()) < 1e-6, 'national demand moved'
            assert np.allclose(t.dc, w.dc_zone(y)/1e6) and np.allclose(t.stay, STAY*(1+w.BASEG('central'))**(y-2025)), 'data centers and industry stay put'
            if k == dict(mode='power'): assert abs(L-base).max() < 1e-6
            g = t.groupby(R).sum(); g['people_m'] = pd.Series(n/1e6).groupby(R).sum(); g['storm_peak_gw'] = pd.DataFrame(L[:, w.NR:]).groupby(R).sum().max(axis=1)/1e3; out += [dict(year=y, case=name, region=r, **v) for r, v in g.round(3).to_dict('index').items()]
    d = pd.DataFrame(out); d.to_csv(DATA+'/results/people_demand.csv', index=False); return d


if __name__ == '__main__' and sys.argv[1:] == ['check']: d = check(); print(d[d.year == 2050].to_string())
