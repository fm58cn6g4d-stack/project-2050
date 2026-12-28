"""The policies, as switches with dates and strengths. Every date and number carries its source: a decision (DEC-), a provision (CLI-, REV-),
a law, or a labeled assumption. `P(**changes)` returns a full setting; `CURRENT` is today's law with BAAJA; `PLAN` is the adopted plan."""
import copy, csv, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'delivery'))
import baaja as _B  # noqa: E402   the project's own agency-staffing arithmetic
INFL = 0.0225   # nominal to 2025 dollars; replaced below by the project's adopted rate
for _r in csv.DictReader(open(os.path.join(os.path.dirname(HERE), '..', 'data', 'inputs', 'carbon-parameters.csv'), encoding='utf-8')):
    if _r.get('key') == 'inflation': INFL = float(_r['value'])


def carbon_price(y, first=2031, repeal=None, scale=1.):
    """REV-C1A.01 in 2025 dollars a metric ton: D7's path from $25 in 2030, a straight line to 2032, then another to $150 in 2037, then 5% a year (nominal); first charged
    January 1, 2031 (DEC-2026-12-02-05)."""
    if y < first or (repeal and y >= repeal): return 0.
    n = PATH[y] if y in PATH else PATH[2037]*1.05**(y-2037)
    return scale*n/(1+INFL)**(y-2025)


def _path():
    rows = {r['key']: r['value'] for r in csv.DictReader(open(os.path.join(os.path.dirname(HERE), '..', 'data', 'inputs', 'carbon-parameters.csv'), encoding='utf-8'))}
    f = lambda k, d: float(rows.get(k, d)); s, p0, p37, k = f('c1_start_year', 2030), f('c1_start_price', 25), f('c1_price_2037', 150), int(f('c1_kink_year', 2037)); sl = f('c1_slope_2037', p37)
    e = lambda y: p0+(sl-p0)*(y-s)/(2037-s); return {y: e(y) if y <= k else e(k)+(p37-e(k))*(y-k)/(2037-k) for y in range(2030, 2038)}


PATH = _path()
OFF = dict(
    baaja=True, staffing='none',                 # the law is in force (signed December 3, 2026); agencies stay at today's staff unless the plan restaffs them
    credit_scale=1.,                             # a test: the plan's credits for power, factories and rooftop solar, and its aid to factories, larger or smaller than adopted
    credits=False, credits_from=2029.15,         # R1, about February 2029 (DEC-2026-12-22-05)
    price=False, price_first=2031, price_repeal=None, price_scale=1.,
    ces=False, ces_first=2031, ces_2035=.80, ces_2040=1., ces_cap=40.,
    pps=False, pps_year=2040, ccs45q=False, capture=.75,     # share of CO2 a retrofit catches in practice (models/tools/energy/assumptions.csv)
    gridlaw=False, gridlaw_gw=35., ties='chosen', queue=False, largeload=False, flex_from=2030, utilrules=False,    # DEC-2026-12-23-01 to -04: the 35 GW layout, one queue outside grid operators, the Texas offer (taken as accepted), data centers bring clean supply or go first
    gridmoney=False, builder=False, builder_first=2037,
    delivery=False, delivery_lead=0, vehicles=False, heat=False, wx=False, certfix=False, refi=False,
    coal_idle=False, conn_extra=0., pjm_rule=True,     # tests, none adopted: idle coal closing, faster connections, the model without PJM's reserve requirement
    loan_dates=True,                             # CLI-11.07's loans come with a last closing date, spread over 2033-39 (memo 11 B, DEC-2026-12-28-03); acts only with `refi` on. False is a test
    switch_end=None, switch_loan=True,           # coal units that switch to gas: the first year they may not burn it (a test), and whether CLI-11.07's refinancing covers one that switches, for the coal equipment it shuts (adopted, same decision). False is a test
    coal_early=False,                            # a test: coal owners give notice as soon as a scheduled carbon price promises losses beyond what they will bear, instead of by the odds fitted to the record
    coal_cap=None,                               # under the plan no yearly limit on coal closings (Espen, December 25, 2026); two years' notice and the hold where power is short set the pace. Tests: the record's pace (0.08) and just above the fastest region-year on record (0.22)
    ease='',                                     # tests of the building limits: 'conn', 'build' or 'all' doubles them from 2029
    expect_from=2029, expect_share=1.,           # owners and builders count on the plan's carbon price only once it is law (early 2029), and on all of its scheduled rise; half is a test (they fear repeal)
    demand='central', build='central', gas='central', capcost='central', linedelay=0)
SWITCHES = ['baaja', 'staffing', 'credits', 'price', 'ces', 'pps', 'ccs45q', 'gridlaw', 'queue', 'largeload', 'utilrules', 'gridmoney', 'builder', 'delivery', 'vehicles', 'heat', 'wx', 'certfix', 'refi']


def setting(**k):
    p = copy.deepcopy(OFF); bad = set(k)-set(p)-{'sens'}; assert not bad, bad; p.update(k); return p


ON = {s: ('L' if s == 'staffing' else True) for s in SWITCHES}
CURRENT = setting(); PLAN = setting(**ON)


def permit_effect(p):
    """BAAJA's effect by year, 0 to 1: the project's four-year ramp times what staff allow (models/tools/delivery/baaja.py). 'none' holds today's staff."""
    if not p['baaja']: return {y: 0. for y in range(2025, 2051)}
    if p['staffing'] in ('E', 'L'): return _B.permit_path()[p['staffing']]
    L = _B.levers(); f = _B.lever(L, 'L', 'staff_free_share'); c = _B.capacity_index()['L'][2027]; s = _B.statutory_path(); return {y: s[y]*(f+(1-f)*c) for y in s}


def staff_index(p):
    c = _B.capacity_index(); base = c['L'][2027]; return {y: base if p['staffing'] == 'none' else c[p['staffing']][y] for y in range(2025, 2051)}


def ces_share(p, y, share29):
    if not p['ces'] or y < p['ces_first']: return 0.
    if y <= 2035: return share29+(p['ces_2035']-share29)*(y-2029)/6
    return min(p['ces_2040'], p['ces_2035']+(p['ces_2040']-p['ces_2035'])*(y-2035)/5)


def credit_share(p, tech, online):
    """Share of the full 45Y/48E credit for a project coming online in `online`. Build times: solar and batteries 1.5 years from construction start, wind 2,
    geothermal 3, nuclear 6. Law today (P.L. 119-21): wind and solar must start construction by July 4, 2026 (then four years to finish) or be in service by
    the end of 2027; storage, nuclear and geothermal keep full credit for starts through 2033, then 75% (2034), 50% (2035), none after."""
    lead = dict(solar=1.5, battery=1.5, wind=2., offwind=3., geo=3., nuclear=6., ldes=3.).get(tech)
    if lead is None: return 0.
    start = online+.5-lead
    if tech in ('battery', 'geo', 'nuclear', 'ldes'):
        old = 1. if start < 2034 else .75 if start < 2035 else .5 if start < 2036 else 0.
        new = 1. if start < 2040 else 0.                             # CLI-1A.02: storage and firm power full value for starts through 2039
        return max(old, new) if p['credits'] and start >= p['credits_from'] else old
    old = 1. if online <= 2027 else None                              # after 2027 only projects begun by July 4, 2026 (the 'safe harbor' stock) qualify, through 2030
    if p['credits'] and start >= p['credits_from']: return 1. if start < 2035 else .6 if start < 2038 else 0.
    return old if old is not None else -1. if online <= 2030 else 0.   # -1 marks: only from the safe-harbor stock
