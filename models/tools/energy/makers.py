"""Factories that make wind turbines and solar modules, and wind developers: how fast each can grow (engine option `makers`, 0.7.0).

Role: builds the engine's settings from the grid simulator's supply-chain table (`../grid/data/industries.csv`, rows solar, wind and windzone; its rule is `../grid/gridsim/industry.py`)
and this model's own rows in `assumptions.csv` (`maker_*`). Status: working. Decided by Espen on December 29, 2026 (memo 12, choice 1).
The rule: makers add capacity when what buyers would pay for one more unit, times the years of orders they can count on, is worth more than the plant costs. What buyers would pay is the
extra cost at which they would want no more than factories can make. New capacity opens after a lead time. The response is held to the range it was fitted on.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, '..', 'grid', 'data', 'industries.csv')
KEYS = ('start', 'price', 'slope', 'stretch', 'capacity_cost', 'lead', 'response', 'credit', 'credit_ends', 'idle_close', 'ahead')
SLOW = {'response': 'low', 'lead': 'high', 'stretch': 'low', 'ahead': 'low'}   # slow on every measure


def world(A, slow=False):
    """A: the model's assumptions. slow: every chain at the slow end of its range."""
    a, t = (lambda k: A[k]['value']), {}
    for r in csv.DictReader(open(TABLE, encoding='utf-8')):
        if r['chain'] in ('solar', 'wind', 'windzone') and r['key'] in KEYS:
            t.setdefault(r['chain'], {})[r['key']] = float(r[SLOW.get(r['key'], 'value') if slow else 'value'])
    t['windzone'].update(start=a('maker_wind_areas_start') * 1000, stretch=a('maker_wind_areas_stretch'))   # the national sum of areas, not one area
    return dict(t, creditFrom=int(a('maker_credit_from')), creditTo=int(a('maker_credit_to')), grant=a('maker_grant_share'), yearsLaw=int(a('maker_order_years_law')), yearsMarket=int(a('maker_order_years_market')),
                expect=int(a('law_year')), wacc=a('maker_wacc'), qmax=dict(wind=a('maker_qmax_wind'), windzone=a('maker_qmax_areas')))
