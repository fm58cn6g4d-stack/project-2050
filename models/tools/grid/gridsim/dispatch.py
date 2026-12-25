"""Hourly (or multi-hour block) dispatch of the 55-zone system over one continuous stretch of time.

inp: load[z,t]; must[z,t] (must-take output: nuclear, geothermal, cogeneration, imports); vre[z,t] (available wind+solar);
th: thermal groups, each dict(z, cap[t], mc, minload, name, tech); hyd: (lo[z,t], hi[z,t], energy[z]); stor: list of dict(z,p,e,rte);
lim: transfer limits [links] forward, reverse. Returns outputs, prices and flows."""
import numpy as np
from .lp import LP
from .base import LK, NZ, A


def run(load, must, vre, th, hyd, stor, fwd, rev, dt=1, threads=1, commit_h=24, vre_cost=-0.5, time=300, soc0=.5, spin=None, reg=None, spread=False):
    T = load.shape[1]; G = len(th); L = len(LK); m = LP(); w = dt
    cap = np.stack([g['cap'] for g in th]); mc = np.array([g['mc'] for g in th]); mc = mc if mc.ndim == 2 else np.repeat(mc[:, None], T, 1); zg = np.array([g['z'] for g in th])
    P = m.var('p', (G, T), 0, cap, mc*w); ft = m.var('fwd', (L, T), 0, np.repeat(fwd[:, None], T, 1), (LK.hurdle.values[:, None]+.01)*w); rt = m.var('rev', (L, T), 0, np.repeat(rev[:, None], T, 1), (LK.hurdle.values[:, None]+.01)*w)
    V = m.var('vre', (NZ, T), 0, vre, vre_cost*w); U = m.var('uns', (NZ, T), 0, np.maximum(load, 0)*(.03 if spread else 1), A['voll']*w); more = [m.var(f'uns{i}', (NZ, T), 0, np.maximum(load, 0)*(.03 if i < 8 else 1), A['voll']*(1+.01*i)*w) for i in range(1, 9)] if spread else [];      # spread: deeper slices of a shortage cost slightly more, so it is shared over hours and zones
    X = m.var('spill', (NZ, T), 0, np.maximum(must, 0), 1*w)
    H = m.var('hyd', (NZ, T), hyd[0], np.maximum(hyd[0], hyd[1]), 0.)
    bal = m.rows('bal', (NZ, T), load-must, load-must); zi = np.arange(NZ)[:, None]; t = np.arange(T)[None]
    m.add(bal[zg][:, :], P, 1.); m.add(bal, V, 1.); m.add(bal, U, 1.); [m.add(bal, u_, 1.) for u_ in more]; m.add(bal, X, -1.); m.add(bal, H, 1.)
    ia, ib, ls = LK.ia.values, LK.ib.values, LK.loss.values[:, None]
    m.add(bal[ia], ft, -1.); m.add(bal[ib], ft, 1-ls); m.add(bal[ib], rt, -1.); m.add(bal[ia], rt, 1-ls)
    e = m.rows('hyde', (NZ,), 0, hyd[2]); m.add(np.repeat(e[:, None], T, 1), H, w)
    if stor:
        S = len(stor); p = np.array([s['p'] for s in stor]); en = np.array([s['e'] for s in stor]); r = np.sqrt([s['rte'] for s in stor])[:, None]; zs = np.array([s['z'] for s in stor])
        c = m.var('ch', (S, T), 0, p[:, None], .5*w); d = m.var('dis', (S, T), 0, p[:, None], .5*w); q = m.var('soc', (S, T), 0, en[:, None])
        m.add(bal[zs], c, -1.); m.add(bal[zs], d, 1.); k = m.rows('soc', (S, T), 0, 0)
        m.add(k, q, 1.); m.add(k[:, 1:], q[:, :-1], -1.); m.add(k[:, :1], q[:, -1:], -1.); m.add(k, c, -r*w); m.add(k, d, w/r)   # state of charge ends where it began
    cg = [i for i, g in enumerate(th) if g.get('minload')]
    if cg:
        n = max(1, T*dt//commit_h); step = commit_h//dt; av = np.stack([cap[i][:n*step].reshape(n, step).min(1) for i in cg]); sc = np.array([th[i].get('must', 0.) for i in cg])[:, None]; u = m.var('on', (len(cg), n), av*sc, av, 0.); tn = np.minimum(np.arange(T)//step, n-1)
        a = m.rows('min', (len(cg), T), 0, np.inf); b = m.rows('max', (len(cg), T), -np.inf, 1e-3); ml = np.array([th[i]['minload'] for i in cg])[:, None]
        m.add(a, P[cg], 1.); m.add(a, u[:, tn], -ml); m.add(b, P[cg], 1.); m.add(b, u[:, tn], -1.)
    if spin and cg:   # reserve, region by region: headroom on running plants, idle quick-start turbines (at a small cost), hydro and storage
        nr = reg.max()+1; byreg = lambda x: np.stack([x[reg == q].sum(0) for q in range(nr)]); need = spin*byreg(load)-byreg(np.maximum(hyd[0], hyd[1]))
        if stor: need = need-.5*np.bincount(reg[zs], p, nr)[:, None]
        k = m.rows('spin', (nr, T), need, np.inf); rg = reg[zg[cg]]; m.add(k[rg], u[:, tn], 1.); m.add(k[rg], P[cg], -1.); m.add(k[reg], H, -1.)
        if stor: m.add(k[reg[zs]], d, -1.)
        ps = [i for i in range(G) if th[i]['tech'] == 'gasct']
        if ps: q = m.var('quick', (len(ps), T), 0, np.inf, 6.*w); m.add(k[reg[zg[ps]]], q, 1.); kk = m.rows('qk', (len(ps), T), -np.inf, cap[ps]); m.add(kk, q, 1.); m.add(kk, P[ps], 1.)
    m.solve(threads=threads, time=time); g = lambda n: m.val(n)
    out = dict(p=g('p'), vre=g('vre'), uns=g('uns')+sum(g(f'uns{i}') for i in range(1, 9)) if spread else g('uns'), hyd=g('hyd'), spill=g('spill'), fwd=g('fwd'), rev=g('rev'), price=m.dual('bal')/w, status=m.status, obj=m.obj, n=m.n, m=m.m)
    if stor: out.update(ch=g('ch'), dis=g('dis'), soc=g('soc'))
    return out
