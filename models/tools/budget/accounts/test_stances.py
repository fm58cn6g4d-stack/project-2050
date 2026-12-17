#!/usr/bin/env python3
"""test_stances.py: checks for the "existing program stance" row type (stances.py, ledger WS-044).

Role: every row of `program-stances.csv` is well formed and names real things (a program group or account on the
explorer, outcomes in the record, decision IDs in form, plan rows on the ledger); a decided restore that a plan row
books costs what `models/bookings/restorations.py` books, year by year; the eight programs of `DEC-2026-12-11-07` are
listed and unstated until Espen answers. Status: R24 analysis aid. Standard library only.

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

    def test_the_eight_wait_on_espen(self):
        eight = {"PRG-FEMA-DRF", "PRG-CORPS-CIVIL-WORKS", "PRG-CDC", "PRG-NIH", "PRG-NSF", "PRG-PUBLIC-MEDIA", "PRG-USF",
                 "PRG-EOIR"}
        listed = {S.selector(r)[1]: r for r in R if r["selector"].startswith("group:")}
        for g in eight:
            self.assertIn(g, listed)
            self.assertEqual(listed[g]["stance"], "unstated")
            self.assertIn("DEC-2026-12-11-07", listed[g]["decision"])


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
        r = next(r for r in R if r["stance_id"] == "STN-NIH")
        self.assertIsNone(S.cost(r, X))
        self.assertEqual(set(S.cost(r, X, "keep").values()), {0.0})
        restore = S.cost(r, X, "restore", 2024)
        self.assertTrue(all(v >= 0 for v in restore.values()))
        share = S.cost(r, X, "gdp_share", 2024)
        ba = X.series([S.selector(r)], "ba")
        self.assertAlmostEqual(share[2024 + 6] * 1000 + ba[X.I[2030]], ba[X.I[2024]] / X.gdp[X.I[2024]] * X.gdp[X.I[2030]])

    def test_table_renders(self):
        t = S.table(X, options=True)
        self.assertEqual(t.count("option: restore 2024"), sum(r["stance"] == "unstated" for r in R))


if __name__ == "__main__":
    unittest.main()
