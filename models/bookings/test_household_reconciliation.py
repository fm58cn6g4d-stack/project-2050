#!/usr/bin/env python3
"""Tests for `household_reconciliation.py` (strategic review R04). Run after the common rebuild (run-all.sh step 8c5a).

Checks: every line of the booked case's audit (and every matched receipt) is in exactly one class; the D3 groups that
should match their booked lines do (within 5%); the added rows reconcile to their booked lines; the reconciled D3
equals the published one plus the added rows; and the committed note equals what the code writes.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import household_reconciliation as R  # noqa: E402

D = R.build()


class Reconciliation(unittest.TestCase):
    def test_every_line_classed(self):
        missing = [ln for ln, c in D['cls'].items() if c is None]
        self.assertEqual(missing, [])
        self.assertTrue(set(R.MATCHED) <= set(D['cls']))

    def test_matching_groups(self):
        loose = {'IRS enforcement (G8)', 'Social Security: SS-1 and the high-base package (taxes)',
                 'Paid leave contributions (FAM-3)', 'Paid leave benefits (FAM-3)',
                 'Clean-energy credits, household share (30% of CLI-1)'}   # corrected by added rows
        for g in D['groups']:
            if g['booked'] is None or not g['booked'] or g['name'] in loose:
                continue
            self.assertAlmostEqual(g['d3'] / g['booked'], 1.0, delta=0.05, msg=g['name'])

    def test_added_rows_close_the_loose_groups(self):
        a = {x['id']: x for x in D['added']}
        g = {x['name']: x for x in D['groups']}
        self.assertAlmostEqual(g['Paid leave contributions (FAM-3)']['d3'] + a['LVc']['dec'],
                               g['Paid leave contributions (FAM-3)']['booked'], places=6)
        self.assertAlmostEqual(g['Paid leave benefits (FAM-3)']['d3'] + a['LVb']['dec'],
                               g['Paid leave benefits (FAM-3)']['booked'], places=6)
        self.assertAlmostEqual(g['IRS enforcement (G8)']['d3'] + a['IRSa']['dec'], g['IRS enforcement (G8)']['booked'],
                               places=2)
        self.assertGreater(a['SSF']['dec'], 0)
        self.assertLess(a['SSF']['dec'], g['Social Security: SS-1 and the high-base package (taxes)']['booked']
                        - g['Social Security: SS-1 and the high-base package (taxes)']['d3'])

    def test_reconciled_d3(self):
        for g in R.FIFTHS:
            self.assertAlmostEqual(sum(v[g] for v in D['per_row'].values()), D['delta'][g], places=6)
        self.assertEqual(round(D['pub']['Q4']), 4701)            # results.md section 5, Q-G, measured keys (4645 before R22's tier-3 booking)

    def test_note_is_current(self):
        self.assertEqual(R.OUT.read_text(), R.markdown(D))


if __name__ == '__main__':
    unittest.main()
