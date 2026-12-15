"""The education booking (dossiers/agenda/education/6-cost.md part 8) matches the booking script.

Role: protects the education booking (stage I step I-4). Run by run-all.sh after the recovery budget. Standard library
only. Checks that:
- the education fund's idea, title_i and staff paths in models/tools/recovery-budget/assumptions.json equal
  education_booking.py's derivation, and the FY2030-32 teacher and para_mental grants are zero in every year;
- every education ledger row's amount, year shape, perm, post-window path and the EDU-5.05 revenue row in
  models/data/inputs/ equal the derivation;
- IDEA's share path is the booked one (about 14%, 21%, 27% and 28%), held after FY2040, and never falls a year;
- Title I never falls a year (point 6);
- the model (build/recovery-budget.json, when present) books the fund paths as written.
"""
import csv
import importlib.util
import json
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUILD = Path(os.environ.get("BUILD", ROOT / "build"))
INPUTS = ROOT / "models" / "data" / "inputs"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


EB = load("education_booking_test", ROOT / "models" / "bookings" / "education_booking.py")
B = EB.booking()


def rows(name, key="id"):
    return {r[key]: r for r in csv.DictReader(open(INPUTS / name, newline="", encoding="utf-8"))}


class Fund(unittest.TestCase):
    def setUp(self):
        self.A = json.load(open(EB.ASSUMPTIONS))["education_components"]

    def test_paths_are_the_derivation(self):
        for k in ("idea", "title_i", "staff"):
            self.assertEqual(self.A[k]["path_bn"], B["fund"][k], k)
        for k in ("teacher", "para_mental"):
            self.assertEqual(self.A[k]["held_from"], 2030, k)

    def test_shares_and_hold_harmless(self):
        sh = B["shares"]
        for y, want in ((2030, 0.139), (2032, 0.213), (2033, 0.266), (2040, 0.284), (2056, 0.284)):
            self.assertAlmostEqual(sh[y], want, delta=0.001, msg=y)
        for k in ("idea", "title_i"):
            p = [B["fund"][k][str(y)] for y in EB.FUND_YEARS]
            self.assertTrue(all(b >= a - 1e-9 for a, b in zip(p, p[1:])), k)
        self.assertAlmostEqual(B["fund"]["title_i"]["2033"], B["fund"]["title_i"]["2032"], places=6)

    def test_model_books_the_paths(self):
        f = BUILD / "recovery-budget.json"
        if not f.exists():
            self.skipTest("no build/recovery-budget.json")
        comp = json.load(open(f))["education_components"]
        for k in ("idea", "title_i", "staff"):
            for r in comp:
                if r["component"] == k:
                    self.assertAlmostEqual(r["full_fund_outlays_bn"], B["fund"][k][str(r["year"])], places=3)


class Ledger(unittest.TestCase):
    def test_rows_are_the_derivation(self):
        led, yrs, aft = rows("ledger-bills.csv"), rows("fiscal-years.csv"), rows("fiscal-after.csv")
        prof = {r["id"]: r for r in csv.DictReader(open(INPUTS / "fiscal-profiles.csv", newline="", encoding="utf-8"))
                if r["table"] in ("bill", "base revenue")}
        rev = rows("ledger-revenue.csv")
        for rid, (lo, mid, hi) in B["ledger"].items():
            if rid in EB.REVENUE:
                self.assertAlmostEqual(float(rev[rid]["mid"]), -mid, places=6, msg=rid)
            else:
                self.assertAlmostEqual(float(led[rid]["cost_mid"]), mid, places=6, msg=rid)
            for k in range(10):
                self.assertAlmostEqual(float(yrs[rid][f"y{2030 + k}"]), B["years"][rid][k], places=4, msg=(rid, k))
            self.assertAlmostEqual(float(prof[rid]["perm"]), B["perms"][rid], places=6, msg=rid)
            if rid in B["after"]:
                for y, v in zip(EB.AFTER_YEARS, B["after"][rid]):
                    self.assertAlmostEqual(float(aft[rid][f"y{y}"]), v, places=4, msg=(rid, y))

    def test_pell_follows_cbo(self):
        p = EB.pell_shortfall()
        self.assertAlmostEqual(p[2030], 10.321, places=3)
        self.assertAlmostEqual(p[2036], 8.586, places=3)
        self.assertGreater(sum(EB.pell_shortfall(flat=True)[y] for y in EB.W), sum(p[y] for y in EB.W))


if __name__ == "__main__":
    unittest.main(verbosity=1)
