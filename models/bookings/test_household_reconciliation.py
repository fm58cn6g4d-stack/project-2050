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
        # since the E standard (DEC-2026-12-01-09) the rows that used to correct the loose groups are D3 rows in them
        loose = {'Social Security: SS-1 and the high-base package (taxes)'}   # HX-SS and the solve's other parts
        for g in D['groups']:
            if g['booked'] is None or not g['booked'] or g['name'] in loose:
                continue
            self.assertAlmostEqual(g['d3'] / g['booked'], 1.0, delta=0.05, msg=g['name'])

    def test_e_rows_are_the_booked_amounts(self):
        a = {x['id']: x for x in D['added']}
        g = {x['name']: x for x in D['groups']}
        self.assertTrue(all(x['in_d3'] for x in D['added']))
        for name in ('Paid leave contributions (FAM-3)', 'Paid leave benefits (FAM-3)'):
            self.assertAlmostEqual(g[name]['d3'], g[name]['booked'], delta=0.6)    # rows written to 4 decimals of $T
        self.assertAlmostEqual(g['IRS enforcement (G8)']['d3'], g['IRS enforcement (G8)']['booked'], delta=1.0)
        for x in D['added']:                                     # each Q-G row is the booked amount
            side, amt, parts, _ = D['rows'][x['id']]
            self.assertAlmostEqual(amt * 1000, x['dec'], delta=0.06, msg=x['id'])
        self.assertGreater(a['SSF']['dec'], 0)
        self.assertLess(a['SSF']['dec'], g['Social Security: SS-1 and the high-base package (taxes)']['booked']
                        - g['Social Security: SS-1 and the high-base package (taxes)']['d3'] + a['SSF']['dec'])

    def test_reconciled_d3(self):
        for g in R.FIFTHS:
            self.assertAlmostEqual(D['delta'][g], 0.0, places=6)       # nothing added outside D3 any more
            self.assertAlmostEqual(sum(v[g] for v in D['per_row'].values()), D['e_rows'][g], places=6)
        self.assertEqual(set(D['mw']), {'MW', 'MWc'})
        self.assertGreater(D['mw']['MW']['Q1'], 0)
        # results.md section 5, Q-G, measured keys: 4701 before the December 1 rows (4645 before R22's tier-3 booking)
        self.assertEqual(round(D["pub"]["Q4"]), 3670)   # 4044 before batches 7-9 (P4's trims: fewer benefits, AI-4 and NSC-10 held, the providers' prices); 4175 before batch 6 (P4's top-end measures: the surtax from FY2037 and its third point); 4208 before batch 5 (the other decided items: paid leave staged, care and housing later); 4109 before batch 4 (the states keep 10%: less state relief returned, DEC-2026-12-04-09); 4284 before the child care and long-term care delays (batch 3b: care reaches households later); 4397 before the audit's C7 (R07-R17 stage 2 batch 3: the child benefit at the outside score); 4089 before M1 A (DEC-2026-12-05-15: less corporate tax on households); 4064 before A3 (DEC-2026-12-02-05); 4066 before the minimum wage's fixes (Codex on #554)

    def test_note_is_current(self):
        self.assertEqual(R.OUT.read_text(), R.markdown(D))


if __name__ == '__main__':
    unittest.main()
