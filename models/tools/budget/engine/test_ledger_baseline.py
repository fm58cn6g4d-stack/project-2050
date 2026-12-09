#!/usr/bin/env python3
"""test_ledger_baseline.py: the zero-difference gate for the account ledger as the baseline's base layer (R24.5).

Role: the check that the switch of `DEC-2026-12-01-22` (option B of
dossiers/foundations/fair-financing/notes/budget-model-unification.md) moves no figure. Status: current (R24.5).
Run by run-all.sh (step 5c) after the ledger and the baseline steps; standard library only.

fiscal-data.py computes the baseline's seven outlay categories for FY2010-2036 from the account ledger
(models/data/budget/accounts/ledger.csv) instead of CBO's category files. These tests hold that to zero difference:
  1. the category identity, inside the engine's own tests: the ledger's accounts and named bridges equal each outlay
     category of CBO's category files in every year FY2010-2036, to half the baseline's written precision;
  2. the baseline written both ways (from the ledger, and from CBO's category files alone with --no-ledger) agrees in
     every cell to rounding (one unit of its third decimal), and in practice byte for byte;
  3. the committed models/data/fiscal-baseline.csv (and this run's, under P2050_BUILD) is the ledger build;
  4. the gate stops the build when a ledger line moves by $1 million;
  5. the engine (fiscal-model.py) gives the same results on both baselines to rounding: current law, the scenarios,
     the program's interest and debt, and the D4 tests.
Every booked-plan and goal tool (the recovery budget, the whole-federal report, goal_cost.py) reads the baseline file
of test 3 and the engine's output of test 5; run-all.sh's comparison with the committed files covers what they write.
"""
import contextlib, csv, importlib.util, io, json, math, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
TOOLS = os.path.join(ROOT, "models", "tools")
DATA = os.path.join(ROOT, "models", "data")
LEDGER = os.path.join(DATA, "budget", "accounts", "ledger.csv")
CACHE = os.path.join(DATA, "cbo")
BUILD = os.environ.get("P2050_BUILD")
ROUNDING = 0.001 + 1e-9   # one unit of fiscal-baseline.csv's third decimal (billions)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


FD = module("zd_fiscal_data", os.path.join(HERE, "fiscal-data.py"))


def written(rows):
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "b.csv")
        with contextlib.redirect_stdout(io.StringIO()):
            FD.write(rows, p)
        with open(p) as f:
            return f.read()


def cells(text):
    r = list(csv.reader(text.splitlines()))
    return r[0], r[1:]


class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cbo = FD.build(CACHE)
        cls.led = FD.from_ledger(FD.build(CACHE), LEDGER)
        cls.cbo_text, cls.led_text = written(cls.cbo), written(cls.led)

    def test_1_category_identity(self):
        led = FD.ledger_categories(LEDGER)
        worst = 0.0
        for y in range(FD.LEDGER_YEARS[0], FD.LEDGER_YEARS[1] + 1):
            for c in FD.CATS_OUT:
                d = abs(led[(c, y)] - self.cbo[y][c])
                worst = max(worst, d)
                self.assertLessEqual(d, FD.GATE_TOL, "FY%d %s" % (y, c))
        self.assertLessEqual(worst, 0.0000006, "the bridges are written to the $1,000; the identity should hold to that")

    def test_2_both_ways_agree_to_rounding(self):
        h1, a = cells(self.led_text)
        h2, b = cells(self.cbo_text)
        self.assertEqual(h1, h2)
        self.assertEqual(len(a), len(b))
        differ = []
        for ra, rb in zip(a, b):
            for col, x, y in zip(h1, ra, rb):
                if x == y:
                    continue
                differ.append((ra[0], col, x, y))
                self.assertTrue(x and y, (ra[0], col, x, y))
                self.assertLessEqual(abs(float(x) - float(y)), ROUNDING, (ra[0], col, x, y))
        self.assertEqual(differ, [], "within rounding, but no longer byte for byte: say so in the PR (%s)" % differ[:5])

    def test_3_committed_baseline_is_the_ledger_build(self):
        paths = [os.path.join(DATA, "fiscal-baseline.csv")] + ([os.path.join(BUILD, "fiscal-baseline.csv")] if BUILD else [])
        for p in paths:
            with open(p) as f:
                self.assertEqual(f.read(), self.led_text, p)

    def test_4_gate_stops_a_moved_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            moved = os.path.join(tmp, "ledger.csv")
            with open(LEDGER, newline="") as f:
                rows = list(csv.DictReader(f))
                cols = list(rows[0].keys())
            r = next(r for r in rows if r["kind"] == "outlay" and r["status"] == "current_law_projection" and r["FY2030"])
            r["FY2030"] = "%.3f" % (float(r["FY2030"]) + 1.0)   # $1 million
            with open(moved, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
            with self.assertRaises(SystemExit) as cm:
                FD.from_ledger(FD.build(CACHE), moved)
            self.assertIn("FY2030 " + r["mod_category"], str(cm.exception))

    def test_5_engine_results_unchanged(self):
        FM = module("zd_fiscal_model", os.path.join(HERE, "fiscal-model.py"))
        with tempfile.TemporaryDirectory() as tmp:
            if BUILD and os.path.exists(os.path.join(BUILD, "ledger.json")):
                ledger_json = os.path.join(BUILD, "ledger.json")
            else:   # the steps run.py's build_engine takes before the baseline
                py = [sys.executable, "-W", "ignore::ResourceWarning"]
                subprocess.run(py + [os.path.join(TOOLS, "transportation", "report.py"), "--json", os.path.join(tmp, "moving-america.json")],
                               cwd=tmp, check=True, stdout=subprocess.DEVNULL)
                subprocess.run(py + [os.path.join(HERE, "ledger-build.py")], cwd=tmp, check=True, stdout=subprocess.DEVNULL)
                ledger_json = os.path.join(tmp, "ledger.json")
            out = {}
            for name, text in (("ledger", self.led_text), ("cbo", self.cbo_text)):
                p = os.path.join(tmp, name + ".csv")
                with open(p, "w") as f:
                    f.write(text)
                M = FM.build(ledger_json, p)
                out[name] = json.loads(json.dumps({k: v for k, v in M.items() if k != "B"}, default=float))
        worst = []

        def walk(a, b, path):
            if isinstance(a, dict):
                self.assertEqual(sorted(map(str, a)), sorted(map(str, b)), path)
                for k in a:
                    walk(a[k], b[k], path + "/" + str(k))
            elif isinstance(a, list):
                self.assertEqual(len(a), len(b), path)
                for i, (x, y) in enumerate(zip(a, b)):
                    walk(x, y, "%s[%d]" % (path, i))
            elif isinstance(a, float) or isinstance(b, float):
                if not (math.isnan(a) and math.isnan(b)) and a != b:
                    worst.append((abs(a - b), path))
            else:
                self.assertEqual(a, b, path)
        walk(out["ledger"], out["cbo"], "")
        big = [w for w in worst if w[0] > ROUNDING]
        self.assertEqual(big, [], "the engine moved by more than rounding: %s" % sorted(big, reverse=True)[:5])


if __name__ == "__main__":
    unittest.main(verbosity=1)
