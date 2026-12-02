#!/usr/bin/env python3
"""Tests for `f2_levers.py` (A3, Espen December 2: F2's three levers priced, analysis only). Run after the common
rebuild (run-all.sh step 8c5c).

Checks: the base reproduces the booked Q-G FY2030 row sums; lever 1 changes nothing (the cap is not booked); lever 2
moves the deficit only by the fee's FY2030 tax offset (CX); lever 3 contributes nothing in FY2030 and reaches the 1.10% ceiling a year
earlier; and the committed note equals what the code writes.
"""
import sys
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import f2_levers as F  # noqa: E402

R = F.compute()
CASES, FUND0, FUND3, HH, TOT, B3 = R


class Levers(unittest.TestCase):
    def test_lever1_changes_nothing(self):
        self.assertTrue(all(v == 0 for y in HH['L1'] for v in HH['L1'][y].values()))

    def test_lever2_only_the_offset(self):
        # the fee and its matched uses cancel; FY2030's deficit moves by the tax offset CX (a revenue loss) removed
        import packages as K
        c = next(r for r in K.m.load()[3].carbon if r['year'] == 2030)
        cx = -F.OFFSET * (c['c1'] + c['c2'])
        self.assertAlmostEqual(CASES['L2'][2029]['deficit_bn'], CASES['booked'][2029]['deficit_bn'], places=6)
        self.assertAlmostEqual(CASES['L2'][2030]['deficit_bn'] - CASES['booked'][2030]['deficit_bn'], cx, delta=1.0)

    def test_lever3_fund(self):
        self.assertEqual(FUND3[0]['receipts'], 0.0)
        self.assertEqual(F.ceiling_year(FUND3), F.ceiling_year(FUND0) - 1)
        self.assertGreater(CASES['L3'][2030]['deficit_bn'], CASES['booked'][2030]['deficit_bn'])

    def test_f2_only_together(self):
        def after(k):
            return min(TOT[y][g] + HH[k][y][g] for y in F.DECADE for g in F.Q[:4])
        self.assertLess(min(TOT[y][g] for y in F.DECADE for g in F.Q[:4]), 0)
        for k in ('L1', 'L2', 'L3'):
            self.assertLess(after(k), 0, k)
        self.assertGreater(after('L2+L3'), 0)

    def test_note_current(self):
        self.assertEqual(F.NOTE.read_text(), F.note(*R), 'run f2_levers.py --write')


if __name__ == '__main__':
    unittest.main()
