"""Supply chains whose size depends on what happens in the run. Nothing here grows at a rate set in advance.

Each chain (wind turbines, large transformers, building crews, a region's connection studies, one zone's wind developers ...) can deliver K units a year at normal prices.
  Short run: beyond K it can stretch (overtime, imports, bidding units away from other countries), and each step costs more. The optimizer decides whether that is worth paying.
  Long run:  makers compare what they expect to earn on one more unit a year with what the capacity to make it costs. The ratio is q (as in Tobin's q):
                 q = (extra price buyers pay now + factory credit) x years of orders they can count on, discounted / (cost of capacity x (1 - public share))
             Above 1 they expand, by response x ln(q) a year, and the new capacity opens after the lead time. When plants sit idle, capacity closes.
So output follows demand for the product, what limits demand (land, connections, power prices), credits and how long they last, lead times and costs.
Values, ranges and sources: data/industries.csv."""
import numpy as np, pandas as pd
from .base import DATA
TAB = {n: g.set_index('key') for n, g in pd.read_csv(DATA+'/industries.csv').groupby('chain')}
STEPS = 3


def crf(r, n): return r/(1-(1+r)**-n)


class Chain:
    def __init__(s, name, sens=None, k0=None, ease=1.):
        t = TAB[name]; sens = sens or {}; f = lambda k: float(t.loc[k, sens.get(f'{name}.{k}', sens.get(f'all.{k}', 'value'))]); s.name = name
        for k in ('price', 'slope', 'stretch', 'capacity_cost', 'lead', 'response', 'idle_close', 'ahead'): setattr(s, k, f(k))
        s.K = np.atleast_1d(np.asarray(f('start') if k0 is None else k0, float)).copy(); s.K0 = s.K.copy(); s.lead0 = s.lead; s.coming = []; s.rent = np.zeros(len(s.K)); s.y0 = f('first_year') if 'first_year' in t.index else 0; s.ease = ease; s.q = np.zeros(len(s.K)); s.util = np.zeros(len(s.K)); s.hist = {}
        s.drift = f('drift') if 'drift' in t.index else 0.
        for k in t.index:      # expansions already announced, by the year they open
            if k.startswith('opens_'): s.coming.append((int(k[6:]), np.full(len(s.K), f(k))))

    def at(s, q):
        """Normal output in year q, from what is open and what is being built."""
        return (s.K+sum((v for on, v in s.coming if on <= q), np.zeros(len(s.K))))*(s.ease if q >= 2029 else 1.)*(q >= s.y0)      # ease: a test that loosens limits from 2029

    def open(s, y, step=1):
        """Normal output a year, averaged over the years this step covers; what opens by year y joins the total."""
        s.avg = np.mean([s.at(q)*(1+s.drift)**(q-(y-step+1)) for q in range(y-step+1, y+1)], axis=0); s.K = (s.K+sum((v for on, v in s.coming if on <= y), np.zeros(len(s.K))))*(1+s.drift)**step; s.coming = [c for c in s.coming if c[0] > y]; return s.avg

    def steps(s, wacc, life=30):
        """What each extra step beyond normal output holds (units a year) and costs ($ a unit, spread over the plant's life)."""
        w = s.stretch/STEPS; return [(s.avg*w, s.price*s.slope*w*(j+.5)*crf(wacc, life)) for j in range(STEPS)]

    def settle(s, y, step, used, dual, wacc, credit=0., public=0., years=6., life=30, ret=.12, speed=1., q=None, ahead=None):
        """After the year is solved: what makers earned, and what they start building. `used` in units a year; `dual` is what one more unit a year would have been worth, $ a year over the plant's life. `ahead`: years until the next one solved, whose building decisions are made now."""
        K = np.maximum(s.avg, 1e-9); s.util = np.asarray(used)/K; now = np.maximum(np.asarray(dual), 0)/crf(wacc, life); w = .5**step; s.rent = w*s.rent+(1-w)*now if y > s.y0 else now      # makers want to see prices last before they build
        coming = sum((v for _, v in s.coming), np.zeros(len(s.K))); planned = s.K+coming; busy = np.clip((s.util-.8)/.2, 0, 1); left = np.maximum(s.rent-s.price*s.slope*coming/np.maximum(s.K, 1e-9), 0)      # what is already being built will bring the price down
        s.q = (left+credit)/crf(ret, max(years, 1.))/(s.capacity_cost*(1-public)) if q is None else np.atleast_1d(q); grow = busy*s.response*speed*np.log(np.maximum(s.q, 1))      # by degrees between 80% and full use, so a small change elsewhere can't flip it on or off
        most = np.asarray(used)*s.ahead; on = y+max(1, round(s.lead)); at = planned      # nobody builds for more than a set multiple of today's orders
        for j in range((ahead or step) if y >= s.y0 and grow.any() else 0):
            up = np.maximum(np.minimum(at*(1+grow), np.maximum(most, at)), at); s.coming.append((int(on+j), up-at)); at = up
        idle = np.maximum(.8-s.util, 0); s.K = np.maximum(s.K*(1-s.idle_close*idle)**step, np.minimum(s.K, .5*s.K0)) if y >= max(s.y0+3, 2030) else s.K      # until 2030 the list of announced plants is incomplete, so a quiet year there is no sign of idle factories
        s.hist[y] = dict(capacity=s.K.copy(), used=s.util.copy(), rent=s.rent.copy(), q=s.q.copy(), growth=grow.copy())


def learn(cum, ref, rate):
    """Cost multiplier when cumulative output is `cum` instead of `ref`: each doubling cuts cost by `rate`."""
    return float((max(cum, 1e-9)/ref)**np.log2(1-rate))
