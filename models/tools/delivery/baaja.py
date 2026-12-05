#!/usr/bin/env python3
"""The delivery-capacity model's BAAJA paths: agency staffing under two capacity paths, and what it means for permitting.

Role: a scenario layer of `MOD-delivery` (from 0.9.0). Status: exploratory; a scenario analysis that books nothing.
Standard library only. Asked for by Espen on December 4, 2026: re-run the energy and delivery models with the
Bipartisan American Affordability and Jobs Act (BAAJA, H.R. 2347, signed December 3, 2026) in the baseline, under two
paths for agency capacity:

- **Path E (early):** from FY2027 to FY2029 Congress steadily raises appropriations and staff at the permitting agencies
  and at HUD.
- **Path L (late):** small increases in FY2027-28; most re-staffing is enacted in 2029 with the plan.

Every lever is in `baaja_paths.csv` (by path and year) and every agency fact in `baaja_agencies.csv`; this file holds
only the arithmetic. The energy model's runs (`models/tools/energy/baaja_run.py`) read `permit_path()` and `grid_start()`.

The arithmetic, in four steps:
1. **Staff by fiscal year** (`staff_paths`). Each agency starts from its latest count. Each year it adds the path's share
   of its own record gain, up to its target. The record is read two ways, as in the hiring calendar
   (`institutions.py`): as a percentage of its size, and as staff added a year. The model does not choose.
2. **Verdicts** (`verdicts`). The year each agency reaches its target, against the year it is due: on time (a year or
   more early), just in time (the due year), or late. ("Just in time", not "tight": the hiring calendar in institutions.py
   uses "tight" for a different test, a need above three-quarters of the record; the review of #588.)
3. **Permitting capacity** (`capacity_index`). For the agencies that review energy projects, staff on board against
   target, weighted by each agency's share of that review work and lagged a year for new staff to become productive.
4. **The law's effect** (`permit_path`). BAAJA's full effect ramps in over four years from 2027 (the energy engine's
   convention for a permitting law; FERC's rules are due within 180 days to two years). The part that works without
   staff (court limits, exclusions, the backstop's legal test) applies in full; the part that depends on reviewers
   meeting the new deadlines is scaled by the capacity index.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
PATHS_FILE = os.path.join(HERE, 'baaja_paths.csv')
AGENCIES_FILE = os.path.join(HERE, 'baaja_agencies.csv')
INPUT_FILES = [PATHS_FILE, AGENCIES_FILE]

PATHS = ('E', 'L')
PATH_NAMES = {'E': 'Path E (early): Congress raises permitting and HUD staff steadily over FY2027-29',
              'L': 'Path L (late): small increases in FY2027-28; most re-staffing enacted in 2029 with the plan'}
READINGS = ('pct', 'number')
FYS = list(range(2027, 2041))
CAL = list(range(2025, 2051))


def _rows(path):
    with open(path, newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def levers():
    """{path: {lever: {year or 'all': value}}} from baaja_paths.csv; path 'both' fills both paths."""
    out = {p: {} for p in PATHS}
    for r in _rows(PATHS_FILE):
        for p in (PATHS if r['path'] == 'both' else (r['path'],)):
            out[p].setdefault(r['lever'], {})[r['year'] if r['year'] in ('', 'all') else int(r['year'])] = float(r['value'])
    return out


def lever(L, path, name, year=None):
    """A lever's value: the year's own row, else the latest earlier year's, else the 'all' row."""
    d = L[path][name]
    if year is not None:
        ys = [y for y in d if isinstance(y, int) and y <= year]
        if ys:
            return d[max(ys)]
    return d.get('all', d.get('', None))


def agencies():
    out = []
    for r in _rows(AGENCIES_FILE):
        r = dict(r)
        for k in ('base_staff', 'pre2025_staff', 'need_uplift', 'record_pct_sustained', 'record_staff_sustained', 'energy_weight'):
            r[k] = float(r[k]) if r[k] not in ('', None) else 0.0
        r['due_fy'] = int(r['due_fy'])
        r['target'] = float(r['target']) if r.get('target') else r['pre2025_staff'] * (1 + r['need_uplift'])
        out.append(r)
    return out


def staff_paths(L=None, ags=None):
    """Staff on board at the end of each fiscal year, by path and reading."""
    L, ags = L or levers(), ags or agencies()
    out = {}
    for a in ags:
        group = a['group']
        for p in PATHS:
            for rd in READINGS:
                s, path = a['base_staff'], {}
                for fy in FYS:
                    share = lever(L, p, 'hire_share_' + group, fy)
                    gain = s * a['record_pct_sustained'] / 100 if rd == 'pct' else a['record_staff_sustained']
                    s = min(max(s, a['target']), s + share * gain) if s < a['target'] else s
                    path[fy] = s
                out[(a['id'], p, rd)] = path
    return out


def _verdict(reached, due):
    if reached is None:
        return 'late: not by 2040'
    if reached <= due - 1:
        return 'on time'
    if reached == due:
        return 'just in time'
    n = reached - due
    return f"late by {n} year" + ('s' if n != 1 else '')


def verdicts(L=None, ags=None):
    L, ags = L or levers(), ags or agencies()
    sp = staff_paths(L, ags)
    out = {}
    for a in ags:
        d = dict(agency=a['agency'], group=a['group'], base_staff=a['base_staff'], base_year=a['base_year'],
                 pre2025_staff=a['pre2025_staff'], target=a['target'], due_fy=a['due_fy'], target_basis=a['target_basis'],
                 record_basis=a['record_basis'], paths={})
        for p in PATHS:
            d['paths'][p] = {}
            for rd in READINGS:
                path = sp[(a['id'], p, rd)]
                reached = next((fy for fy in FYS if path[fy] >= a['target'] - 1e-6), None)
                d['paths'][p][rd] = dict(reached_fy=reached if reached is not None else 'not by 2040', verdict=_verdict(reached, a['due_fy']),
                                         staff={fy: path[fy] for fy in FYS}, share_of_target={fy: min(1.0, path[fy] / a['target']) for fy in FYS})
        out[a['id']] = d
    return out


def capacity_index(L=None, ags=None, readings=READINGS):
    """Permitting capacity by calendar year, by path: the energy-weighted share of target on board, lagged for new staff
    to become productive, averaged over the two readings of the record. 2026 and earlier use the base staff."""
    L, ags = L or levers(), ags or agencies()
    sp = staff_paths(L, ags)
    w = {a['id']: a['energy_weight'] for a in ags if a['energy_weight'] > 0}
    tot = sum(w.values())
    out = {}
    for p in PATHS:
        lag = int(lever(L, p, 'productivity_lag_years'))
        out[p] = {}
        for y in CAL:
            fy = y - lag
            v = 0.0
            for a in ags:
                if a['id'] not in w:
                    continue
                staff = (sum(sp[(a['id'], p, rd)][fy] for rd in readings) / len(readings)) if fy in FYS else (
                    a['base_staff'] if fy < FYS[0] else sum(sp[(a['id'], p, rd)][FYS[-1]] for rd in readings) / len(readings))
                v += w[a['id']] * min(1.0, staff / a['target'])
            out[p][y] = v / tot
    return out


def permit_path(L=None, ags=None, readings=READINGS):
    """BAAJA's effect in the energy engine (0 to 1, as the engine's `phi`) by calendar year and path."""
    L, ags = L or levers(), ags or agencies()
    c = capacity_index(L, ags, readings)
    out = {}
    for p in PATHS:
        start, ramp, free = lever(L, p, 'permit_start_year'), lever(L, p, 'permit_ramp_years'), lever(L, p, 'staff_free_share')
        out[p] = {y: max(0.0, min(1.0, (y - start) / ramp)) * (free + (1 - free) * c[p][y]) for y in CAL}
    return out


def statutory_path(L=None):
    """The law at full strength (every agency at target): the engine's own four-year ramp from 2027."""
    L = L or levers()
    start, ramp = lever(L, 'E', 'permit_start_year'), lever(L, 'E', 'permit_ramp_years')
    return {y: max(0.0, min(1.0, (y - start) / ramp)) for y in CAL}


def grid_start(L=None):
    L = L or levers()
    return {p: int(lever(L, p, 'grid_start_year')) for p in PATHS}


def line_arrival(L=None, ags=None):
    """The year the public builder's first new high-voltage lines carry power, by path: the builder's start, plus a year
    to pick projects, plus the review (BAAJA's deadlines, stretched by the capacity index averaged over the review
    years), plus construction. The same sum without BAAJA, at full staff, is shown beside it."""
    L, ags = L or levers(), ags or agencies()
    c = capacity_index(L, ags)
    out = {}
    for p in PATHS:
        g, pick, rev, build = grid_start(L)[p], lever(L, p, 'line_pick_years'), lever(L, p, 'line_review_years'), lever(L, p, 'line_build_years')
        start_review = g + pick
        yrs = [y for y in CAL if start_review <= y < start_review + rev + 1] or [int(start_review)]
        cap = sum(c[p][y] for y in yrs) / len(yrs)
        review = rev / cap
        arrive = start_review + review + build
        out[p] = dict(builder_start=g, review_starts=start_review, capacity_during_review=cap, review_years=review,
                      build_years=build, first_lines_in_service=arrive, first_lines_year=int(arrive + 0.5 - 1e-9),
                      without_baaja=g + pick + lever(L, p, 'line_review_years_pre_baaja') + build)
    for p in PATHS:
        out[p]['range'] = dict(
            early=grid_start(L)[p] + lever(L, p, 'line_pick_years') + lever(L, p, 'line_review_years_low') + lever(L, p, 'line_build_years_low'),
            late=grid_start(L)[p] + lever(L, p, 'line_pick_years') + lever(L, p, 'line_review_years_high') / out[p]['capacity_during_review']
            + lever(L, p, 'line_build_years_high'))
    return out


def hud_launch(L=None, ags=None):
    """HUD: the share of the plan's staffing path on board in FY2030-34 (awards are sized to staff, `DEC-2026-12-04-20`),
    by path and reading. The plan's path is the hiring calendar's: a quarter of the +3,300 target a year from FY2030."""
    L, ags = L or levers(), ags or agencies()
    v = verdicts(L, ags)['hud']
    base, tgt = v['base_staff'], v['target']
    plan = {fy: base + (tgt - base) * min(1.0, max(0, fy - 2029) * 0.25) for fy in range(2030, 2035)}
    out = {'plan_staff': plan}
    for p in PATHS:
        out[p] = {}
        for rd in READINGS:
            st = v['paths'][p][rd]['staff']
            # how far behind the plan's path: the first plan year whose staffing the agency has not yet reached
            out[p][rd] = dict(on_board={fy: st[fy] for fy in plan}, share_of_plan={fy: min(1.0, st[fy] / plan[fy]) for fy in plan},
                              program_staff_fy2032=max(0.0, st[2032] - base))
    return out


def run():
    L, ags = levers(), agencies()
    return dict(
        note=('A scenario analysis (Espen, December 4, 2026): BAAJA in the baseline under two capacity paths. Books nothing. '
              'Levers: baaja_paths.csv; agencies: baaja_agencies.csv. Staff on board at the end of each fiscal year; the '
              'capacity index and the law\'s effect by calendar year.'),
        paths=PATH_NAMES,
        agencies=verdicts(L, ags),
        capacity_index=capacity_index(L, ags),
        permit_path=permit_path(L, ags),
        statutory_path=statutory_path(L),
        grid_start=grid_start(L),
        line_arrival=line_arrival(L, ags),
        hud=hud_launch(L, ags))


if __name__ == '__main__':
    import json
    print(json.dumps(run(), indent=1, default=str)[:4000])
