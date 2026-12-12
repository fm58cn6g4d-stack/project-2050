#!/usr/bin/env python3
"""test_full_run.py: "Ask for a full run" end to end (scenario app round 3, step 7).

Role: runs `full_run.py` on two scenarios as the app's store would list them: one with no edits, which must give the
booked plan's goals exactly (models/data/goals.csv: debt in FY2040 and FY2056, B3, F2, A2), and one that raises INC-1's
upper tier (the B3 guard), which must lower B3, leave no fewer workers ahead (A2), cost debt and leave the
unflagged scenario alone. Status: current.
Needs the common rebuild's build/ (the household notes' inputs) and Node.js; run-all.sh runs it after the household notes.

    python3 models/tools/budget/scenario-app/test_full_run.py
"""
import csv, json, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import full_run as FR   # noqa: E402

ROOT = FR.ROOT


class FullRun(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        A = FR._app()
        _, data = A.render()
        recs = FR.node(A, data, "console.log(JSON.stringify([Core.makeLever('INC1-UPPER',{rate:7})]));")
        req = lambda k: dict(Core_req, key=k)   # noqa: E731
        Core_req = {"status": "requested", "requested_at": "2026-12-12T00:00:00Z"}
        docs = [{"id": "none", "data": {"name": "No edits", "records": [], "whatifs": [], "inputs_sha256": data["meta"]["inputs_sha256"], "full_run": req("k0")}},
                {"id": "guard", "data": {"name": "B3 guard at 7%", "records": recs, "whatifs": [], "inputs_sha256": data["meta"]["inputs_sha256"], "full_run": req("k1")}},
                {"id": "idle", "data": {"name": "Not asked", "records": recs, "whatifs": []}}]
        cls.tmp = tempfile.mkdtemp(dir=os.path.join(ROOT, "build")) if os.path.isdir(os.path.join(ROOT, "build")) else tempfile.mkdtemp(dir=ROOT)
        path = os.path.join(cls.tmp, "requests.json")
        with open(path, "w") as f:
            json.dump(docs, f)
        r = subprocess.run([sys.executable, "-W", "ignore", os.path.join(HERE, "full_run.py"), path, "--out", cls.tmp],
                           capture_output=True, text=True, cwd=ROOT, timeout=3600)
        if r.returncode:
            raise AssertionError(r.stderr)
        with open(os.path.join(cls.tmp, "updates.json")) as f:
            cls.u = json.load(f)
        with open(os.path.join(ROOT, "models", "data", "goals.csv"), newline="") as f:
            cls.g = {r["goal"]: float(r["value"]) for r in csv.DictReader(f)}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_only_the_flagged_scenarios_run(self):
        self.assertEqual(sorted(self.u), ["guard", "none"])
        for k in ("none", "guard"):
            fr = self.u[k]["full_run"]
            self.assertEqual(fr["status"], "done", fr.get("error"))
            self.assertEqual(fr["key"], {"none": "k0", "guard": "k1"}[k])   # the request's key comes back with the result
            self.assertRegex(fr["run_date"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertIn("leaves out noncash items", fr["a2_note"])

    def test_no_edits_is_the_booked_plan(self):
        fr = self.u["none"]["full_run"]
        b, h = fr["budget"], fr["household"]
        self.assertAlmostEqual(b["debt_2056"], self.g["debt_fy2056"], places=2)
        self.assertAlmostEqual(b["debt_2040"], self.g["debt_fy2040"], places=2)
        self.assertEqual((b["change_2056"], b["change_2040"]), (0.0, 0.0))
        self.assertEqual((h["b3"], h["f2"], h["rows_added"]), (self.g["b3"], round(self.g["f2"]), 0))
        self.assertEqual((fr["a2"], h["a2_model"]), (self.g["a2"], self.g["a2"]))   # the booked A2 exactly

    def test_a_richer_b3_guard_lowers_b3_and_costs_debt(self):
        b, h = self.u["guard"]["full_run"]["budget"], self.u["guard"]["full_run"]["household"]
        self.assertGreater(b["change_2056"], 0)
        self.assertLess(h["b3"], self.g["b3"])
        self.assertGreaterEqual(h["f2"], round(self.g["f2"]))
        self.assertGreaterEqual(h["a2"], self.g["a2"])   # a richer credit for childless workers: no fewer ahead
        self.assertEqual(h["rows_added"], 1)
        self.assertEqual(h["not_in_household_run"], [])


if __name__ == "__main__":
    unittest.main()
