#!/usr/bin/env python3
"""The delivery-capacity model on the energy model's demand world: can electricians and line workers keep up?

Role: a scenario layer of `MOD-delivery` (0.10.0), asked for in `DEC-2026-12-04-49`: run the delivery model on the
demand-responsive energy model's build path (`MOD-energy`'s demand world, `dossiers/foundations/notes/energy-demand-response.md`)
to test whether electricians, line workers and the other building trades keep up with the ramp Espen set as plan goals
(`DEC-2026-12-04-47`: about 70 GW a year of wind and solar connections in 2030, 110 GW in 2033, about 140 GW from 2035).
Status: exploratory; a scenario; it books nothing and leaves the model's results of record (built on `build_paths.csv`)
unchanged.

    python3 models/tools/delivery/demand_world.py            # rewrites demand_world_build.csv from the energy engine
    python3 models/tools/delivery/demand_world.py --check    # exit 1 if the committed file is stale

Two parts:
- **The build** (`demand_world_build.csv`). Written from the energy engine's own run of the demand world, not set by hand:
  the cases `PLAN_CASE` (the decided set, BAAJA in the baseline on Path L, every demand mechanism on) and `CL_CASE` (2029
  current law on the same path), exactly as `models/tools/energy/baaja_run.py` defines them. For each calendar year it keeps
  solar, wind and battery GW coming online (the engine retires none of them, so additions are the change in the fleet;
  batteries add like-for-like replacement of an 18-year-old fleet, as `build_paths.csv` does) and transmission growth.
- **The balance** (`run`). The model's own stage 2 arithmetic (`delivery_model.py`: job-years per megawatt, per $ million of
  transmission, trade shares, BLS baselines, growth ceilings), with the demand world's power and grid build in place of
  `build_paths.csv`'s, for the three building trades those lines use. Housing, transportation and heat pumps keep the results
  of record's paths. Two readings:
  - **A, the plan's own build** (the results of record's method): the plan less current law, both in the demand world.
  - **B, the whole ramp:** as A, plus current law's own build above today's pace (2026) wherever current law builds more
    than today. BLS's baseline staffs about today's activity, so work current law adds above it also needs added workers;
    where current law builds less than today (wind and solar to the mid-2030s, after the credit-deadline rush), the workers
    it frees are not counted as available to the plan (data-center building and the grid draw on the same electricians).
  Levers, each with the plan's own measure: training a year earlier (`DEC-2026-12-04-47`, early training: supply from 2029,
  not 2030), larger apprenticeships (the growth ceiling at the high end of its range), and both.
"""
import csv, io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ENERGY = os.path.join(ROOT, 'models', 'tools', 'energy')
OUT = os.path.join(HERE, 'demand_world_build.csv')
PLAN_CASE, CL_CASE = 'decided_L', 'cl_L'   # baaja_run.py's ids: Path L, the decided set and 2029 current law, demand world
YEARS = range(2026, 2041)
TODAY = 2026            # the first year the engine builds (2025 is its starting fleet); its 46 GW of wind and solar matches
                        # the measured pace (EIA: 41-49 GW in 2026; fable-energy-review.md part 2)
BATTERY_LIFE = 18       # years: like-for-like replacement of the battery fleet, as in build_paths.csv (research note 04)
TX_BASE_CAPEX_BN = 30.0  # transmission investment a year at today's pace, 2024 dollars (build_paths.py, the engine's own figure)
FIRST = 2030            # the first year of the plan's build lines (build_paths.csv's first year; delivery_model.BUILD_FIRST_YEAR)
LINE_CHECK_LEVERS = ('as_planned', 'both')
TRADES = ('electricians', 'line_workers', 'construction')
INPUT_FILES = [OUT]


def _engine_rows():
    """The energy engine's rows for the two cases, {case: {year: row}}, run as baaja_run.py runs them. In a child process,
    so that the energy model's modules are not imported into the delivery model's (its results read only the CSV)."""
    import json, subprocess
    r = subprocess.run([sys.executable, os.path.abspath(__file__), '--engine-json'], check=True, capture_output=True, text=True)
    rows, labels = json.loads(r.stdout)
    return {c: {int(y): v for y, v in rs.items()} for c, rs in rows.items()}, labels


def line_caps(cl_tx, D=None):
    """The transmission growth line workers can staff, points a year by year from 2030 (engine option txDemand.capTx), for
    each check case: {case: {year: points}}. Line workers the plan can add (delivery_model.feasible, central) buy transmission at
    the model's own rates (jobs per $ million, the line workers' share; $30B a year buys today's growth). Reading A adds them
    to current law's own growth (someone else staffs that); reading B to today's (the BLS baseline staffs only today's pace).
    Before 2030 nothing is capped beyond the energy model's own line ceiling."""
    if D is None:
        import delivery_model as D
    g0, out = cl_tx[TODAY], {}
    per_k = 1.0 / (D.p('jobs_per_million_transmission') * D.p('line_worker_share_grid'))   # $ billion a year per thousand line workers
    for rd in ('A', 'B'):
        for name, _, ps in levers(D):
            if name not in LINE_CHECK_LEVERS:
                continue
            with _Swap(D, params=ps):
                f = {y: max(0.0, D.feasible('line_workers', y, 'central')) for y in D.YEARS}
            # the delivery balance asks for only build_first_year_share of 2030's work (delivery_model.demand), so the
            # same workers staff 1/share as much transmission growth in 2030 (Codex on #597)
            first = D.p('build_first_year_share')
            out[f'linecap_{rd}_{name}'] = {y: round((g0 if rd == 'B' else cl_tx[min(y, 2040)])
                                                    + g0 * f[min(y, 2040)] * per_k / (first if y == FIRST else 1.0) / TX_BASE_CAPEX_BN, 6)
                                           for y in range(FIRST, 2051)}
    return out


def _engine_rows_here():
    sys.path.insert(0, ENERGY)
    import baaja_run as R   # models/tools/energy/baaja_run.py (it imports this folder's baaja.py)
    import model as EM      # models/tools/energy/model.py
    cs = [c for c in R.cases() if c[0] in (PLAN_CASE, CL_CASE)]
    assert len(cs) == 2, 'baaja_run.py no longer defines ' + PLAN_CASE + ' and ' + CL_CASE
    cfg0 = EM.config()

    def case(cid, label, pol, price, tx=None):
        pol = dict(pol)
        w = pol.pop('_world', None) or {}
        if tx:
            w = dict(w, txDemand=tx)
        return dict(id=cid, label=label, policy=pol, price=price, **({'world': w} if w else {}))
    world = dict(cfg0['world'], txDemand=R.tx_demand(), **R.demand_world())   # baaja_run.run_cases()'s world, central

    def go(cases):
        return EM.run_engine(dict(cases=cases, mcDraws=0, mcSeed=cfg0['mcSeed'], world=world, keep=['build']))['cases']
    rows = go([case(*x) for x in cs])
    rows = {cid: {r['year']: r for r in rows[cid]} for cid in (PLAN_CASE, CL_CASE)}
    labels = {c[0]: c[1] for c in cs}
    # the check: the plan's demand world with transmission held to what line workers can staff
    plan = next(c for c in cs if c[0] == PLAN_CASE)
    caps = line_caps({y: rows[CL_CASE][y]['build']['tx'] for y in range(TODAY, 2041)})
    extra = []
    for cid, cap in caps.items():
        tx = R.tx_demand()
        tx['capTx'] = {k: (min(v, cap[int(k)]) if int(k) in cap else v) for k, v in tx['capTx'].items()}
        extra.append(case(cid, plan[1] + '; transmission held to what line workers can staff', plan[2], plan[3], tx))
        labels[cid] = f"{PLAN_CASE} with transmission growth capped at what line workers can staff ({cid})"
    more = go(extra)
    rows.update({cid: {r['year']: r for r in more[cid]} for cid in caps})
    return rows, labels


def energy_version():
    with open(os.path.join(ENERGY, 'CHANGELOG.md'), encoding='utf-8') as fh:
        for line in fh:
            if line.startswith('## '):
                return line[3:].split()[0]
    return 'unknown'


def build():
    rows, labels = _engine_rows()
    ver = energy_version()
    out = []
    for key, cid in (('plan', PLAN_CASE), ('cl', CL_CASE)):
        r = rows[cid]
        src = f"MOD-energy {ver}, baaja_run.py case {cid} ({labels[cid]})"
        for y in YEARS:
            a, b = r[y]['cap'], r[y - 1]['cap']
            vals = [('solar_gw', a['solar'] - b['solar'], 'GW of solar coming online in the year', "the engine's fleet, change from the year before"),
                    ('wind_gw', a['wind'] - b['wind'], 'GW of wind coming online in the year', "the engine's fleet, change from the year before"),
                    ('storage_gw', a['stor'] - b['stor'] + b['stor'] / BATTERY_LIFE, 'GW of batteries installed in the year',
                     f"the engine's fleet, change from the year before, plus the year-before fleet over {BATTERY_LIFE} (like-for-like replacement)"),
                    ('tx_growth_pct', r[y]['build']['tx'], "% a year: the transmission system's growth", "the engine's build.tx"),
                    ('clean_share', r[y]['cleanShare'], 'share of electricity from clean sources', "the engine's cleanShare")]
            for q, v, unit, how in vals:
                out.append(dict(quantity=f'{key}_{q}', year=y, value=round(v, 4), unit=unit, basis=f'{src}: {how}'))
    for cid in sorted(k for k in rows if k.startswith('linecap_')):
        r, src = rows[cid], f"MOD-energy {ver}, the engine run on {labels[cid]}"
        for y in YEARS:
            a, b = r[y]['cap'], r[y - 1]['cap']
            for q, v, unit, how in (('wind_solar_gw', a['solar'] + a['wind'] - b['solar'] - b['wind'], 'GW of wind and solar coming online in the year', "the engine's fleet, change from the year before"),
                                    ('tx_growth_pct', r[y]['build']['tx'], "% a year: the transmission system's growth", "the engine's build.tx"),
                                    ('clean_share', r[y]['cleanShare'], 'share of electricity from clean sources', "the engine's cleanShare")):
                out.append(dict(quantity=f'{cid}_{q}', year=y, value=round(v, 4), unit=unit, basis=f'{src}: {how}'))
    return out


def text(out):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=['quantity', 'year', 'value', 'unit', 'basis'], lineterminator='\n')
    w.writeheader()
    w.writerows(out)
    return buf.getvalue()


def read():
    out = {}
    with open(OUT, newline='') as fh:
        for r in csv.DictReader(fh):
            out.setdefault(r['quantity'], {})[int(r['year'])] = float(r['value'])
    return out


# ---------- the balance ----------

def paths(reading, B=None):
    """The quantities stage 2's power and grid lines read (`delivery_model.q`), on the demand world, for reading 'A' or 'B'."""
    B = B or read()
    out = {k: {} for k in ('solar_extra_gw', 'wind_extra_gw', 'storage_extra_gw', 'transmission_extra_capex_bn')}
    for y in YEARS:
        if y < FIRST:   # the plan's build lines start in 2030, as in build_paths.csv; see the module note on 2028-29
            for k in out:
                out[k][y] = 0.0
            continue
        for tech in ('solar', 'wind', 'storage'):
            plan, cl, today = B[f'plan_{tech}_gw'][y], B[f'cl_{tech}_gw'][y], B[f'cl_{tech}_gw'][TODAY]
            ref = cl if reading == 'A' or tech == 'storage' else min(cl, today)   # storage: the engine's 2026 step is its start-up fill
            out[f'{tech}_extra_gw'][y] = max(0.0, plan - ref)
        g, gc, g0 = B['plan_tx_growth_pct'][y], B['cl_tx_growth_pct'][y], B['cl_tx_growth_pct'][TODAY]
        ref = gc if reading == 'A' else min(gc, g0)
        # dollars per point of growth held at today's ($30B a year buys today's growth), so that the extra is the same
        # whether current law grows fast or slowly; build_paths.py's plan-over-current-law ratio is the same when the two
        # start together, as they did in the results of record
        out['transmission_extra_capex_bn'][y] = max(0.0, TX_BASE_CAPEX_BN * (g - ref) / g0)
    return out


class _Swap:
    """Run delivery_model's stage 2 with other build paths and parameters, then put them back."""

    def __init__(self, D, build=None, params=None):
        self.D, self.build, self.params, self.saved = D, build or {}, params or {}, None

    def __enter__(self):
        D = self.D
        self.saved = ({k: D.BUILD[k] for k in self.build}, {k: dict(D.P[k]['none']) for k, _ in self.params.items()})
        for k, v in self.build.items():
            D.BUILD[k] = v
        for k, (field, v) in self.params.items():
            D.P[k]['none'][field] = v
        return D

    def __exit__(self, *a):
        b, ps = self.saved
        self.D.BUILD.update(b)
        for k, row in ps.items():
            self.D.P[k]['none'] = row


def levers(D):
    """Each lever as parameter changes: (name, what, {parameter: (field, value)})."""
    early = {f'supply_start_{g}': ('value', D.p(f'supply_start_{g}') - 1) for g in TRADES}
    early2 = {f'supply_start_{g}': ('value', D.p(f'supply_start_{g}') - 2) for g in TRADES}
    appr = {f'ceiling_pts_{g}': ('value', D.p(f'ceiling_pts_{g}', 'none', 'high')) for g in TRADES}
    return [('as_planned', 'as planned: the plan\'s training from 2030, the central growth ceiling', {}),
            ('early_training', 'training a year earlier: added workers from 2029 (DEC-2026-12-04-47, early training)', early),
            ('early_training_2', 'training two years earlier: added workers from 2028 (the 2027-28 exception)', early2),
            ('apprenticeships', 'larger apprenticeships: the growth ceiling at the high end of its range', appr),
            ('both', 'both: training from 2029 and the high ceiling', dict(early, **appr))]


def _trade(D, g, case):
    gb = D.group_balance(g, case)
    ys = gb['years']
    short = [y for y in D.YEARS if ys[y]['shortfall'] > 1e-6]
    py = max(D.YEARS, key=lambda y: ys[y]['shortfall'])
    return dict(demand_k={y: ys[y]['demand'] for y in D.YEARS}, feasible_k={y: ys[y]['feasible'] for y in D.YEARS},
                shortfall_k={y: ys[y]['shortfall'] for y in D.YEARS}, short_years=short,
                peak_shortfall_k=ys[py]['shortfall'], peak_shortfall_year=py if ys[py]['shortfall'] > 1e-6 else None,
                peak_short_share=ys[py]['shortfall'] / ys[py]['demand'] if ys[py]['demand'] else 0.0,
                required_pts=gb['required_pts'], ceiling_pts=gb['ceiling_pts'], price_flag=gb['price_flag'],
                by_line={l: {y: ys[y]['by_line'][l]['demand'] for y in D.YEARS} for l in ys[D.YEARS[-1]]['by_line']})


def run(D):
    """The demand world's balance for the three building trades. `D` is delivery_model (passed in: it imports this file)."""
    B = read()
    out = dict(note=('a scenario on MOD-energy\'s demand world (DEC-2026-12-04-49); books nothing; the results of record '
                     'are unchanged. Workers in thousands; growth in points a year above the BLS baseline'),
               energy_cases=dict(plan=PLAN_CASE, current_law=CL_CASE),
               wind_solar_gw={k: {y: B[f'{k}_solar_gw'][y] + B[f'{k}_wind_gw'][y] for y in YEARS} for k in ('plan', 'cl')},
               goals_gw={2030: 70, 2033: 110, 2035: 140},
               clean_share={k: {y: B[f'{k}_clean_share'][y] for y in (2030, 2033, 2035, 2040)} for k in ('plan', 'cl')},
               readings={})
    for rd in ('A', 'B'):
        pth = paths(rd, B)
        r = dict(build={k: {y: v[y] for y in D.YEARS if y in v} for k, v in pth.items()}, cases={}, levers={},
                 years_later_to_fit={})
        for case in D.CASES:
            with _Swap(D, build=pth):
                r['cases'][case] = {g: _trade(D, g, case) for g in TRADES}
        for name, what, ps in levers(D):
            with _Swap(D, build=pth, params=ps):
                r['levers'][name] = dict(what=what, **{g: {k: v for k, v in _trade(D, g, 'central').items()
                                                           if k in ('peak_shortfall_k', 'peak_shortfall_year', 'short_years', 'required_pts', 'ceiling_pts')}
                                                       for g in TRADES})
        with _Swap(D, build=pth):
            for g in TRADES:
                req = [D.required_pts(g, 'central', shift=k) for k in range(0, 9)]
                cen, hi = D.p('ceiling_pts_' + g), D.p('ceiling_pts_' + g, 'none', 'high')
                fit = lambda c: next((k for k, x in enumerate(req) if x <= c + 1e-9), None)
                r['years_later_to_fit'][g] = dict(central_ceiling=fit(cen), high_ceiling=fit(hi))
        out['readings'][rd] = r
    # the check: the demand world rerun with transmission held to what line workers can staff (line_caps)
    out['line_check'] = dict(note=('the energy engine rerun on the plan\'s demand world with transmission growth capped at what the '
                                   'line workers of each reading and lever can staff (central); clean power and wind and solar built'),
                             cases={cid[len('linecap_'):]: dict(clean_share={y: B[f'{cid}_clean_share'][y] for y in (2030, 2033, 2035, 2040)},
                                                               wind_solar_gw={y: B[f'{cid}_wind_solar_gw'][y] for y in (2030, 2033, 2035, 2040)},
                                                               tx_growth_pct={y: B[f'{cid}_tx_growth_pct'][y] for y in (2030, 2033, 2035, 2040)})
                                    for cid in sorted({k.rsplit('_clean_share', 1)[0] for k in B if k.startswith('linecap_') and k.endswith('_clean_share')})})
    # the results of record beside it, central, for comparison
    out['results_of_record'] = {g: _trade(D, g, 'central') for g in TRADES}
    return out


if __name__ == '__main__':
    if '--engine-json' in sys.argv:
        import json
        rows, labels = _engine_rows_here()
        keep = lambda r: dict(cap=r['cap'], build=r.get('build'), cleanShare=r['cleanShare'])
        print(json.dumps([{c: {y: keep(r) for y, r in rs.items()} for c, rs in rows.items()}, labels]))
        sys.exit(0)
    s = text(build())
    if '--check' in sys.argv:
        sys.exit(0 if open(OUT).read() == s else 1)
    open(OUT, 'w').write(s)
