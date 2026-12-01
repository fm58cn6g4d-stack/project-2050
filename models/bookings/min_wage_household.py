#!/usr/bin/env python3
"""min_wage_household.py: the minimum wage (LAB-4) on the household model's CPS workers, an estimate.

Role: the floor's raise for the household tests (DEC-2026-12-01-13; Espen, December 1: "i agree with adding minimum wage
increase as you described."). D3 (`household_reconciliation.py` writes the rows MW and MWc) and the take-home test
(`take_home_views.py`) read it. Status: estimate, labelled as such wherever it is shown. It books nothing in the budget:
the floor is a rule on employers, and the budget model carries only its small administrative line (LAB-4.09).

Method (working assumptions, each stated where the figures are shown):
  * Hourly pay is imputed for each head and spouse with wages: 2025 wage and salary earnings over usual hours a week
    times weeks worked last year (CPS ASEC HRSWK and WKSWORK, in the extract since this change). An imputed rate below
    the federal $7.25 is read as $7.25 (tipped pay and reporting error put many records below it). Self-employment and
    dependents' earnings are left out.
  * The rate is aged with CBO's average wage per job; the floor follows LAB-4.01's calendar steps ($9.50 in 2030 to
    $17.00 in 2035), then the median wage (LAB-4.02, taken as average wage growth), each fiscal year the blend of a
    quarter of the previous calendar year and three quarters of its own. The raise is the floor less the worker's rate,
    times the same hours: hours held fixed, no job loss and no spillover to pay above the floor (both are part 6 of
    the work dossier's validation). States' own higher floors are already in the recorded pay.
  * Kept after taxes and benefits: the 2029 income tax with its earned income credit (INC-1's childless credit in its
    place where it applies), without the child credit (both its parts), which FAM-1 replaces; the worker's 7.65% payroll
    tax; SNAP's benefit reduction on earnings under INC-2.02 (30% of the 55% of earnings left after the 45% deduction)
    for units in SNAP households; 30% for units in assisted housing (rent set on income); and the health contribution
    at FY2035 rates with the booked exemption. State taxes, the VAT rebate's phase-out and copays are left out. Checked
    against dossiers/work/7-validation.md part 1B.
  * Who pays: the gross raise, 75% in prices (the consumption key) and 25% out of profits (the capital key). This split is
    a working assumption, not sourced, and a deliberate lean toward prices: it puts more of the cost on the lower and
    middle fifths than CBO (2019) does, which finds the income losses mostly at the top, in business income
    [EV-WRK-450]. On CBO's pattern the bottom four fifths would come out somewhat better than D3 shows.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'models/tools/household'), str(ROOT / 'models/tools'), str(ROOT / 'models/bookings')]

FLOOR = {2029: 7.25, 2030: 9.50, 2031: 11.00, 2032: 12.50, 2033: 14.00, 2034: 15.50, 2035: 17.00}   # LAB-4.01, January 1
FEDERAL_2025 = 7.25
SNAP_RATE = 0.30 * (1 - 0.45)        # SNAP's 30% benefit reduction on earnings after INC-2.02's 45% deduction
RENT_RATE = 0.30                     # assisted housing: rent is 30% of adjusted income
PAYROLL = 0.0765
PRICES_SHARE = 0.75                  # who pays: prices 75%, profits 25% (labelled)
_CACHE = {}


def wage_index(y):
    """CBO's average wage per job, 2025 = 1; 3.5% a year after CBO's last year (2036)."""
    import params
    if y <= 2036:
        return params.wage_factor(y)
    return params.wage_factor(2036) * 1.035 ** (y - 2036)


def floor_cal(t):
    if t <= 2035:
        return FLOOR.get(t, 7.25)
    return FLOOR[2035] * wage_index(t) / wage_index(2035)      # LAB-4.02: indexed to the median wage from 2036


def floor_fy(y):
    return 0.25 * floor_cal(y - 1) + 0.75 * floor_cal(y)


def workers(B):
    """[(unit, [(hourly 2025 rate, annual hours), ...])] for the 2029 baseline units with imputed hours."""
    import data
    raw = {(u['hh'], u['tid']): u for u in data.load(2025)[0]}
    out = []
    for u in B['units']:
        r = raw[(u['hh'], u['tid'])]
        ps = []
        for w, h, k in (('wage_h', 'hrs_h', 'wks_h'), ('wage_s', 'hrs_s', 'wks_s')):
            hours = r[h] * r[k]
            if r[w] > 0 and hours > 0:
                ps.append((max(r[w] / hours, FEDERAL_2025), hours))
        if ps:
            out.append((u, ps))
    return out


def gross(ps, y):
    """The floor's raise in fiscal year y, nominal dollars: each worker's hours times the floor less the worker's rate,
    taken in each calendar year (none where the worker is already above that year's floor) and then blended, a quarter of
    calendar y-1 and three quarters of y (Codex on #554: blending the floors first missed workers between them)."""
    g = wage_index(y)
    return sum((0.25 * max(0.0, floor_cal(y - 1) - rate * g) + 0.75 * max(0.0, floor_cal(y) - rate * g)) * hours
               for rate, hours in ps)


def keep_share(u, raise_, L, spm_snap, R=3.8, spm_housing=False):
    """The share of a raise kept (2029 law and the plan's layers, as the module docstring says), on the unit's 2029
    incomes."""
    import tax
    import rules
    import health_cost_review as HC
    from params import econ
    if raise_ <= 0:
        return 0.0
    defl = econ('cpiu', 2029) / econ('cpiu', 2026)      # Codex on #554

    def net(extra):
        v = dict(u)
        v['wage_h'] = u['wage_h'] + extra
        t = tax.unit_tax(v, L)
        it = t['income_tax'] + t['actc'] + t['ctc_nonref']   # FAM-1 replaces both parts of the child credit
        if not rules.eitc_kids(v):
            w = dict(v, **{'t_' + k: x for k, x in t.items()})
            it -= rules.inc1_childless_eitc(w, L)          # INC-1.01's credit in place of the 2029 one
        fs = 'joint' if t['fs'] == 'joint' else 'single'
        # the contribution's poverty lines are in 2026 dollars: put the 2029 AGI in 2026 dollars, and the charge back
        hc = defl * HC.unified_charge(t['agi'] / defl, fs, max(u['n_people'], 1),
                                      HC.unified_spec(R=R, S=0.0, **HC.booked_exemption()), 'base')
        return -it - hc
    kept = (raise_ * (1 - PAYROLL - (SNAP_RATE if spm_snap else 0.0) - (RENT_RATE if spm_housing else 0.0))
            + net(raise_) - net(0.0))
    return max(kept, 0.0) / raise_


def estimate():
    """The floor on the 2029 baseline units: {tid: dict(hh, w, gross {FY: $}, keep)} and the totals."""
    if 'est' in _CACHE:
        return _CACHE['est']
    import health_financing as HF
    _, _, _, _, X = HF.keys()
    B = X['B']
    L = B['law']
    snap = {s['spm']: s['snap'] > 0 for s in B['spm']}
    rent = {s['spm']: s['housing'] > 0 for s in B['spm']}
    out = {}
    for u, ps in workers(B):
        gy = {y: gross(ps, y) for y in range(2030, 2041)}
        if not any(gy.values()):
            continue
        r29 = (gy[2035] or gy[2040]) / (wage_index(2035) / wage_index(2029))   # FY2035's raise on 2029 incomes
        k = keep_share(u, r29, L, snap.get(u['spm'], False), spm_housing=rent.get(u['spm'], False))
        out[u['tid']] = dict(hh=u['hh'], w=u['weight'], gross=gy, keep=k)
    _CACHE['est'] = out
    return out


def totals():
    """FY2030-40 totals on the 2029 weights ($B nominal): gross and kept; the number of workers' units reached."""
    E = estimate()
    g = {y: sum(e['w'] * e['gross'][y] for e in E.values()) / 1e9 for y in range(2030, 2041)}
    k = {y: sum(e['w'] * e['gross'][y] * e['keep'] for e in E.values()) / 1e9 for y in range(2030, 2041)}
    n = {y: sum(e['w'] for e in E.values() if e['gross'][y] > 0) / 1e6 for y in range(2030, 2041)}
    return dict(gross=g, kept=k, units_m=n)


if __name__ == '__main__':
    t = totals()
    for y in range(2030, 2041):
        print(y, 'floor %.2f' % floor_fy(y), 'gross $%.1fB' % t['gross'][y], 'kept $%.1fB' % t['kept'][y],
              '%.0f%%' % (100 * t['kept'][y] / t['gross'][y]), 'units %.1fM' % t['units_m'][y])
