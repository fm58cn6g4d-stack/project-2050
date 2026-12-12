#!/usr/bin/env python3
"""household_runs.py: the household-model runs behind the scenario app's levers (round 3, phase 2, step 7).

Role: runs the household model's rules (`models/tools/household/rules.py`, with the plan's parameters in
`plan-parameters.csv`) on the 2029 baseline households at other values of a lever's parameter, and writes what each run
measured to `models/data/budget/scenario-app/household-runs.csv`. The lever registry (`levers.py`) reads the file for
the per-unit figures it could not take from a booked source: the design's "build-time per-unit figure from one
household-model run per lever" (`dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md`, part 2,
"What each kind of lever can do"). Status: step 7: the child benefit's two amounts (per-unit figures, part 1) and three threshold levers stored at a
few points each (part 2): the child benefit's phase-out line, the surtax's line and INC-1's upper tier's pay floor. Books nothing and moves no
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
import argparse, csv, datetime, io, json, os, sys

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


# Threshold levers (the design's "full run" kind): the household model run at a few points of the line, stored; the page
# prices a value at the nearest stored point. Each: (lever, parameter, rule, plan-parameters prefix, the parameter's plan
# id, how the rule's numbers follow it, the points, what the line is). Lines above about $1M are not modeled (step 8).
THRESHOLDS = [
    ("CHILD-BENEFIT", "phaseout_joint", "afa_child_benefit", "fam1", "po_first_joint",
     lambda P, v: dict(P, po_first_joint=v, po_first_other=v * P["po_first_other"] / P["po_first_joint"]),
     (75000, 100000, 125000, 150000, 200000, 250000, 300000),
     "the first phase-out line (joint; other returns at the plan's 75% of it)"),
    ("SURTAX", "line_single", "surtax_100k", "c20", "line_other",
     lambda P, v: dict(P, line_other=v, line_joint=v * P["line_joint"] / P["line_other"]),
     (50000, 75000, 100000, 150000, 200000, 250000, 300000, 400000, 500000),
     "the surtax line (single; joint at the plan's twice it), on AGI"),
    ("INC1-UPPER", "pay_floor", "inc1_upper_tier", "inc1u", "pay_floor",
     lambda P, v: dict(P, pay_floor=v),
     (40000, 50000, 60000, 70000, 80000, 90000),
     "the pay floor (2026 dollars, per worker; the cap stays at $100,000)"),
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
    for lid, pid, rule, prefix, name, follow, points, what in THRESHOLDS:
        P0 = rules.plan(prefix)
        fn = rules.RULES[rule]
        pv = P0[name]
        c0 = sum(u["weight"] * fn(u, L, P0) for u in units) / 1e9
        for v in points:
            c1 = c0 if v == pv else sum(u["weight"] * fn(u, L, follow(P0, v)) for u in units) / 1e9
            out.append({
                "lever_id": lid, "param_id": pid, "kind": "runs", "rule": "rules." + rule, "plan_value": "%g" % pv,
                "point": "%g" % v, "plan_cost_bn_2029": _bn(c0), "point_cost_bn_2029": _bn(c1), "change_bn_2029": _bn(c1 - c0),
                "change_share": "%.6f" % ((c1 - c0) / c0 + 0.0), "per": "",
                "measured": ("%s at $%s: the rule's total at 2029 law is $%.2fB a year against $%.2fB at the plan's $%s "
                             "(%+.1f%%; static, full take-up, CPS ASEC 2026 aged to 2029)") % (
                                 what, format(v, ",.0f"), c1, c0, format(pv, ",.0f"), 100 * (c1 - c0) / c0 + 0.0),
                "model_version": run.VERSION})
    return out


def share_at(lid, pid, value):
    """A threshold's change in its rule's total at `value`, as a share of the total at the plan's value: the same run
    as a stored point, at any value (a full run prices a threshold exactly with it; full_run.py)."""
    budget, rules, run = _household()
    spec = next(t for t in THRESHOLDS if t[0] == lid and t[1] == pid)
    _, _, rule, prefix, name, follow, _, _ = spec
    B = budget.baseline(2029)
    L, units = B["law"], B["units"]
    P0, fn = rules.plan(prefix), rules.RULES[rule]
    c0 = sum(u["weight"] * fn(u, L, P0) for u in units)
    c1 = sum(u["weight"] * fn(u, L, follow(P0, float(value))) for u in units)
    return (c1 - c0) / c0 + 0.0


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
    ap.add_argument("--share", nargs=3, metavar=("LEVER", "PARAM", "VALUE"),
                    help="print a threshold's share at VALUE as JSON (a full run's exact price) and write nothing")
    a = ap.parse_args()
    if a.share:
        print(json.dumps(share_at(a.share[0], a.share[1], a.share[2])))
        return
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
