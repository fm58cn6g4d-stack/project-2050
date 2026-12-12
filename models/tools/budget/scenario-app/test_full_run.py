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


class Fixes(unittest.TestCase):
    """Codex and the reviewer on #697: a split base keeps its parts' channels; a threshold between stored points runs at
    its value; a store document id cannot name a folder outside the run folder."""

    def test_a_document_id_stays_inside_the_run_folder(self):
        out = os.path.join(ROOT, "build", "full-run")
        for n, i in enumerate(["../../models/data/x", "/tmp/x", "..", "", "a/b\\c", "ok-id_1", None]):
            p = FR.run_dir(out, n, i)
            self.assertEqual(os.path.dirname(p), os.path.abspath(out), i)
            self.assertNotIn("..", os.path.basename(p))
        self.assertTrue(FR.run_dir(out, 5, "ok-id_1").endswith("005-ok-id_1"))

    def test_a_split_base_keeps_its_parts_channels(self):
        code = ("import sys, json; sys.path.insert(0, %r); import household_distribution as HD; "
                "r = HD.scenario_rows({'S': {'side': 'benefit', 'base': 'tax:corp', 'rec': True, 'parts': [['wages', -0.25], ['capital', -0.75]], "
                "'fracs': [['wages', 0.25], ['capital', 0.75]], 'path': {'2030': -100.0}, 'y2040': -10.0}, "
                "'G': {'side': 'benefit', 'base': 'G1', 'rec': True, 'parts': [['wages', -0.25], ['capital', -0.75]], "
                "'fracs': [['wages', 0.25], ['capital', 0.75]], 'path': {'2030': -100.0}, 'y2040': -10.0}}); "
                "print(json.dumps({k: [v['channel'], v['y2040'], v['path'][2030]] for k, v in r.items()}))") % FR.BOOKINGS
        r = subprocess.run([sys.executable, "-W", "ignore", "-c", code], capture_output=True, text=True, cwd=ROOT, timeout=600)
        self.assertEqual(r.returncode, 0, r.stderr)
        o = json.loads(r.stdout.strip().splitlines()[-1])
        for b in ("S", "G"):
            self.assertEqual(o[b + "|wages"], ["earnings", -2.5, -25.0])
            self.assertEqual(o[b + "|capital"], ["capital", -7.5, -75.0])   # capital income: not in A2
        code2 = ("import sys, json; sys.path.insert(0, %r); import household_distribution as HD; "
                 "mk = lambda b, k: {'side': 'benefit', 'base': b, 'rec': True, 'parts': [[k, -1.0]], 'fracs': [[k, 1.0]], 'path': {'2030': -1.0}, 'y2040': -1.0}; "
                 "r = HD.scenario_rows({'C': mk('tax:customs', 'consumption'), 'H': mk('tax:exc_highway', 'gasoline'), 'P': mk('tax:pay_ss', 'wages_cap')}); "
                 "print(json.dumps({k: v['channel'] for k, v in r.items()}))") % FR.BOOKINGS
        r = subprocess.run([sys.executable, "-W", "ignore", "-c", code2], capture_output=True, text=True, cwd=ROOT, timeout=600)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout.strip().splitlines()[-1]), {"C": "prices", "H": "prices", "P": "taxes"})   # indirect taxes: not in A2

    def test_a_threshold_between_stored_points_runs_at_its_value(self):
        A = FR._app()
        _, data = A.render()
        recs = FR.node(A, data, "console.log(JSON.stringify([Core.makeLever('SURTAX',{line_single:190000}), Core.makeLever('SURTAX',{line_single:200000})]));")
        sc, notes = FR.exact_thresholds(A, data, {"records": [recs[0]]})
        same, notes2 = FR.exact_thresholds(A, data, {"records": [recs[1]]})
        self.assertEqual(notes2, [])                               # a stored point needs no new run
        self.assertEqual(same["records"], [recs[1]])
        self.assertEqual(len(notes), 1)
        self.assertIn("190,000", notes[0])
        rv = lambda r: sum(sum(q["d"]) for q in r["revparts"])   # noqa: E731
        a, b, page = rv(sc["records"][0]), rv(recs[1]), rv(recs[0])
        self.assertEqual(page, b)                                  # the page priced $190,000 at the $200,000 run
        self.assertLess(abs(a), abs(b))                            # the exact run loses less at the lower line
        self.assertGreater(abs(a), 0)


if __name__ == "__main__":
    unittest.main()
