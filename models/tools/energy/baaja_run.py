#!/usr/bin/env python3
"""MOD-energy with BAAJA in the baseline, under two capacity paths for the permitting agencies.

Role: a scenario run of the energy and climate model, asked for by Espen on December 4, 2026 ("re-run the energy model
with BAAJA built in", two paths for agency capacity). Status: exploratory; books nothing. The model's results of record
(`run.py`, `results.json`: the decided set without the permitting law, which the clean power booking reads) are not
changed by this file; this run sits beside them until the lead books a change.

Usage (from the repository root):
    python3 models/tools/energy/baaja_run.py                 # writes baaja_results.json and baaja_results.md here
    python3 models/tools/energy/baaja_run.py --out DIR       # writes them to DIR
    python3 models/tools/energy/baaja_run.py --check         # fails if the committed copies are stale

What it runs: the energy engine's current law and decided set, with BAAJA's permitting and transmission changes in the
baseline (the "bill fails" case is gone), at the strength each path's agency staffing allows
(`models/tools/delivery/baaja.py`, `permit_path`), and the plan's own grid provisions on and off. Every lever is in
`models/tools/delivery/baaja_paths.csv` and `baaja_agencies.csv`.
"""
import argparse, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'delivery'))
import model as m  # noqa: E402
import baaja as B  # noqa: E402

YEARS = list(range(2025, 2051))
TW_MILES_2020 = 85.6        # DOE National Transmission Needs Study (final, October 2023), Table VI-3: the 2020 contiguous-US system,
                            # TW-miles (dossiers/foundations/delivery-capacity/research/08-physical-limits-evidence.md, 2c)
GROWTH_2020_25 = 0.6        # % a year, 2020-24 average growth of 345 kV+ line miles (same note, 2b), carried to 2025
MILES_CL = 930              # 345 kV+ line miles a year at current law's pace (physical_limits.csv, transmission need_scale)
RECORD_MILES, BEST3_MILES = 3980, 2510   # the record year (2013) and best three years (2013-15), physical_limits.csv
GOAL = 0.80                 # the plan's clean electricity standard for 2035 (CLI-3A.01)


def tx_demand(r1='tx_r1', growth='tx_cap_growth'):
    """Option 2's demand-responsive transmission (engine option txDemand), from the levers in baaja_paths.csv."""
    L = B.levers()
    v = lambda k: B.lever(L, 'E', k)
    start, mx, g = v('tx_cap_miles_start'), v('tx_cap_miles_max'), v(growth)
    cap = {str(y): round(min(mx, start * (1 + g) ** max(0, y - 2030)) / MILES_CL, 6) for y in YEARS}
    return dict(r0=v('tx_r0'), r1=v(r1), wq=v('tx_wq'), wc=v('tx_wc'), wl=v('tx_wl'), ws=v('tx_ws'), capTx=cap)


DEMAND = {r['key']: r for r in csv.DictReader(open(os.path.join(HERE, 'demand_response.csv'), encoding='utf-8'))}


def dv(k, col='value'):
    return float(DEMAND[k][col])


def dc_load(col='value'):
    """Data-center use by year (TWh): LBNL's 2025 update (192 TWh in 2024, its reference case for 2028 and 2030, geometric
    between the points), then the assumed growth rates."""
    pts = [(2024, dv('dc_twh_2024', col)), (2028, dv('dc_twh_2028', col)), (2030, dv('dc_twh_2030', col))]
    out = {}
    for y in range(2024, 2051):
        if y <= 2030:
            (y0, a), (y1, b) = (pts[0], pts[1]) if y <= 2028 else (pts[1], pts[2])
            v = a * (b / a) ** ((y - y0) / (y1 - y0))
        else:
            v = out[y - 1] * (1 + (dv('dc_growth_2031_32', col) if y <= 2032 else dv('dc_growth_2033_40', col) if y <= 2040 else dv('dc_growth_after_2040', col)))
        out[y] = v
    return {str(y): round(v, 3) for y, v in out.items()}


def demand_world(col='value', cap='value'):
    """The demand-responsive world (MOD-energy 0.2.0): every mechanism in demand_response.csv, plus option 2's transmission."""
    return dict(loadGrowth=dv('base_load_growth', col), dcLoad=dc_load(col), dcElast=dv('dc_elast', col),
                icCong=dict(k=dv('ic_cong_k', col), max=dv('ic_cong_max', col), kPhi=dv('ic_cong_kphi', col)),
                stCurt=dict(c0=dv('st_curt_c0', col), a=dv('st_curt_a', col), max=dv('st_curt_max', col)),
                vreCap=vre_cap(cap), siteShare=site_share(cap))


def site_share(cap='value'):
    """The share of otherwise-ready projects that can find a site, by year (engine option siteShare). It acts on the pool of
    ready projects, against its 2025 level: the engine's attrition already holds today's siting losses."""
    cap = 'value' if cap == 'history' else cap
    s0, s1 = dv('siting_share_2025', cap), dv('siting_share_2033', cap)
    return {str(y): round(s1 if y >= 2033 else s0 + (s1 - s0) * (y - 2025) / 8, 6) for y in range(2025, 2051)}   # states and developers act now: linear from 2025


def vre_cap(cap='value', early=0, sited=False, work_2026_29=None):
    """The most wind and solar that can be connected in a year (GW): the smaller of what equipment and workforce can support.
    Siting is not in the ceiling (0.2.1): it thins the pool of ready projects (`site_share`), and crews and equipment move to
    the projects that have sites. `sited=True` gives 0.2.0's form, the ceiling times the siting share, as a reference.
    `cap='history'` gives the reference ceiling grown at a constant past rate."""
    if cap == 'history':
        return {str(y): round(dv('vre_cap_2025') * (1 + dv('vre_cap_hist_growth')) ** (y - 2025), 3) for y in range(2026, 2051)}
    out, eq, wk, site = {}, dv('cap_equip_2025', cap), dv('cap_work_2025', cap), site_share(cap)
    for y in range(2026, 2051):
        eq *= 1 + dv('cap_equip_growth_2026_28' if y <= 2028 - early else 'cap_equip_growth_from_2029', cap)
        wk *= 1 + (work_2026_29 if work_2026_29 is not None and y <= 2029 - early else dv('cap_work_growth_2026_29' if y <= 2029 - early else 'cap_work_growth_from_2030', cap))
        out[str(y)] = round(min(eq, wk) * (site[str(y)] if sited else 1), 3)
    return out


def binding(cap='value', early=0):
    """Which constraint sets the ceiling in each year: 'equipment' or 'workforce'."""
    out, eq, wk = {}, dv('cap_equip_2025', cap), dv('cap_work_2025', cap)
    for y in range(2026, 2051):
        eq *= 1 + dv('cap_equip_growth_2026_28' if y <= 2028 - early else 'cap_equip_growth_from_2029', cap)
        wk *= 1 + dv('cap_work_growth_2026_29' if y <= 2029 - early else 'cap_work_growth_from_2030', cap)
        out[y] = 'equipment' if eq < wk else 'workforce'
    return out


OFF = {'txDemand': None, 'dcLoad': None, 'icCong': None, 'stCurt': None, 'dcElast': None, 'vreCap': None, 'siteShare': None, 'loadGrowth': 0.011}
RECORD_METHOD = dict(OFF, pmTx=1.0)   # the results of record: fixed rates, no demand response


def cases():
    L, _ = m.scenarios()
    base = next(c for c in L if c[0] == 'cl')[2]
    decided = L[-1][2]
    nogrid = {k: v for k, v in decided.items() if k not in ('grid', 'gridStatute')}
    pp = B.permit_path()
    pp_r = {rd: B.permit_path(readings=(rd,)) for rd in B.READINGS}
    stat = B.statutory_path()
    gs = B.grid_start()
    la = B.line_arrival()
    gl = {p: la[p]['first_lines_year'] for p in B.PATHS}   # 0.2.1: the builder's new-line terms wait for its first lines (engine option gridLines)
    gl_pre = int(la['L']['without_baaja'] + 0.5)
    Lv = B.levers()
    gl_stat = int(2030 + B.lever(Lv, 'E', 'line_pick_years') + B.lever(Lv, 'E', 'line_review_years') + B.lever(Lv, 'E', 'line_build_years') + 0.5 - 1e-9)
    tbl = lambda d: {str(y): round(v, 6) for y, v in d.items()}
    lo, hi = tx_demand('tx_r1_low', 'tx_cap_growth_low'), tx_demand('tx_r1_high', 'tx_cap_growth_high')
    hand = dict(OFF, pmTx=B.lever(B.levers(), 'E', 'pm_tx_central'))
    tx_only = {'dcLoad': None, 'icCong': None, 'stCurt': None, 'dcElast': None, 'vreCap': None, 'siteShare': None, 'loadGrowth': 0.011}
    out = [('cl_pre', 'Before BAAJA, the results of record\'s method (fixed transmission effect): 2029 current law', dict(base, _world=RECORD_METHOD), None),
           ('decided_pre', 'Before BAAJA, the results of record: the decided set', dict(decided, _world=RECORD_METHOD), m.PRICE),
           ('cl_pre_dem', 'Before BAAJA, demand-responsive transmission: 2029 current law', dict(base), None),
           ('decided_pre_dem', 'Before BAAJA, demand-responsive transmission: the decided set', dict(decided, gridLines=gl_pre), m.PRICE),
           ('cl_stat', 'BAAJA at full strength (every agency at target): 2029 current law', dict(base, permitPath=tbl(stat)), None),
           ('decided_stat', 'BAAJA at full strength: the decided set, the builder from 2030 (`DEC-2026-12-04-22`)',
            dict(decided, permitPath=tbl(stat), gridStart=2030, gridLines=gl_stat), m.PRICE),
           ('cl_pre_dem_hiload', 'Check: before BAAJA, 2029 current law, high load (LBNL\'s high data-center path, base growth 0.8%; RFF ran high demand)', dict(base, _world=demand_world('high', 'value')), None),
           ('cl_stat_hiload', 'Check: BAAJA at full strength, 2029 current law, high load', dict(base, permitPath=tbl(stat), _world=demand_world('high', 'value')), None)]
    for p in B.PATHS:
        out += [(f'cl_{p}', f'{B.PATH_NAMES[p]}: 2029 current law with BAAJA', dict(base, permitPath=tbl(pp[p])), None),
                (f'decided_{p}', f'{B.PATH_NAMES[p]}: the decided set with BAAJA, the builder from {gs[p]}',
                 dict(decided, permitPath=tbl(pp[p]), gridStart=gs[p], gridLines=gl[p]), m.PRICE),
                (f'nogrid_{p}', f'{B.PATH_NAMES[p]}: the decided set with BAAJA but without the plan\'s grid statute and standby builder (CLI-6, CLI-10)',
                 dict(nogrid, permitPath=tbl(pp[p])), m.PRICE),
                (f'decided_{p}_txlow', f'{B.PATH_NAMES[p]}: the decided set, low end (response ceiling a quarter lower, crews growing 5% a year)',
                 dict(decided, permitPath=tbl(pp[p]), gridStart=gs[p], gridLines=gl[p], _world={'txDemand': lo}), m.PRICE),
                (f'decided_{p}_txhigh', f'{B.PATH_NAMES[p]}: the decided set, high end (response ceiling a quarter higher, crews growing 15% a year)',
                 dict(decided, permitPath=tbl(pp[p]), gridStart=gs[p], gridLines=gl[p], _world={'txDemand': hi}), m.PRICE),
                (f'decided_{p}_hand', f'{B.PATH_NAMES[p]}: cross-check, the hand-set effect (2.0 points, no demand response, no line ceiling)',
                 dict(decided, permitPath=tbl(pp[p]), gridStart=gs[p], gridLines=gl[p], _world=hand), m.PRICE)]
        if p == 'L':
            Lpol = dict(decided, permitPath=tbl(pp[p]), gridStart=gs[p], gridLines=gl[p])
            out += [('decided_L_tx_only', 'Path L, the decided set: transmission responds to need, everything else at fixed rates (the step before the demand world)',
                     dict(Lpol, _world=tx_only), m.PRICE),
                    ('decided_L_tx_dc', 'Path L: + data-center load on its own path (base growth without data centers)',
                     dict(Lpol, _world={'icCong': None, 'stCurt': None, 'vreCap': None, 'siteShare': None}), m.PRICE),
                    ('decided_L_tx_dc_ic', 'Path L: + interconnection studies slow as the queue grows', dict(Lpol, _world={'stCurt': None, 'vreCap': None, 'siteShare': None}), m.PRICE),
                    ('decided_L_tx_dc_ic_st', 'Path L: + storage answers curtailment (the full demand world without the build ceiling)', dict(Lpol, _world={'vreCap': None, 'siteShare': None}), m.PRICE),
                    ('decided_L_dclow', 'Path L, the full demand world, low data-center and base load (LBNL low)', dict(Lpol, _world=demand_world('low')), m.PRICE),
                    ('decided_L_dchigh', 'Path L, the full demand world, high data-center and base load (LBNL high)', dict(Lpol, _world=demand_world('high')), m.PRICE),
                    ('decided_L_caplow', 'Path L, the full demand world, the build ceiling\'s constraints at their low ends (equipment, workforce, siting)', dict(Lpol, _world=demand_world('value', 'low')), m.PRICE),
                    ('decided_L_caphigh', 'Path L, the full demand world, the build ceiling\'s constraints at their high ends (equipment, workforce, siting)', dict(Lpol, _world=demand_world('value', 'high')), m.PRICE),
                    ('decided_L_early', 'Path L: the plan\'s equipment orders and workforce training start a year earlier (2028 and 2029)', dict(Lpol, _world=dict(demand_world(), vreCap=vre_cap('value', 1))), m.PRICE),
                    ('decided_L_early2', 'Path L: equipment orders and training start two years earlier (2027 and 2028; the 2027-28 exception)', dict(Lpol, _world=dict(demand_world(), vreCap=vre_cap('value', 2))), m.PRICE),
                    ('decided_L_sited', 'Reference only: 0.2.0\'s form, the ceiling cut by the siting share (it double counts the engine\'s own siting losses and sits below 2026\'s measured build)',
                     dict(Lpol, _world=dict(demand_world(), vreCap=vre_cap('value', 0, True, 0.07), siteShare=None)), m.PRICE),
                    ('decided_L_noprod', 'Reference only: workforce growth of 7% a year in 2026-29 (headcount alone, no productivity gain before 2030, as in 0.2.0), siting out of the ceiling',
                     dict(Lpol, _world=dict(demand_world(), vreCap=vre_cap('value', 0, False, 0.07))), m.PRICE),
                    ('decided_L_curt', 'Path L, sensitivity: wind and solar output starts to be wasted at a 30% share, not 42% (regional limits the one-region engine does not see)',
                     dict(Lpol, _world={'curtThr': 0.30}), m.PRICE),
                    ('decided_L_noglines', 'Reference only: the builder\'s new-line growth credited from its start, as before 0.2.1',
                     {k: v for k, v in Lpol.items() if k != 'gridLines'}, m.PRICE),
                    ('decided_L_caphist', 'Reference only: Path L with a history-based build ceiling (12% a year from 2025)', dict(Lpol, _world=demand_world('value', 'history')), m.PRICE),
                    ('decided_L_best', 'Path L, the full demand world, the favourable corner: low load, the build constraints high, high transmission response',
                     dict(Lpol, _world=dict(demand_world('low', 'high'), txDemand=tx_demand('tx_r1_high', 'tx_cap_growth_high'))), m.PRICE),
                    ('decided_L_worst', 'Path L, the full demand world, the hard corner: high load, the build constraints low, low transmission response',
                     dict(Lpol, _world=dict(demand_world('high', 'low'), txDemand=tx_demand('tx_r1_low', 'tx_cap_growth_low'))), m.PRICE),
                    ('cl_L_dchigh', 'Path L: 2029 current law with BAAJA, high data-center and base load', dict(base, permitPath=tbl(pp[p]), _world=demand_world('high')), None)]
        for rd in B.READINGS:
            out.append((f'decided_{p}_{rd}', f'{B.PATH_NAMES[p]}: the decided set, staffing read {"as a percentage of size" if rd == "pct" else "as staff added a year"} only',
                        dict(decided, permitPath=tbl(pp_r[rd][p]), gridStart=gs[p], gridLines=gl[p]), m.PRICE))
    return out


def run_cases():
    cs = cases()
    cfg = m.config()
    def case(c, l, pol, pr):
        pol = dict(pol)
        w = pol.pop('_world', None)
        return dict(id=c, label=l, policy=pol, price=pr, **({'world': w} if w else {}))
    world = dict(cfg['world'], txDemand=tx_demand(), **demand_world())   # the demand world, central, for every case unless a case says otherwise
    cfg = dict(cases=[case(*x) for x in cs], mcDraws=0, mcSeed=cfg['mcSeed'],
               world=world, keep=['build'])
    return cs, m.run_engine(cfg)['cases']


def summarize(cs, rows):
    by = {cid: {r['year']: r for r in rows[cid]} for cid, *_ in cs}
    tx_cl = {y: by['cl_pre'][y]['build']['tx'] for y in YEARS if y > 2025 and by['cl_pre'][y].get('build')}
    out = {}
    for cid, label, pol, pr in cs:
        R = by[cid]
        stock, s = {}, TW_MILES_2020 * (1 + GROWTH_2020_25 / 100) ** 5
        for y in YEARS:
            b = R[y].get('build') or {}
            if y > 2025 and 'tx' in b:
                s *= 1 + b['tx'] / 100
            stock[y] = s
        acc = m.accounts(rows[cid])
        miles = {y: MILES_CL * R[y]['build']['tx'] / tx_cl[y] for y in YEARS if y in tx_cl and R[y].get('build')}
        out[cid] = dict(
            label=label,
            clean_share={y: R[y]['cleanShare'] for y in (2030, 2035, 2040, 2045, 2050)},
            first_year_at_80=next((y for y in YEARS if R[y]['cleanShare'] >= GOAL - 1e-9), None),
            energy_co2_below_2005={y: R[y]['below2005'] for y in (2030, 2035, 2040)},
            tx_growth_pct={y: R[y]['build']['tx'] for y in range(2026, 2051) if R[y].get('build')},
            built_gw={y: R[y]['build']['built'] for y in range(2026, 2051) if R[y].get('build')},
            grid_connect_gw={y: R[y]['build']['grid'] for y in range(2026, 2051) if R[y].get('build')},
            tw_miles={y: stock[y] for y in (2025, 2030, 2035, 2040, 2041, 2050)},
            times_2020={y: stock[y] / TW_MILES_2020 for y in (2035, 2050)},
            pull_2035=(R[2035].get('build') or {}).get('pull'),
            tw_miles_added={'2026-35': stock[2035] - stock[2025], '2026-40': stock[2040] - stock[2025]},
            line_miles_a_year={y: miles[y] for y in (2030, 2033, 2035, 2037, 2040) if y in miles},
            line_miles_peak=max(miles.values()) if miles else None,
            standard_payments_bn={'FY2030-39': sum(acc[y]['acp'] for y in range(2030, 2040)), 'FY2040': acc[2040]['acp']},
            permit_effect={y: (pol.get('permitPath') or {}).get(str(y), 0.0) for y in (2027, 2028, 2029, 2030, 2031, 2032, 2035)})
    return out


def checks(S):
    """Option 2 against the independent studies (the lead's brief: DOE's NTP and Needs Study, Princeton REPEAT, RFF, Rhodium, the 2013-15 build)."""
    g = lambda a, b, y: S[a]['tw_miles'][y] / S[b]['tw_miles'][y] - 1
    return dict(
        rff_2041=dict(what='RFF (SRC-4789): about 30% more transmission capacity by 2041 with BAAJA than without (ReEDS, high demand, current policy)',
                      model_engine_demand=g('cl_stat', 'cl_pre_dem', 2041), model_high_demand=g('cl_stat_hiload', 'cl_pre_dem_hiload', 2041),
),
        ntp_2050=dict(what="DOE National Transmission Planning Study (2024): total transmission 2.1-2.6 times the 2020 system by 2050, current policies, mid demand; 2.4-3.5 times with 90% cuts by 2035",
                      model_current_law_with_baaja=S['cl_stat']['times_2020'][2050], model_current_law_high_demand=S['cl_stat_hiload']['times_2020'][2050],
                      model_plan_path_L=S['decided_L']['times_2020'][2050]),
        needs_study_2035=dict(what='DOE National Transmission Needs Study (2023): +64% by 2035 against 2020 in the moderate-load, high-clean case (what is needed, not what can be built)',
                              model_plan_path_E=S['decided_E']['times_2020'][2035] - 1, model_plan_path_L=S['decided_L']['times_2020'][2035] - 1),
        repeat=dict(what='Princeton REPEAT: transmission growth of about 2% a year or more is needed to capture most of the IRA\'s potential (legacy/sources/permitting-aaja-2026-analysis.md)',
                    model_plan_path_L_growth_2030_40=sum(S['decided_L']['tx_growth_pct'][y] for y in range(2030, 2041)) / 11),
        rhodium=dict(what='Rhodium (SRC-4788): 1.9-2.6 TW-miles a year of interregional additions through 2040 against 0.7 in 2015-24 (interregional only; the model counts all transmission)',
                     model_plan_path_L_all_tw_miles_a_year_2026_40=S['decided_L']['tw_miles_added']['2026-40'] / 15),
        ceiling_2026=dict(what='EIA-860M, October 2026: 28.8 GW of wind and large solar began operating in January-October 2026; January-October was 59-70% of the year in 2021-25, so 2026 is heading for 41-49 GW',
                          measured_jan_oct=dv('ws_2026_jan_oct'), implied_year=[dv('ws_2026_jan_oct') / dv('ws_jan_oct_share', c) for c in ('high', 'value', 'low')],
                          model_ceiling_2026=vre_cap()['2026'], model_ceiling_2026_as_0_2_0=vre_cap('value', 0, True, 0.07)['2026'],
                          ceiling={y: vre_cap()[str(y)] for y in (2026, 2028, 2030, 2033, 2035, 2037)},
                          binds={y: binding()[y] for y in (2026, 2028, 2030, 2033, 2035, 2037)}),
        build_2013_15=dict(what='The record: 3,980 miles of 345 kV+ line in 2013, 2,510 a year in 2013-15 (Grid Strategies, FERC; physical_limits.csv)',
                           model_plan_peak_E=S['decided_E']['line_miles_peak'], model_plan_peak_L=S['decided_L']['line_miles_peak']))


def goals(S, D):
    """The 2035 goals each path supports. The clean-power goal is the path's own 2035 share rounded down to the nearest
    whole point (a goal the model reaches, not one it misses), never above the standard's 80%."""
    out = {}
    for p in B.PATHS:
        share = S[f'decided_{p}']['clean_share'][2035]
        lo = min(S[f'decided_{p}_{rd}']['clean_share'][2035] for rd in B.READINGS)
        la = D['line_arrival'][p]
        rng = [S['decided_L_caplow']['clean_share'][2035], S['decided_L_caphigh']['clean_share'][2035]]   # the build pace sets the range (Path L's runs)
        out[p] = dict(clean_share_2035=share, clean_share_2035_low_reading=lo, clean_share_2035_range=rng,
                      first_year_at_80_range=[S['decided_L_caphigh']['first_year_at_80'], S['decided_L_caplow']['first_year_at_80']],
                      line_miles_peak=S[f'decided_{p}']['line_miles_peak'], goal_clean_2035=min(GOAL, int(lo * 100) / 100),
                      meets_standard_2035=share >= GOAL, first_year_at_80=S[f'decided_{p}']['first_year_at_80'],
                      grid_lines_first_year=la['first_lines_year'], grid_lines_range=[la['range']['early'], la['range']['late']],
                      tw_miles_added_2026_35=S[f'decided_{p}']['tw_miles_added']['2026-35'],
                      grid_provisions_add_2035=share - S[f'nogrid_{p}']['clean_share'][2035],
                      hand_set_cross_check=dict(clean_share_2035=S[f'decided_{p}_hand']['clean_share'][2035],
                                                first_year_at_80=S[f'decided_{p}_hand']['first_year_at_80'],
                                                tw_miles_added_2026_35=S[f'decided_{p}_hand']['tw_miles_added']['2026-35'],
                                                line_miles_peak=S[f'decided_{p}_hand']['line_miles_peak']),
                      grid_provisions_add_tw_miles_2026_35=S[f'decided_{p}']['tw_miles_added']['2026-35'] - S[f'nogrid_{p}']['tw_miles_added']['2026-35'])
    return out


def rnd(o, n=4):
    if isinstance(o, float):
        return round(o, n)
    if isinstance(o, dict):
        return {str(k): rnd(v, n) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [rnd(v, n) for v in o]
    return o


def build():
    cs, rows = run_cases()
    S = summarize(cs, rows)
    D = B.run()
    res = dict(note=('Scenario analysis, not a booking (Espen, December 4, 2026): BAAJA in the energy model\'s baseline under two '
                     'capacity paths. The results of record (results.json) and the clean power booking are unchanged.'),
               paths=B.PATH_NAMES, cases=S, delivery=dict(permit_path=D['permit_path'], capacity_index=D['capacity_index'],
                                                          line_arrival=D['line_arrival'], grid_start=D['grid_start']),
               goals=goals(S, D),
               checks=checks(S))
    return rnd(res)


def pc(v):
    return f"{100 * v:.0f}%"


def report(r):
    S, G, D = r['cases'], r['goals'], r['delivery']
    w = []
    w.append('# Energy model with BAAJA: two capacity paths\n')
    w.append('*Generated by `models/tools/energy/baaja_run.py`; do not edit by hand. A scenario analysis that books nothing: '
             'the model\'s results of record (`results.md`) and the clean power booking are unchanged. Levers: '
             '`models/tools/delivery/baaja_paths.csv`, `baaja_agencies.csv`.*\n')
    w.append('BAAJA is now in the baseline of every case except the "before BAAJA" reference rows. Its strength in each '
             'year is the share of its full effect the permitting agencies\' staff allow (`models/tools/delivery/baaja.py`). '
             'Every case runs in the demand world (`MOD-energy` 0.2.0): data-center load on its own path (LBNL\'s 2025 update), transmission that responds to need under a '
             'line-mile ceiling, interconnection studies that slow as the queue grows, storage that answers curtailment, siting that thins the pool of ready projects, and a ceiling on how fast '
             'wind and solar connections can grow (equipment and workforce). The first two rows keep the results of record\'s fixed rates for comparison.\n')
    w.append('## Clean power and transmission\n')
    w.append('| Case | Clean power 2030 / 2035 / 2040 | First year at 80% | Transmission growth 2030 / 2035, % a year | TW-miles added 2026-35 / 2026-40 | Line miles a year, peak (345 kV+) | Standard\'s payments FY2030-39, $B |')
    w.append('| --- | --- | --- | --- | --- | --- | --- |')
    for cid, c in S.items():
        cs = c['clean_share']
        tg = c['tx_growth_pct']
        w.append(f"| {c['label']} | {pc(cs['2030'])} / {pc(cs['2035'])} / {pc(cs['2040'])} | {c['first_year_at_80'] or 'after 2050'} | "
                 f"{tg['2030']:.1f} / {tg['2035']:.1f} | {c['tw_miles_added']['2026-35']:.1f} / {c['tw_miles_added']['2026-40']:.1f} | "
                 f"{c['line_miles_peak']:,.0f} | {c['standard_payments_bn']['FY2030-39']:,.0f} |")
    w.append(f"\nThe record for new 345 kV+ lines is 3,980 miles (2013) and the best three years averaged 2,510 (2013-15). "
             f"TW-miles start from DOE's 85.6 in 2020.\n")
    w.append('## BAAJA\'s effect and agency capacity, by year\n')
    yrs = ['2027', '2028', '2029', '2030', '2031', '2032', '2035']
    w.append('| Path | ' + ' | '.join(yrs) + ' |')
    w.append('| --- |' + ' --- |' * len(yrs))
    for p in r['paths']:
        w.append(f"| Capacity index, Path {p} | " + ' | '.join(f"{D['capacity_index'][p][y]:.2f}" for y in yrs) + ' |')
        w.append(f"| Law's effect, Path {p} | " + ' | '.join(f"{D['permit_path'][p][y]:.2f}" for y in yrs) + ' |')
    w.append('\n## The public builder\'s first lines\n')
    w.append('| Path | Builder starts | Review starts | Review, years | First lines carry power | Range | Without BAAJA |')
    w.append('| --- | --- | --- | --- | --- | --- | --- |')
    for p, la in D['line_arrival'].items():
        w.append(f"| {p} | {la['builder_start']} | {la['review_starts']:.0f} | {la['review_years']:.1f} | {la['first_lines_year']} | "
                 f"{la['range']['early']:.0f}-{la['range']['late']:.0f} | {la['without_baaja']:.0f} |")
    w.append('\n## Goals each path supports (2035)\n')
    w.append('| Path | Clean power 2035 (lower reading) | Range, the build constraints low to high | Model\'s 2035 share, rounded down | Meets the 80% standard in (range) | Builder\'s first lines | What the plan\'s grid provisions add in 2035 |')
    w.append('| --- | --- | --- | --- | --- | --- | --- |')
    for p, g in G.items():
        r0, r1 = g['clean_share_2035_range']
        y0, y1 = g['first_year_at_80_range']
        w.append(f"| {p} | {pc(g['clean_share_2035'])} ({pc(g['clean_share_2035_low_reading'])}) | {pc(r0)}-{pc(r1)} | {pc(g['goal_clean_2035'])} | {g['first_year_at_80'] or 'after 2050'} ({y0}-{y1}) | "
                 f"{g['grid_lines_first_year']} | {100 * g['grid_provisions_add_2035']:+.0f} points, "
                 f"{g['grid_provisions_add_tw_miles_2026_35']:+.1f} TW-miles |")
    c = r['checks']
    w.append('\n## Transmission that responds to need (option 2): checks against independent studies\n')
    w.append('| Study | What it finds | The model |')
    w.append('| --- | --- | --- |')
    w.append(f"| RFF | {c['rff_2041']['what']} | {100 * c['rff_2041']['model_engine_demand']:+.0f}% at the engine's demand; {100 * c['rff_2041']['model_high_demand']:+.0f}% at high load (LBNL's high data-center path) |")
    w.append(f"| DOE NTP | {c['ntp_2050']['what']} | current law with BAAJA {c['ntp_2050']['model_current_law_with_baaja']:.1f} times ({c['ntp_2050']['model_current_law_high_demand']:.1f} at high demand); the plan, Path L, {c['ntp_2050']['model_plan_path_L']:.1f} times |")
    w.append(f"| DOE Needs Study | {c['needs_study_2035']['what']} | the plan: {100 * c['needs_study_2035']['model_plan_path_E']:+.0f}% (E), {100 * c['needs_study_2035']['model_plan_path_L']:+.0f}% (L) |")
    w.append(f"| Princeton REPEAT | {c['repeat']['what']} | the plan, Path L: {c['repeat']['model_plan_path_L_growth_2030_40']:.1f}% a year over 2030-40 |")
    w.append(f"| Rhodium | {c['rhodium']['what']} | the plan, Path L: {c['rhodium']['model_plan_path_L_all_tw_miles_a_year_2026_40']:.1f} TW-miles a year of all transmission, 2026-40 |")
    w.append(f"| History | {c['build_2013_15']['what']} | the plan's peak: {c['build_2013_15']['model_plan_peak_E']:,.0f} (E), {c['build_2013_15']['model_plan_peak_L']:,.0f} (L) miles a year |")
    k = c['ceiling_2026']
    w.append(f"| EIA's inventory | {k['what']} | the ceiling allows {k['model_ceiling_2026']:.0f} GW in 2026 (0.2.0's form allowed {k['model_ceiling_2026_as_0_2_0']:.0f} GW, below the measured pace) |")
    w.append('\n## The wind and solar build ceiling\n')
    w.append('The smaller of what equipment supply and the workforce support (`demand_response.csv`). Siting acts on the pool of ready projects, not on the ceiling.\n')
    w.append('| | ' + ' | '.join(str(y) for y in k['ceiling']) + ' |')
    w.append('| --- |' + ' --- |' * len(k['ceiling']))
    w.append('| Ceiling, GW a year | ' + ' | '.join(f"{v:.0f}" for v in k['ceiling'].values()) + ' |')
    w.append('| What sets it | ' + ' | '.join(k['binds'].values()) + ' |')
    w.append('| Built, Path L | ' + ' | '.join(f"{S['decided_L']['built_gw'][y]:.0f}" for y in k['ceiling']) + ' |')
    w.append('\n## The demand world, step by step (Path L, the decided set)\n')
    w.append('Every mechanism is in `demand_response.csv` (data centers, base load, queue congestion, storage, the wind and solar build ceiling) '
             'or `models/tools/delivery/baaja_paths.csv` (transmission). The design note is `dossiers/foundations/notes/energy-demand-response.md`.\n')
    w.append('| Step | Clean power 2035 / 2040 | First year at 80% | Standard\'s payments FY2030-39, $B |')
    w.append('| --- | --- | --- | --- |')
    for k in ('decided_L_hand', 'decided_L_tx_only', 'decided_L_tx_dc', 'decided_L_tx_dc_ic', 'decided_L_tx_dc_ic_st', 'decided_L',
              'decided_L_dclow', 'decided_L_dchigh', 'decided_L_caplow', 'decided_L_caphigh', 'decided_L_early', 'decided_L_early2', 'decided_L_curt', 'decided_L_noprod', 'decided_L_sited', 'decided_L_caphist', 'decided_L_txlow', 'decided_L_txhigh', 'decided_L_best', 'decided_L_worst'):
        c = S[k]
        w.append(f"| {c['label']} | {pc(c['clean_share']['2035'])} / {pc(c['clean_share']['2040'])} | {c['first_year_at_80'] or 'after 2050'} | {c['standard_payments_bn']['FY2030-39']:,.0f} |")
    w.append('\n## Cross-check: the hand-set effect\n')
    w.append('| Path | Option 2: clean power 2035 / first year at 80% / TW-miles 2026-35 / peak miles | Hand-set 2.0 points: same |')
    w.append('| --- | --- | --- |')
    for p, g in G.items():
        h = g['hand_set_cross_check']
        w.append(f"| {p} | {pc(g['clean_share_2035'])} / {g['first_year_at_80'] or 'after 2050'} / {g['tw_miles_added_2026_35']:.1f} / {g['line_miles_peak']:,.0f} | "
                 f"{pc(h['clean_share_2035'])} / {h['first_year_at_80'] or 'after 2050'} / {h['tw_miles_added_2026_35']:.1f} / {h['line_miles_peak']:,.0f} |")
    return '\n'.join(w) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=HERE)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    r = build()
    js, md = json.dumps(r, indent=1, sort_keys=True) + '\n', report(r)
    if a.check:
        stale = [f for f, t in (('baaja_results.json', js), ('baaja_results.md', md))
                 if not os.path.exists(os.path.join(HERE, f)) or open(os.path.join(HERE, f), encoding='utf-8').read() != t]
        if stale:
            print('stale: ' + ', '.join(stale) + ' (run python3 models/tools/energy/baaja_run.py)')
            return 1
        print('OK: BAAJA paths are current')
        return 0
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, 'baaja_results.json'), 'w', encoding='utf-8').write(js)
    open(os.path.join(a.out, 'baaja_results.md'), 'w', encoding='utf-8').write(md)
    print(f"BAAJA paths: clean power 2035 E {pc(r['goals']['E']['clean_share_2035'])}, L {pc(r['goals']['L']['clean_share_2035'])}; "
          f"builder's lines E {r['goals']['E']['grid_lines_first_year']}, L {r['goals']['L']['grid_lines_first_year']}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
