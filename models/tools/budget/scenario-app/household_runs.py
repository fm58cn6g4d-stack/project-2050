#!/usr/bin/env python3
"""household_runs.py: the household-model runs behind the scenario app's levers (round 3, phase 2, step 7).

Role: runs the household model's rules (`models/tools/household/rules.py`, with the plan's parameters in
`plan-parameters.csv`) on the 2029 baseline households at other values of a lever's parameter, and writes what each run
measured to `models/data/budget/scenario-app/household-runs.csv`. The lever registry (`levers.py`) reads the file for
the per-unit figures it could not take from a booked source: the design's "build-time per-unit figure from one
household-model run per lever" (`dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md`, part 2,
"What each kind of lever can do"). Status: step 7, part 1: the child benefit's two amounts. Books nothing and moves no
booked figure: the runs price changes from the plan, and at the plan's values every change is zero.

    python3 models/tools/budget/scenario-app/household_runs.py           # run and rewrite household-runs.csv
    python3 models/tools/budget/scenario-app/household_runs.py --check   # fail if the committed file is not what a run gives

What a run measures (static, full take-up, the household model's conventions, tax year 2029, 2029 dollars): the
provision's cost summed over the CPS tax units at their weights, at the plan's value and at the run's point, and the
children the benefit reaches by age band. The per-unit figure is the change as a share of the provision's cost at the
plan's values; `levers.py` prices it on the booked line's FY2040 amount ("priced on the line's path").
The file keeps each row's run date when a new run gives the same figures, so `--check` compares figures, not dates.
Standard library only (the household model's own modules).
"""
import argparse, csv, datetime, io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
HOUSEHOLD = os.path.join(ROOT, "models", "tools", "household")
OUT = os.path.join(ROOT, "models", "data", "budget", "scenario-app", "household-runs.csv")
COLUMNS = ["lever_id", "param_id", "kind", "rule", "plan_value", "point", "plan_cost_bn_2029", "point_cost_bn_2029",
           "change_bn_2029", "change_share", "per", "measured", "model_version", "run_date"]
FIGURES = COLUMNS[:-2]   # what --check compares: the figures, not the model version or date of the run that gave them

# One run per benefit-amount lever: (lever, parameter, the rule, its plan-parameters id, the step a per-unit figure is for)
PER_UNIT = [
    ("CHILD-BENEFIT", "amount_6_17", "afa_child_benefit", "fam1.amount_6_17", 10),
    ("CHILD-BENEFIT", "amount_under_6", "afa_child_benefit", "fam1.amount_under_6", 10),
]


def _household():
    if HOUSEHOLD not in sys.path:
        sys.path.insert(0, HOUSEHOLD)
    import budget, rules, run   # noqa: E401  (the household model's modules)
    return budget, rules, run


def _bn(x):
    return "%.4f" % x


def runs():
    """The rows of household-runs.csv (without run dates)."""
    budget, rules, run = _household()
    B = budget.baseline(2029)
    L, units = B["law"], B["units"]
    out = []
    for lid, pid, rule, ppid, step in PER_UNIT:
        prefix, name = ppid.split(".")
        P0 = rules.plan(prefix)
        fn = rules.RULES[rule]
        pv = P0[name]
        P1 = dict(P0, **{name: pv + step})
        base = [fn(u, L, P0) for u in units]
        new = [fn(u, L, P1) for u in units]
        c0 = sum(u["weight"] * g for u, g in zip(units, base)) / 1e9
        c1 = sum(u["weight"] * g for u, g in zip(units, new)) / 1e9
        # the children the benefit reaches at the plan's values, by age band (millions; full take-up)
        paid = [u for u, g in zip(units, base) if g + u["t_ctc_total"] > 0]
        u6 = sum(u["weight"] * u["n_dep_u6"] for u in paid) / 1e6
        k617 = sum(u["weight"] * (u["n_dep_6_16"] + u["n_dep_17"]) for u in paid) / 1e6
        band = "under 6" if name == "amount_under_6" else "6-17"
        out.append({
            "lever_id": lid, "param_id": pid, "kind": "per_unit", "rule": "rules." + rule, "plan_value": "%g" % pv,
            "point": "%g" % (pv + step), "plan_cost_bn_2029": _bn(c0), "point_cost_bn_2029": _bn(c1),
            "change_bn_2029": _bn(c1 - c0), "change_share": "%.6f" % ((c1 - c0) / c0), "per": "%g" % step,
            "measured": ("children the benefit reaches at the plan's values (full take-up; CPS ASEC 2026 aged to 2029): "
                         "%.2f million under 6, %.2f million 6-17. $%g a month more for each child %s costs $%.2fB a "
                         "year at 2029 law, %.2f%% of FAM-1's $%.1fB net cost (the benefit less today's child and "
                         "other-dependent credits)") % (u6, k617, step, band, c1 - c0, 100 * (c1 - c0) / c0, c0),
            "model_version": run.VERSION})
    return out


def render(rows, old=None):
    """The CSV text; a row keeps its old run date and model version when its figures are unchanged, else today's."""
    today = datetime.date.today().isoformat()
    prev = {(r["lever_id"], r["param_id"], r["kind"], r["point"]): r for r in (old or [])}
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        p = prev.get((r["lever_id"], r["param_id"], r["kind"], r["point"]))
        same = p is not None and all(p[k] == r[k] for k in FIGURES)
        w.writerow(dict(r, run_date=p["run_date"], model_version=p["model_version"]) if same else dict(r, run_date=today))
    return buf.getvalue()


def read(path=OUT):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if household-runs.csv is not what a run gives")
    a = ap.parse_args()
    rows, old = runs(), read()
    if a.check:
        if [{k: r[k] for k in FIGURES} for r in old] != [{k: r[k] for k in FIGURES} for r in rows]:
            raise SystemExit("household-runs.csv is stale: run python3 models/tools/budget/scenario-app/household_runs.py, "
                             "then levers.py")
        print("household-runs.csv: %d runs, each what the household model gives now" % len(rows))
        return
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(rows, old))
    for r in rows:
        print("%s.%s: %s" % (r["lever_id"], r["param_id"], r["measured"]))


if __name__ == "__main__":
    main()
