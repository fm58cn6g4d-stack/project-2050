#!/usr/bin/env python3
"""test_stances.py: checks for the "existing program stance" row type (stances.py, ledger WS-044).

Role: every row of `program-stances.csv` is well formed and names real things (a program group or account on the
explorer, outcomes in the record, decision IDs in form, plan rows on the ledger); a decided restore that a plan row
books costs what `models/bookings/restorations.py` books, year by year; the eight programs of `DEC-2026-12-11-07` are
listed and decided (`DEC-2026-12-19-01`). Status: R24 analysis aid. Standard library only.

  python3 models/tools/budget/accounts/test_stances.py
"""
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stances as S   # noqa: E402

X = S.data()
R = S.rows()
ROOT = S.ROOT


def _read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Rows(unittest.TestCase):
    def test_fields(self):
        ids = [r["stance_id"] for r in R]
        self.assertEqual(len(ids), len(set(ids)))
        for r in R:
            self.assertTrue(r["stance_id"].startswith("STN-"), r)
            self.assertIn(r["stance"], S.KINDS, r)
            self.assertIn(r["status"], S.STATUSES, r)
            self.assertTrue(r["basis"].strip(), r)
            if r["stance"] in ("restore", "gdp_share"):
                self.assertTrue(r["base_year"] and int(r["base_year"]) in X.I, r)
            if r["stance"] in ("fold_in", "redirect"):
                self.assertTrue(r["into"], r)
            # unstated exactly when the stance waits on Espen
            self.assertEqual(r["stance"] == "unstated", r["status"] == "for_espen", r)

    def test_selectors_are_on_the_explorer(self):
        for r in R:
            kind, sel = S.selector(r)
            if kind == "group":
                self.assertIn(sel, X.groups, r)
            else:
                self.assertIn(sel, X.by_key, r)

    def test_outcomes_exist_and_decisions_are_ids(self):
        # the decision log is not read here: it stays on the fast checks' path (.github/scripts/check_path.py)
        outcomes = _read("charter", "outcomes.md")
        for r in R:
            for o in r["outcome_id"].split(";"):
                self.assertRegex(o, r"^OUT-\d\d$")
                self.assertIn("| %s |" % o, outcomes, r)
            for d in r["decision"].split(";"):
                self.assertRegex(d, r"^DEC-\d{4}-\d\d-\d\d-\d\d$", r)

    def test_plan_rows_are_booked(self):
        bills = _read("models", "data", "inputs", "ledger-bills.csv")
        for r in R:
            if r["plan_row"]:
                self.assertTrue(re.search(r"^%s," % re.escape(r["plan_row"]), bills, re.M), r)

    def test_the_eight_are_decided(self):
        # DEC-2026-12-11-07's eight, answered by Espen in DEC-2026-12-19-01
        eight = {"PRG-FEMA-DRF", "PRG-CORPS-CIVIL-WORKS", "PRG-CDC", "PRG-NIH", "PRG-NSF", "PRG-PUBLIC-MEDIA", "PRG-USF",
                 "PRG-EOIR"}
        listed = {S.selector(r)[1]: r for r in R if r["selector"].startswith("group:")}
        for g in eight:
            self.assertIn(g, listed)
            self.assertEqual(listed[g]["status"], "decided")
            self.assertIn("DEC-2026-12-19-01", listed[g]["decision"])


class Costs(unittest.TestCase):
    def test_restores_match_the_booked_rows(self):
        sys.path.insert(0, os.path.join(ROOT, "models", "bookings"))
        import restorations
        g, _ = restorations.gaps(X)
        for r in R:
            if r["stance"] == "restore" and r["plan_row"]:
                c = S.cost(r, X)
                for y in S.YEARS:
                    self.assertAlmostEqual(c[y], g[r["plan_row"]][y], places=6, msg=(r["stance_id"], y))

    def test_wic_restores_nothing(self):
        wic = next(r for r in R if r["stance_id"] == "STN-WIC")
        self.assertEqual(sum(S.cost(wic, X).values()), 0.0)

    def test_kinds_price_as_documented(self):
        # NIH as it stood before DEC-2026-12-19-01, an unstated row
        r = dict(next(r for r in R if r["stance_id"] == "STN-NIH"), stance="unstated", base_year="", status="for_espen")
        self.assertIsNone(S.cost(r, X))
        self.assertEqual(set(S.cost(r, X, "keep").values()), {0.0})
        restore = S.cost(r, X, "restore", 2024)
        self.assertTrue(all(v >= 0 for v in restore.values()))
        share = S.cost(r, X, "gdp_share", 2024)
        ba = X.series([S.selector(r)], "ba")
        self.assertAlmostEqual(share[2024 + 6] * 1000 + ba[X.I[2030]], ba[X.I[2024]] / X.gdp[X.I[2024]] * X.gdp[X.I[2030]])

    def test_table_renders(self):
        t = S.table(X, options=True)
        unstated = sum(r["stance"] == "unstated" for r in R)
        self.assertEqual(t.count("option: restore 2024"), unstated)
        self.assertEqual(t.count("option: gdp_share 2024"), unstated)
        self.assertEqual(S.table(X, options=True, measure="out").count("option: keep"), unstated)

    def test_outlays_are_a_comparison_on_the_same_rule(self):
        # #716's note: on budget authority restoring CDC to FY2024 costs nothing; on outlays it does, because CDC's
        # outlays fall as earlier supplementals finish spending out. Decided restores keep pricing on budget authority.
        cdc = next(r for r in R if r["stance_id"] == "STN-CDC")
        self.assertEqual(sum(S.cost(cdc, X, "restore", 2024).values()), 0.0)
        self.assertGreater(sum(S.cost(cdc, X, "restore", 2024, "out").values()), 0.0)
        out = X.series([S.selector(cdc)], "out")
        c = S.cost(cdc, X, "restore", 2024, "out")
        for y in S.YEARS:
            self.assertAlmostEqual(c[y], max(X.real(out, 2024) * X.defl[X.I[y]] - out[X.I[y]], 0.0) / 1000, places=9)
        with self.assertRaises(ValueError):
            S.cost(cdc, X, "restore", 2024, "obligations")

    def test_estimates_are_goal_costs_quick_estimate(self):
        sys.path.insert(0, os.path.join(ROOT, "models", "tools"))
        import goal_cost as G
        import csv
        rules = list(csv.DictReader(open(os.path.join(ROOT, G.RULES), encoding="utf-8")))
        # every row as unstated, as the stage I sheet priced them before DEC-2026-12-19-01
        rs = [dict(r, stance="unstated", base_year="", into="", status="for_espen") for r in R]
        est = S.estimates(X, rs=rs)
        self.assertEqual(len(est), len(S.OPTIONS) * len(rs))
        for sid, opt, share, p56, p40, spec in est:
            r = next(r for r in rs if r["stance_id"] == sid)
            self.assertAlmostEqual(share, S.gdp_share_avg(S.cost(r, X, opt, 2024), X), places=12)
            if opt == "keep":
                self.assertIsNone(spec)
            if spec:
                self.assertEqual((p56, p40), G.estimate([spec], rules)[:2])
                self.assertGreater(p56, 0.0)
        # one pinned share, so a change to the averaging shows: NIH's restore, FY2030-36 average, % of GDP
        nih = next(e for e in est if e[0] == "STN-NIH" and e[1] == "restore")
        self.assertAlmostEqual(nih[2], 0.0089, places=4)
        self.assertEqual(nih[5], "yearly:2030:0.0089")


if __name__ == "__main__":
    unittest.main()
