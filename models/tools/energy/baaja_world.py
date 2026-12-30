"""BAAJA and responsive demand as engine settings: the baseline of every case of MOD-energy from 0.4.0.

Role: the levers `model.py` (the results of record) and `baaja_run.py` (the staffing and pace runs) share, in one place, so the two
cannot drift apart. Inputs: `demand_response.csv` here, `models/tools/delivery/baaja_paths.csv` and `baaja_agencies.csv`. Status: working.
BAAJA (P.L. 119-155) is law, so it is in every case; what varies is how it is carried out: agency staffing (Path E or L) and building
pace. The results of record take Path L (most re-staffing enacted in 2029 with the plan) and the central pace.
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'delivery'))
import baaja as B  # noqa: E402

YEARS = list(range(2025, 2051))
MILES_CL = 930              # 345 kV+ line miles a year at current law's pace (physical_limits.csv, transmission need_scale)
RECORD_PATH = 'L'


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


def vre_cap(cap='value', early=0, sited=False, work_2026_29=None, crews=2030):
    """The most wind and solar that can be connected in a year (GW): the smaller of what equipment and workforce can support.
    Siting is not in the ceiling (0.2.1): it thins the pool of ready projects (`site_share`), and crews and equipment move to
    the projects that have sites. `sited=True` gives 0.2.0's form, the ceiling times the siting share, as a reference.
    `crews`: the first year of the faster growth the plan's apprenticeships allow (0.8.0; memo 14, choice 3).
    `cap='history'` gives the reference ceiling grown at a constant past rate."""
    if cap == 'history':
        return {str(y): round(dv('vre_cap_2025') * (1 + dv('vre_cap_hist_growth')) ** (y - 2025), 3) for y in range(2026, 2051)}
    out, eq, wk, site = {}, dv('cap_equip_2025', cap), dv('cap_work_2025', cap), site_share(cap)
    for y in range(2026, 2051):
        eq *= 1 + dv('cap_equip_growth_2026_28' if y <= 2028 - early else 'cap_equip_growth_from_2029', cap)
        wk *= 1 + (work_2026_29 if work_2026_29 is not None and y <= crews - 1 - early else dv('cap_work_growth_2026_29' if y <= crews - 1 - early else 'cap_work_growth_from_2030', cap))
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



def policy(path=RECORD_PATH, builder=False):
    """BAAJA's policy keys for a case: its strength by year on a staffing path and, where the plan's standby builder is on, its start and first lines."""
    out = dict(permitPath={str(y): round(v, 6) for y, v in B.permit_path()[path].items()})
    if builder:
        out.update(gridStart=B.grid_start()[path], gridLines=B.line_arrival()[path]['first_lines_year'])
    return out


def world(col='value', cap='value'):
    """The engine settings that go with BAAJA: transmission that answers need, and the demand-responsive world."""
    return dict(txDemand=tx_demand(), **demand_world(col, cap))


OFF = {'txDemand': None, 'dcLoad': None, 'icCong': None, 'stCurt': None, 'dcElast': None, 'vreCap': None, 'siteShare': None, 'loadGrowth': 0.011}   # none of it: the results of record before 0.4.0
