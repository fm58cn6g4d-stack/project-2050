#!/usr/bin/env python3
"""test_insights.py: checks for insights.py and the account-trajectory insights note (R24).

Role: the note's generated blocks are what insights.py computes from the committed ledger; the footprints name
real accounts; the category table reproduces the adopted baseline. Status: R24 analysis aid. Standard library only.

  python3 models/tools/budget/accounts/test_insights.py
"""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import insights as INS   # noqa: E402

X = INS.Data()


class Insights(unittest.TestCase):
    def test_note_blocks_are_current(self):
        with open(INS.NOTE) as f:
            text = f.read()
        self.assertEqual(INS.apply(text, INS.render_all(X)), text, "run insights.py --write")

    def test_every_block_is_in_the_note(self):
        with open(INS.NOTE) as f:
            text = f.read()
        for k in INS.BLOCKS:
            self.assertIn("<!-- insights:%s:start -->" % k, text)

    def test_footprint_members_exist(self):
        for oid, _, _ in INS.FOOTPRINTS:
            self.assertTrue(X.members(("group", "PRG-FOOTPRINT-" + oid)), oid)
            self.assertEqual(X.groups["PRG-FOOTPRINT-" + oid]["outcomes"], oid)
        for _, gid in INS.NO_ROW:
            self.assertTrue(X.members(("group", gid)), gid)

    def test_accounts_add_to_the_baseline_in_projection_years(self):
        # The explorer's account rows (bridges left out) equal the baseline's outlays FY2027-2036.
        for y in range(2027, 2037):
            tot = sum(a[8][X.I[y]] or 0 for a in X.accounts)
            self.assertAlmostEqual(tot / 1000.0, X.base[y]["out_total"], delta=2.0)

    def test_real_and_gdp_conversions_match_the_data_layer(self):
        s = X.series([("acct", "012-3505:mandatory")], "out")
        self.assertAlmostEqual(X.real(s, 2026), s[X.I[2026]], places=6)   # FY2026 dollars
        self.assertAlmostEqual(X.pct(s, 2024), 100 * s[X.I[2024]] / (X.base[2024]["gdp"] * 1000), delta=0.001)

    def test_new_money_outlays_do_not_exceed_new_authority(self):
        # Homeland Security's FY2025 new mandatory money: projected outlays of it cannot exceed the new authority.
        ba = out = 0.0
        for a, added, outs in INS.new_money_2025(X):
            if a[2].startswith("Department of Homeland"):
                ba += added
                out += sum(outs[X.I[y]] for y in range(2026, 2036))
        self.assertGreater(ba, 0)
        self.assertLessEqual(out, ba * 1.001)

    def test_new_money_is_positive_funding(self):
        for a, added, _ in INS.new_money_2025(X):
            if "Reconciliation" not in a[1]:
                self.assertGreater(added, 0, a[0])
                self.assertGreaterEqual(a[9][X.I[2025]] or 0, 500, a[0])


if __name__ == "__main__":
    unittest.main()
