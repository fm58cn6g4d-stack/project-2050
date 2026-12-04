#!/usr/bin/env python3
"""Builds `build_paths.csv`: the plan's physical build and construction spending by year, above current law.

Role: the stage 2 demand input of `MOD-delivery` (`MODEL-CARD.md`). Status: exploratory. Standard library only.

    python3 models/tools/delivery/build_paths.py            # rewrites build_paths.csv
    python3 models/tools/delivery/build_paths.py --check    # exit 1 if the committed file is stale

It reads the year-by-year tables in `dossiers/foundations/delivery-capacity/research/data/` (read from the energy,
housing and transportation models on December 3, 2026; research note 04 gives the commands) and writes one row per
quantity and calendar year 2030-2040. Fiscal-year figures are read as the calendar year of the same number.
Dollar quantities are put in 2024 dollars at `DEFLATE` a year, because the jobs-per-dollar figures are in 2024 prices.
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DATA = os.path.join(ROOT, 'dossiers', 'foundations', 'delivery-capacity', 'research', 'data')
OUT = os.path.join(HERE, 'build_paths.csv')
YEARS = range(2030, 2041)
DEFLATE = 0.025           # a year from 2024: the transportation model's own inflation assumption (moving_america.py INFL)
TX_BASE_CAPEX_BN = 30.0   # transmission investment a year at today's pace, 2024 dollars: the energy engine's own assumption
SOURCES = ['energy_additions_gw.csv', 'energy_adoption_tx.csv', 'housing_lines_bn.csv', 'transportation_program_bn.csv']


def rows(name):
    with open(os.path.join(DATA, name), newline='') as fh:
        return list(csv.DictReader(fh))


def real(x, y):
    return x / (1 + DEFLATE) ** (y - 2024)


def build():
    out = []

    def add(q, unit, basis, vals):
        for y in YEARS:
            out.append(dict(quantity=q, year=y, value=round(vals[y], 4), unit=unit, basis=basis))
    add_ = {(r['scenario'], int(r['year_online'])): r for r in rows('energy_additions_gw.csv')}
    for tech, col in (('solar', 'solar_gw'), ('wind', 'wind_gw'), ('storage', 'stor_net_gw')):
        add(tech + '_extra_gw', 'GW coming online in the year, plan less current law',
            'energy_additions_gw.csv: plan_decided less current_law (MOD-energy engine re-run; research note 04)',
            {y: max(0.0, float(add_[('plan_decided', y)][col]) - float(add_[('current_law', y)][col])) for y in YEARS})
    ad = {(r['scenario'], int(r['year'])): r for r in rows('energy_adoption_tx.csv')}
    hp = 'derived_hp_conversions_m_homes_per_yr(=d_hp*84m)'
    add('heat_pump_extra_homes_m', 'million homes converted in the year, plan less current law',
        "energy_adoption_tx.csv: the engine's heat-pump share times its 84 million fossil-heated homes, plan_decided less current_law",
        {y: max(0.0, float(ad[('plan_decided', y)][hp]) - float(ad[('current_law', y)][hp])) for y in YEARS})
    add('transmission_extra_capex_bn', '$ billion a year, 2024 dollars, plan less current law',
        f"energy_adoption_tx.csv: the engine's transmission growth rate, plan over current law, less one, times ${TX_BASE_CAPEX_BN:.0f}B a year (the engine's own figure for today's pace)",
        {y: TX_BASE_CAPEX_BN * (float(ad[('plan_decided', y)]['tx_growth_pct_per_yr']) / float(ad[('current_law', y)]['tx_growth_pct_per_yr']) - 1) for y in YEARS})
    h = {r['row']: r for r in rows('housing_lines_bn.csv')}
    add('housing_grant_outlays_share', "share of the decade's new-construction money spent in the year",
        'housing_lines_bn.csv: derived_outlays_revolving_grants_ramped (the dossier\'s award ramp with the housing model\'s spend-out), over its FY2030-40 sum',
        (lambda p: {y: p[y] / sum(p.values()) for y in YEARS})({y: float(h['derived_outlays_revolving_grants_ramped'][f'FY{y}'] or 0) for y in YEARS}))
    add('housing_repair_bn', '$ billion a year, 2024 dollars',
        'housing_lines_bn.csv: public housing repair (hou-5-01) plus the home repair fund (hou-12-01), outlays',
        {y: real(float(h['hou-5-01-public-housing-repair'][f'FY{y}']) + float(h['hou-12-01-home-repair-fund'][f'FY{y}']), y) for y in YEARS})
    t = {int(r['fy']): r for r in rows('transportation_program_bn.csv')}
    add('transportation_extra_bn', '$ billion a year, 2024 dollars, program above a current-law proxy, one year after it is obligated',
        'transportation_program_bn.csv: increment_over_proxy_total of the year before (the model gives budget authority, not outlays; the one-year lag is this model\'s)',
        {y: real(float(t[y - 1]['increment_over_proxy_total']), y) for y in YEARS})
    return out


def text(out):
    import io
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=['quantity', 'year', 'value', 'unit', 'basis'], lineterminator='\n')
    w.writeheader(); w.writerows(out)
    return buf.getvalue()


if __name__ == '__main__':
    s = text(build())
    if '--check' in sys.argv:
        sys.exit(0 if open(OUT).read() == s else 1)
    open(OUT, 'w').write(s)
