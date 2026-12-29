"""What the line-worker limit does to the plan's wind and solar building, and what training would lift it (the arithmetic behind memo 14, ../memos/14-line-workers.md).

Role: reruns the energy model's decided case (MOD-energy 0.7.0) with the grid growing only as fast as line workers can be trained, using the delivery model's rule
(models/tools/delivery/demand_world.py, line_caps). Two readings: 'own' (only the plan's own lines need added workers) and 'all' (the lines today's law brings need them too).
A training pace is points a year of growth above the BLS trend, from a first year. Also tests building-crew training that starts a year early. Writes nothing and books nothing.
Debt figures apply the change in the model to the booked case; they are not full booking runs. Run: python3 dossiers/clean-power/regional/line_worker_check.py
"""
import copy, os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_comparison as c      # noqa: E402
import energy_model_timing as t   # noqa: E402  (only its Debt class, which reads the budget as booked now)

m = c.m
import baaja_world as b           # noqa: E402
sys.path.insert(0, os.path.join(m.HERE, '..', 'delivery'))
import delivery_model as D        # noqa: E402
import demand_world as DW         # noqa: E402

G = 'line_workers'


def training(pts, first, share=None):
    """The delivery model's settings for a pace of training: points a year above trend, first year, line workers' share of grid labor."""
    p = {'ceiling_pts_' + G: ('value', pts), 'supply_start_' + G: ('value', first)}
    return dict(p, line_worker_share_grid=('value', share)) if share else p


def caps(cl_tx, ps):
    """{'own': {year: grid growth cap}, 'all': ...} and the line workers added above trend by 2036, thousands."""
    old = DW.levers, DW.LINE_CHECK_LEVERS
    DW.levers, DW.LINE_CHECK_LEVERS = (lambda _: [('x', '', ps)]), ('x',)
    try:
        with DW._Swap(D, params=ps):   # line_caps reads the share of grid labor outside its own swap
            r = DW.line_caps(cl_tx, D)
            k = D.feasible(G, 2036, 'central')
    finally:
        DW.levers, DW.LINE_CHECK_LEVERS = old
    return {'own': r['linecap_A_x'], 'all': r['linecap_B_x']}, k


def crews(col, first):
    """The yearly ceiling on wind and solar with the plan's faster growth in building crews starting in `first` (2030 as booked)."""
    e, k, o = b.dv('cap_equip_2025', col), b.dv('cap_work_2025', col), {}
    for y in range(2026, 2051):
        e *= 1 + b.dv('cap_equip_growth_2026_28' if y <= 2028 else 'cap_equip_growth_from_2029', col)
        k *= 1 + b.dv('cap_work_growth_2026_29' if y < first else 'cap_work_growth_from_2030', col)
        o[str(y)] = round(min(e, k), 3)
    return o


def main():
    cfg = m.config(); W, todo = cfg['world'], []
    base = {x['id']: {k: v for k, v in x.items() if k not in ('mc', 'households')} for x in cfg['cases']}
    run = lambda cs: {k: {r['year']: r for r in v} for k, v in m.run_engine(dict(cases=cs, mcDraws=0, mcSeed=1, world=W, keep=['build']))['cases'].items()}
    cl = run([base['cl']])['cl']
    tx = {y: cl[y]['build']['tx'] for y in range(DW.TODAY, 2041)}

    def add(name, bs='decided', cap=None, vre=None):
        x = copy.deepcopy(base[bs]); w = dict(x.get('world') or {}); x['id'] = name
        if cap:
            T = w.get('txDemand') or W['txDemand']
            w['txDemand'] = dict(T, capTx={k: min(v, cap[int(k)]) if int(k) in cap else v for k, v in T['capTx'].items()})
        if vre: w['vreCap'] = vre
        todo.append(dict(x, world=w))
    add('booked: no line-worker limit')
    P = [('2.5 points from 2029', training(2.5, 2029)), ('3.5 points from 2029', training(3.5, 2029)), ('3.5 points from 2030', training(3.5, 2030)),
         ('4.3 points from 2029', training(4.3, 2029)), ('5 points from 2029', training(5.0, 2029)), ('6 points from 2029', training(6.0, 2029)),
         ('3.5 from 2029, a third fewer line workers per $', training(3.5, 2029, 0.2))]
    for n, ps in P:
        cp, k = caps(tx, ps)
        for rd in ('own', 'all'): add(f'{n} (+{k:.0f}k by 2036), {rd}', cap=cp[rd])
        if n.startswith(('3.5 points from 2029', '5 points')):
            add(f'{n}, all, building crews from 2029', cap=cp['all'], vre=crews('value', 2029))
    add('building crews from 2029', vre=crews('value', 2029))
    add('all slow', 'decided_slow'); add('all slow, building crews from 2029', 'decided_slow', vre=crews('low', 2029))
    r, d = run(todo), t.Debt()
    r0 = r['booked: no line-worker limit']
    acc = lambda x: (lambda a: [sum(a[y][k] for y in range(2030, 2040)) for k in ('acp', 'credits')])(m.accounts(x.values()))
    ghg = lambda x: sum(z['ghgNet'] for y, z in x.items() if y >= 2030)
    print(f"{'case':72}{'2030':>6}{'2033':>6}{'2035':>6}   clean 2035, 2040   payments, credits $B FY30-39   debt FY2040, FY2056 pts   GHG Mt 2030-50")
    for n, x in r.items():
        a, e = acc(x), d.effect(x, r0)
        print(f"{n:72}" + ''.join(f"{x[y]['build']['built']:6.0f}" for y in (2030, 2033, 2035)) + f"   {100 * x[2035]['cleanShare']:.1f}%, {100 * x[2040]['cleanShare']:.1f}%   {a[0]:6.0f}, {a[1]:6.0f}   {e[0]:+.2f}, {e[1]:+.2f}   {ghg(x) - ghg(r0):+.0f}")


if __name__ == '__main__':
    main()
