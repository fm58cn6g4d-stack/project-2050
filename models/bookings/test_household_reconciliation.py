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
        loose = {'Social Security: SS-1 and the high-base package (taxes)',   # HX-SS and the solve's other parts
                 # the B3 guard is booked by fiscal year (FY2035-39 pay tax years 2034-38) and counted in D3 by tax
                 # year (2034-39), so D3 runs a year ahead of the booked line (about 1.21; b3_guard_booking.py)
                 "INC-1's upper tier, the B3 guard (INC-1U)"}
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
        self.assertEqual(round(D["pub"]["Q4"]), 4423)   # 4413 before MOD-energy 0.8.0 (line workers limit the grid; apprentices start in FY2029); 4375 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 4406 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 4408 before the worker guarantee moved to the coal closing years (memo 11); 4433 before MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees); 4265 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; CES 0.167 to 0.015, CLI-1 +$128B, PH-3 -0.0141 to -0.0062); 4273 before the energy model's two fixes (MOD-energy 0.3.0: CES, the standard's payments, 0.157 to 0.167); 4269 before the December 22 climate answers (climate_r1_booking.py: CLI5H1 and CLI1HC in Q-G, CLI11 with its 2029 cohort); 4324 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02: the surtax's quarter point and the heirs' share in D3); 4310 before transportation memo 7 A (each fuel step on January 1, DEC-2026-12-17-03: MR1 and MR2 smaller); 4224 before the education booking (stage I step I-4: the education fund's larger benefits, EDUB); 4470 before R07-R17 stage 2 batches 5-10 merged into #658 (the decided items, P4's top-end measures and trims, the B3 guard as option B; on the stack, before main's VATP rows: 3962 after batch 10, 3670 before it, 4044 before batches 7-9, 4175 before batch 6, 4208 before batch 5); 4371 before batch 4 (the states keep 10%: less state relief returned, DEC-2026-12-04-09); 4546 before the child care and long-term care delays (batch 3b: care reaches households later); 4284 before S20's indexed benefits went on their recipients' keys (batch 3's follow-up, Codex on #649); 4397 before the audit's C7 (R07-R17 stage 2 batch 3: the child benefit at the outside score); 4089 before M1 A (DEC-2026-12-05-15: less corporate tax on households); 4064 before A3 (DEC-2026-12-02-05); 4066 before the minimum wage's fixes (Codex on #554)

    def test_note_is_current(self):
        self.assertEqual(R.OUT.read_text(), R.markdown(D))


if __name__ == '__main__':
    unittest.main()
