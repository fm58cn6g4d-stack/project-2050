"""The clean power booking (dossiers/clean-power/6-cost.md part 6; review-m4.md) matches the dossier.

Role: protects clean power's booking. Run by run-all.sh after the recovery budget (it reads build/fiscal-model.json);
standard library only, plus the dossier's own path script through clean_power_booking.py. Checks that:
- every shape, perm, after-window amount and ledger amount in models/data/inputs/ equals clean_power_booking.py's
  derivation from dossiers/clean-power/tools/clean_power_path.py and the energy model's results.json;
- the model's paths for the booked rows move the general fund by section 6's change against the booking
  (+$43.0B over FY2030-39 and -$51.6B in FY2040, part 1), plus the offset on the standard's payments, the one
  line section 6 left to the booking (about $38B and $10B);
- memo 1 B's REV-C1 is about $1.20T, CLI-2 stays 80% of it, and the dividend and the fee stay off the general fund;
- the standard's payments are all general-fund receipts (DEC-2026-11-14-02): CLI-3A pays out nothing, and JCT's
  offset applies to them (CXA);
- the transition share is general-fund revenue only from FY2040 (C1T, DEC-2026-11-13-13).
"""
import csv
import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "models" / "tools"   # models/tools: this file moved to models/bookings/ in stage H step H4
BUILD = Path(os.environ.get("BUILD", ROOT / "build"))
INPUTS = ROOT / "models" / "data" / "inputs"
W = range(2030, 2040)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CB = load("clean_power_booking", HERE / "clean_power_booking.py")
rows = lambda name: list(csv.DictReader(open(INPUTS / name, newline="", encoding="utf-8")))  # noqa: E731
CHANGED = ("CX", "CLI-5")                                   # booked rows the booking reshapes
NEW = ("CLI-10", "CLI-5H", "CLI-11", "CLI-3A", "C1T", "C3A", "CXA", "CLI-4R")


class CleanPowerBooking(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = CB.booking()
        cls.model = {r["id"]: r for r in json.load(open(BUILD / "fiscal-model.json"))["rows"]}
        before = {}
        with open(ROOT / "dossiers" / "clean-power" / "tools" / "booked-before.csv") as f:
            for r in csv.DictReader(f):
                before[r["line"]] = {y: float(r["y%d" % y]) for y in range(2030, 2041)}
        cls.before = before

    def gf(self, rid, y):
        return float(self.model[rid]["gf"][str(y)])

    def test_inputs_equal_the_derivation(self):
        years = {r["id"]: [float(r["y%d" % y]) for y in W] for r in rows("fiscal-years.csv")}
        for k, v in self.b["years"].items():
            self.assertEqual(years[k], [float(x) for x in v], k)
        after = {r["id"]: r for r in rows("fiscal-after.csv")}
        for k, v in self.b["after"].items():
            self.assertEqual({y: float(after[k]["y%d" % y] or 0) for y in v}, {y: x + 0.0 for y, x in v.items()}, k)
        prof = {(r["table"], r["id"]): r for r in rows("fiscal-profiles.csv")}
        for k, perm in self.b["perms"].items():
            t = "base revenue" if k in ("CX", "C3A", "CXA", "C1T") else "bill"
            self.assertAlmostEqual(float(prof[(t, k)]["perm"] or 1.0), perm, places=6, msg=k)
        bills = {r["id"]: r for r in rows("ledger-bills.csv")}
        for k, v in self.b["ledger"].items():
            self.assertEqual(tuple(float(bills[k][c]) for c in ("cost_lo", "cost_mid", "cost_hi")), v, k)
            self.assertEqual(bills[k]["channel"], "Carbon fee" if k == "CLI-2" else "General fund", k)
        rev = {r["id"]: r for r in rows("ledger-revenue.csv")}
        for k, v in self.b["revenue"].items():
            self.assertEqual(tuple(float(rev[k][c]) for c in ("lo", "mid", "hi")), v, k)
        for k in ("CX", "C1T", "C3A", "CXA"):
            self.assertEqual((rev[k]["channel"], rev[k]["in_base"]), ("General fund", "yes"), k)
        self.assertEqual((rev["C1"]["channel"], rev["C1"]["in_base"]), ("Carbon fee", "no"))
        adoption = json.load(open(INPUTS / "climate-adoption.json"))
        self.assertEqual(adoption["legacy_gf_tn"]["CLI-5"], self.b["legacy_gf_cli5"])

    def test_memo_1_b(self):
        c1 = self.b["revenue"]["C1"][1]
        self.assertAlmostEqual(c1, 1.1564, places=4)   # 1.2027 before the fee moved to January 2031 (DEC-2026-12-02-05)
        self.assertAlmostEqual(self.b["ledger"]["CLI-2"][1] - 0.8 * c1, 1.5311296000407166 - 0.8 * 1.9, places=4)
        self.assertEqual(self.b["revenue"]["CX"][1], round(-0.244 * (c1 + 0.03 + 0.022), 3))

    def test_the_payments_are_general_fund_receipts(self):
        t = self.b["totals"]
        for y in list(W) + [2040]:
            paid = -self.gf("C3A", y)
            self.assertEqual(self.gf("CLI-3A", y), 0.0, msg=y)                    # CLI-3A pays out nothing
            self.assertAlmostEqual(self.gf("CXA", y), 0.244 * paid, delta=0.05, msg=y)
        self.assertEqual(self.b["ledger"]["CLI-3A"], (0.0, 0.0, 0.0))
        self.assertAlmostEqual(t["acp_kept_window"], self.b["revenue"]["C3A"][1], places=6)   # receipts equal the payments

    def test_the_retrofit_credit_is_the_model_cases_path(self):
        """CLI-4R (memo 8 D, DEC-2026-11-14-01): FY2030-39 equals the central case's path converted to nominal fiscal years."""
        res = json.load(open(ROOT / "models" / "tools" / "energy" / "results.json"))
        run = res["run"]
        prov = res["provisions"]["CLI-4R.01"]
        years = {r["id"]: [float(r["y%d" % y]) for y in W] for r in rows("fiscal-years.csv")}["CLI-4R"]
        self.assertAlmostEqual(sum(years), prov["fy2030_39"], delta=0.0501)             # the model's own window sum, to its $0.1B (1.75 against 1.8 on MOD-energy 0.4.0)
        # the engine's 2025-dollar 45Q times the inflation index, calendar year y as fiscal year y
        for y, v in zip(W, years):
            self.assertAlmostEqual(v, prov["by_year"][str(y)], places=2, msg=y)
        self.assertGreater(prov["by_year"]["2040"], 0.0)
        self.assertAlmostEqual(self.gf("CLI-4R", 2040), prov["by_year"]["2040"], delta=0.01)
        self.assertEqual(run["convention"][:35], "calendar year y booked as fiscal ye")
        # the high end is the ledger's high, the central case its mid
        bills = {r["id"]: r for r in rows("ledger-bills.csv")}["CLI-4R"]
        hi = res["provisions"]["CLI-4R.01-hi"]
        self.assertAlmostEqual(float(bills["cost_hi"]), hi["fy2030_39"] / 1000, delta=0.0006)
        self.assertAlmostEqual(float(bills["cost_mid"]), prov["fy2030_39"] / 1000, delta=0.0006)
        # the ledger books $2.0B (the $2.5B path at the ledger's $0.001T rounding) in the window, and $12B at the high end;
        # $3.0B on the $2.6B path before R07-R17 stage 2 batch 5 (the energy model rerun on the clean-heat step, DEC-2026-12-05-22)
        self.assertEqual(float(bills["cost_mid"]), 0.001)   # 0.002 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 0.003 before R07-R17 stage 2 batch 5
        self.assertEqual(float(bills["cost_mid"]), round(sum(years) / 1000, 3))
        self.assertEqual(float(bills["cost_lo"]), float(bills["cost_mid"]))     # no lower case is modeled
        self.assertEqual(float(bills["cost_hi"]), round(sum(hi["by_year"][str(y)] for y in range(2030, 2040)) / 1000, 3))   # from the years: fy2030_39 is already rounded
        self.assertEqual(float(bills["cost_hi"]), 0.008)   # 0.011 before MOD-energy 0.7.0; 0.009 before MOD-energy 0.5.0; 0.012 before MOD-energy 0.4.0 (BAAJA in every case; option C)

    def test_cli5_general_fund_residual_positive(self):
        """CLI-5's general-fund residual (its booked path, after the transition share's financing) is positive in every
        year FY2030-39, so no year's transition share is left over and the O5 account has nothing to return
        (DEC-2026-12-02-06; the reviewer's nit 2 on #559). If a reshaped window made a year zero or negative, the
        excess-share rule would need a return of the share to the general fund in that year."""
        c5 = next(r for r in rows("fiscal-years.csv") if r["id"] == "CLI-5")
        path = {y: float(c5["y%d" % y]) for y in W}
        self.assertEqual({y: v for y, v in path.items() if v <= 0}, {})
        self.assertGreater(min(path.values()), 10.0)              # lowest FY2031, about $16.5B
        self.assertTrue(all(v > 0 for v in self.b["years"]["CLI-5"]), self.b["years"]["CLI-5"])

    def test_the_guarantee_follows_the_energy_models_closings(self):
        """Memo 11: clean_power_path.py's closings are the energy model's own, and the last-year cost does not last."""
        for d in ("regional", "tools"):
            sys.path.insert(0, str(ROOT / "dossiers" / "clean-power" / d))
        import coal_loan_options
        import clean_power_path as C
        self.assertEqual(coal_loan_options.closings(), (C.CLOSINGS, C.CLOSINGS_2040_UTILITY))   # after an energy model change, copy these over and rebook
        self.assertAlmostEqual(sum(C.PROFILE.values()), sum(C.profile(1).values()), places=6)  # dates move jobs between years, not their number
        g = [self.gf("CLI-11", y) for y in (2039, 2040, 2041, 2042, 2043)]
        self.assertTrue(g[1] > g[0] and g[1] > g[2] > g[3], g)                                 # FY2040-41 carry the last closings
        self.assertLess(g[4] / g[3], 1.06, g)                                                  # then GDP growth from the lower amount

    def test_transition_share_from_fy2040_only(self):
        self.assertEqual([self.gf("C1T", y) for y in W], [0.0] * 10)
        self.assertAlmostEqual(self.gf("C1T", 2040), -33.1, places=6)
        self.assertEqual([self.gf("CLI-5H", y) for y in W], [0.0] * 10)
        self.assertAlmostEqual(self.gf("CLI-5H", 2040), 9.9, places=6)

    def test_model_moves_the_general_fund_by_section_6s_change(self):
        t = self.b["totals"]
        change = {}
        for y in list(W) + [2040]:
            change[y] = (sum(self.gf(k, y) - self.before[k][y] for k in CHANGED) +
                         sum(self.gf(k, y) for k in NEW))
        window = sum(change[y] for y in W)
        self.assertEqual(round(t["change_window"] * 1000, 1), 41.2)      # 41.1 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 41.2 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 43.0 before memo 11 moved the guarantee to the coal closing years
        self.assertEqual(round(t["change_fy2040"], 1), -50.7)               # -50.6 before MOD-energy 0.6.0; -51.6 before memo 11
        # A3 (DEC-2026-12-02-05) adds its own change: CX without FY2030's offset on C1 and CLI-5's lost transition share
        self.assertAlmostEqual(window, 1000 * (t["change_window"] + t["acp_offset_window"] - t["acp_kept_window"] + t["cli4r_ledger_window"] / 1000)
                               + t["a3_change_window"], delta=0.5)
        self.assertAlmostEqual(change[2040], t["change_fy2040"] + t["acp_offset_fy2040"] - t["acp_kept_fy2040"] + t["cli4r_fy2040"], delta=0.5)


if __name__ == "__main__":
    unittest.main()
