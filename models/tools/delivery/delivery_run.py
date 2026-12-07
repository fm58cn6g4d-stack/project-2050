#!/usr/bin/env python3
"""The delivery-capacity model's one command (`MOD-delivery`).

Role: the entry point of `MOD-delivery` (`MODEL-CARD.md`, "How to run"). Status: exploratory. Standard library only.

    python3 models/tools/delivery/delivery_run.py                 # writes results.json beside this file
    python3 models/tools/delivery/delivery_run.py --out DIR       # writes DIR/results.json
    python3 models/tools/delivery/delivery_run.py --print         # the plain-text report, no file
    python3 models/tools/delivery/delivery_run.py --record --out build/delivery-recorded

`--record` stamps the commit and appends a `RUN-delivery-...` row to `models/runs.csv` (`models/runlog.py`).
"""
import argparse, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'models'))
import runlog  # noqa: E402  (models/runlog.py)
import delivery_model as M  # noqa: E402

MODEL_ID, VERSION, STATUS = 'MOD-delivery', '0.13.0', 'exploratory'
UNITS = ('thousands of workers (people employed, not full-time equivalents) by calendar year 2029-2040; the labor force '
         'in millions; growth and ceilings in percentage points a year above the BLS baseline; agency staff as people on board at '
         'the end of a fiscal year; changes as counts by calendar year; physical limits in each item\'s own unit; the economy-wide indicators in percent of potential output and $ billion by '
         'fiscal year, nominal')
BASELINE = ("BLS Employment Projections 2025-35 by occupation (SRC-3330), extended to 2040 at the same rate; CBO's "
            "February 2026 labor force (ten-year projections to 2036, long-term levels after); the immigration model's "
            "added labor force (MOD-immigration, its labor-market module, not booked); the plan's build above current law "
            "from the energy, housing and transportation models as read on December 3, 2026 (build_paths.csv); a scenario on MOD-energy's demand world, read from its engine (demand_world_build.csv); agency staff from "
            "OPM's September 2026 files; the dossiers' delivery sections as they stood on December 3, 2026 (change_events.csv); the budget model's case mixed as "
            "committed (legacy/sources/recovery-budget-audit.csv, models/data/whole-federal-budget.csv)")
SCORING = ('not a budget score: a count of workers needed against workers the country can plausibly add; no wage, price '
           'or macroeconomic feedback is solved for; price pressure is a three-level flag, not a forecast; the economy-wide '
           'indicators are bounded readings against CBO\'s output gap, not a macroeconomic model, and book nothing')
UNCERTAINTY = ('bounds, not probability intervals: favourable runs low demand with the high growth ceiling, stress runs '
               'high demand with the low ceiling; the growth ceilings are judgments informed by history and are the '
               'most arguable inputs')


def code_files():
    files = {os.path.realpath(__file__), os.path.realpath(M.__file__), os.path.realpath(M.CARE_TOOL),
             os.path.join(HERE, 'build_paths.py'), os.path.realpath(M.INST.__file__), os.path.realpath(M.ECON.__file__),
             os.path.realpath(M.BAAJA.__file__), os.path.realpath(M.DW.__file__)}   # build_paths.py writes build_paths.csv, an input
    return sorted(files)


def header(commit=None):
    return runlog.header(MODEL_ID, VERSION, STATUS, code=code_files(), inputs=M.INPUT_FILES, units=UNITS,
                         price_basis='not applicable (counts of workers)', year_type='calendar', baseline_vintage=BASELINE,
                         scoring_convention=SCORING, scenarios=list(M.CASES), uncertainty=UNCERTAINTY, commit=commit)


def build():
    return M.rounded(M.run())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=HERE, help='directory for results.json (default: this folder)')
    ap.add_argument('--print', action='store_true', help='print the plain-text report; write nothing')
    ap.add_argument('--record', action='store_true', help='stamp the commit and append a RUN- row to models/runs.csv')
    a = ap.parse_args(argv)
    if a.print:
        M.report()
        return 0
    commit = runlog.commit_for(code_files() + M.INPUT_FILES) if a.record else None
    out = runlog.stamp(build(), header(commit))
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, 'results.json')
    runlog.write_json(path, out)
    if a.record:
        cmd = 'python3 models/tools/delivery/delivery_run.py --record' + (
            '' if os.path.abspath(a.out) == HERE else f' --out {os.path.relpath(a.out, ROOT)}')
        print('recorded', runlog.record(path, cmd))
    return 0


if __name__ == '__main__':
    sys.exit(main())
