"""Line workers: how fast the grid can grow with the workers the plan trains (engine option `lineCrew`, 0.8.0).

Role: turns the plan's training goal (workers above the BLS trend by a year) into a yearly limit on grid growth, as a multiple of the first year's growth. Status: working.
Decided by Espen on December 29, 2026 (dossiers/clean-power/memos/14-line-workers.md, choices 1 and 2).
The rule is the delivery model's (`models/tools/delivery/demand_world.py`, line_caps, reading B): BLS's trend staffs about today's grid work. Everything above it, including the lines that
today's law brings, needs added workers. The limit follows the goal, not the trade's past growth. Added workers stop growing in the goal year. Inputs: `assumptions.csv` (`line_worker_*`),
`../delivery/parameters.csv`. It applies to the plan's cases only: the training is the plan's, and what the trade would do without it isn't modeled.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = {r['id']: float(r['value']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'delivery', 'parameters.csv'), encoding='utf-8'))
     if r['id'] in ('emp_2025_line_workers', 'emp_2035_line_workers', 'jobs_per_million_transmission', 'line_worker_share_grid', 'build_first_year_share')}
FIRST = 2030   # the plan's first building year


def trend(y):
    """BLS's projected line workers, thousands."""
    e0, e1 = D['emp_2025_line_workers'], D['emp_2035_line_workers']
    return e0 * (e1 / e0) ** ((y - 2025) / 10)


def added(A, goal=None):
    """{year: thousand workers above trend}: steady growth from the first training year that reaches the goal in the goal year, then held."""
    a = lambda k: A[k]['value']
    goal, y0, y1 = a('line_worker_goal') if goal is None else goal, int(a('line_worker_from')), int(a('line_worker_goal_year'))
    g = ((trend(y1) + goal) / trend(y0 - 1)) ** (1 / (y1 - y0 + 1))
    return {y: trend(y0 - 1) * g ** (y - y0 + 1) - trend(y) if y <= y1 else goal for y in range(y0, 2051)}


def world(A, goal=None):
    """{year: the most the grid can grow, as a multiple of the first year's growth}."""
    f, base = added(A, goal), A['line_worker_grid_bn']['value']
    bn = 1 / (D['jobs_per_million_transmission'] * D['line_worker_share_grid'])   # $ billion of grid work a year per thousand line workers
    # building opens partway through the first year, so the same workers staff more of that year's work (the delivery model's build_first_year_share)
    return {str(y): round(1 + f[y] * bn / (D['build_first_year_share'] if y == FIRST else 1) / base, 6) for y in range(FIRST, 2051)}
