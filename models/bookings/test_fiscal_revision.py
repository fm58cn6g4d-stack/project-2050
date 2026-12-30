#!/usr/bin/env python3
"""Tests for `fiscal_revision.py` (stage G step 9: G23's debt goals and G24's financing mixes). Run after the common
rebuild (run-all.sh step 8c4).

Checks: the base carries CLI-1's correction once (and PH-3); goal A holds FY2039's level, which G19 B's FY2037-39
steps put below step 8b's 116.9%; each solved share meets its goal and a slightly smaller one doesn't; each mix's plug
closes its goal; the VAT's rebate is what the header says; the take-home base reproduces the booked 69.0%; and the
committed note equals what the code writes.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'models/tools'))
import fiscal_revision as R   # noqa: E402
import fiscal_path as FP      # noqa: E402

D = R.build()


class Revision(unittest.TestCase):
    def test_base(self):
        B = D['B']
        self.assertLess(D['base_sim'][2056]['debt_gdp'], B['booked'].rows[2056]['debt_gdp'])
        self.assertAlmostEqual(sum(B['ph3'].values()), 40.83, delta=0.1)   # 33.96 before MOD-energy 0.8.0 (line workers limit the grid; apprentices start in FY2029); 28.80 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 18.95 before MOD-energy 0.6.0 (solar is charged for the batteries built with it): FY2037's credits are lower and FY2038-39's higher, so a hold at FY2037's level saves more; 20.8 before MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees); 47.1 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; BAAJA's added credits peak by FY2037, so PH-3's hold at FY2037's level saves less); 47.2 before the model sync of December 2 (the climate export rerun with the fee from 2031); CLI-1 alone (fiscal_frontier matched CLI-10 etc. before step 9)

    def test_goal_a_level(self):
        s = D['G']['A']['sim']
        # 116.9 before R22's tier-3 booking (DEC-2026-12-01-01 to -04); 117.3 with the December 1 household goals' bookings
        # (S18 and S19, leave by calendar year: DEC-2026-12-01-07, -08, -12); 117.52 with the queued bookings' FY2024
        # restorations (DEC-2026-12-01-18); 119.28 with M1 A (DEC-2026-12-05-15: G1 and G5 at JCT's scores)
        self.assertLess(s[2039]['debt_gdp'], 119.3)
        for y in range(2041, 2057):
            self.assertLessEqual(s[y]['debt_gdp'], s[2040]['debt_gdp'] + 1e-6)

    def test_shares_minimal(self):
        bk, ph3 = D['bk'], D['B']['ph3']
        for gid in ('B', 'C', 'D'):
            g = D['G'][gid]
            ok = lambda s: R.met(g['goal'], FP.simulate(bk, R.add(ph3, FP.shape(bk, s, g['start']))))
            self.assertTrue(ok(g['share']))
            self.assertFalse(ok(g['share'] - 0.01))

    def test_plugs_close(self):
        for (gid, mid), mx in D['M'].items():
            if mx is not None:
                self.assertTrue(R.met(D['G'][gid]['goal'], mx['sim']), (gid, mid))

    def test_rebate(self):
        net, reb = R.vat_point(D['bk'], 2040)
        # G30 (DEC-2026-11-26-04): $150 a point for every adult, phased out over $60-80K / $120-160K of AGI
        self.assertEqual(R.REBATE_LIMIT, {'single': (60_000, 20_000), 'joint': (120_000, 40_000)})
        kept = R.rebate_kept()['all']
        self.assertTrue(0.55 < kept < 0.65, kept)   # memo G30: 61% of the cost kept
        self.assertAlmostEqual(reb, 150 * kept * R.adults(2040) / 1000, places=6)
        self.assertAlmostEqual(net + reb, R.K.VAT_POINT_2040, places=6)
        self.assertEqual(R.rebate_factor(60_000, 'single'), 1.0)
        self.assertEqual(R.rebate_factor(70_000, 'single'), 0.5)
        self.assertEqual(R.rebate_factor(160_000, 'joint'), 0.0)

    def test_booking(self):
        # The saved donut-only solve was 2.81%; reconciling the missing adopted
        # off-budget cash effects raises it to 2.97%, and R22's passage-effective health relief (HLT-1E,
        # DEC-2026-11-30-01) to 3.19%, and R22's tier-3 booking (DEC-2026-12-01-01 to -04) to 3.29%, and the December 1
        # household goals' bookings (S18, S19 and leave by calendar year) to 3.98%, and A3 (DEC-2026-12-02-05) to
        # 4.00%, and the queued bookings' FY2024 restorations (DEC-2026-12-01-18) to 4.15%, and M1 A (DEC-2026-12-05-15:
        # G1 and G5 at JCT's scores) to 6.00%, and the audit's C3, C4, C5 and C7 (R07-R17 stage 2 batch 3) to 4.76% (the
        # plug is priced without its own price step: S20 and S21 are on the booked 2.88%), and the child care and long-term
        # care delays (batch 3b, DEC-2026-12-04-15, -16, -50) to 4.37%, and the restorations' re-estimates (RF-493, RF-496)
        # to 4.39%, and the states' payment at 90% with the holdout states' gap (batch 4, DEC-2026-12-04-09, -12) to 5.91%, and the other
        # decided items (batch 5) to 6.04%, and G11's band and tier (batch 6, S24, which stays in the plan without G24 B;
        # the surtax's earlier start and third point leave with G24 B's sources) to 5.11%, and P4's trims (batches 7-9, DEC-2026-12-06-02) to 0.01%, the search's floor: the booked path meets 110% without a plug (5.11 before them), and the education booking (stage I step I-4) to 0.21% (0.41% on its first-dollar draft), and EDU-10.03's fixed amount (DEC-2026-12-17-01) to 0.20%, and the fuel-tax steps on January 1 (DEC-2026-12-17-03) to 0.21%, and the HS3-G6 joint re-estimate (DEC-2026-12-17-04) to 0.48%, and G6's option D with the estate step (DEC-2026-12-18-01, -02; the surtax's quarter point leaves with G24 B's sources here) to 0.95% (0.93% before the stack cap netted the added quarter point), and #730's review fixes to D's pricing (DEC-2026-12-18-01: the deferral's rising share after FY2040, the portable home cap, the $1M band on the phased-out exemption) to 0.93%, and the estate step's deduction on the gains tax paid (DEC-2026-12-18-02) back to 0.95%, and GX and C35 on their own annual paths to 0.99%, and the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03) to 1.12%.
        # Information only:
        # preserve the decided 2.88% VAT and the unchanged
        # 110% debt goal, reporting its miss.
        bk, pp = D['bk'], D['pp']
        self.assertEqual(R.plug_rate(bk, D['B']['ph3'], D['G']['B']['goal'], R.BOOKED_MIX, 'VAT', R.VAT_START, pp), 1.83)   # 1.81 before MOD-energy 0.8.0 (line workers limit the grid; apprentices start in FY2029); 1.74 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 1.79 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 1.82 before MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees); 1.22 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales); 1.21 before the farm bill's SNAP cost-share delay (ADJ-S1, ADJ-S2); 1.22 before MOD-energy 0.3.0; 1.20 before the December 22 climate answers (climate_r1_booking.py); 1.19 before the consultation staff (DEC-2026-12-21-04); 1.12 before the Corps' expansion, option C (DEC-2026-12-20-02)
        self.assertEqual(R.VAT_RATE, 2.88)
        b = R.booking()
        mix = D['M'][('B', '2')]
        self.assertGreater(mix['rate'], 0)   # above the booked 2.88% (R.VAT_RATE) until P4's trims (R07-R17 stage 2 batches 7-9) met the goal without it
        for y in R.YEARS:
            # the VAT is linear in its rate: the booked net VAT is the solved mix's plug scaled to the booked rate
            self.assertAlmostEqual(b['VAT'][y] - b['VATR'][y], mix['plug'][y] * R.VAT_RATE / mix['rate'], places=6)
            for k in R.BOOKED_MIX:
                if k == 'SUR':
                    # R07-R17 stage 2 batch 6 (DEC-2026-12-06-01): the booked surtax starts in FY2037, not the mix's
                    # FY2040, at the same level, and its third point (SUR3) is half of it
                    self.assertAlmostEqual(b[k][y], mix['fixed'][k][y] if y >= 2040 else (
                        R.path(bk, R.SOURCES['SUR'][1], R.SUR_START, 1)[y]), places=6)
                    self.assertAlmostEqual(b['SUR3'][y], b[k][y] * R.SUR3_POINTS / 2, places=6)
                    continue
                self.assertAlmostEqual(b[k][y], mix['fixed'][k][y], places=6)
            self.assertAlmostEqual(b['PH-3'][y], D['B']['ph3'].get(y, 0.0), places=6)
        self.assertAlmostEqual(sum(b[k][2040] for k in R.BOOKED_MIX) + b['VAT'][2040] - b['VATR'][2040], 499.3, delta=0.1)
        # The corrected booked plan misses the unchanged goal; never hide that with an automatic tax increase.
        booked = FP.Booked()
        self.assertEqual(round(booked.rows[2056]["debt_gdp"], 1), 102.6)   # 102.4 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 102.5 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 102.6 before MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees); 100.9 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 100.856 with the Corps' expansion; 100.7 before the Corps' expansion, option C (DEC-2026-12-20-02); 100.3 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 100.2 before GX and C35 were booked on their own annual paths, unchanged at one decimal by the rest of #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid); 99.8 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 99.1 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 99.0 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 99.1 before EDU-10.03's fixed amount (DEC-2026-12-17-01); 96.6 before the education booking (stage I step I-4); 95.3 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 112.7 before batches 7-9 (P4's trims); 120.2 before batch 6 (P4's top-end measures); 119.8 before batch 5 (the other decided items); 115.6 before batch 4 (the states' payment at 90%, the holdout states' gap); 115.5 before the restorations' re-estimates (RF-493, RF-496); 116.6 before the child care and long-term care delays (batch 3b); 118.6 before the audit's C3, C4, C5 and C7 (R07-R17 stage 2 batch 3); 113.5 before M1 A (DEC-2026-12-05-15); 113.1 before the queued bookings' FY2024 restorations (DEC-2026-12-01-18); 113.0 before A3 (DEC-2026-12-02-05); 110.2 before R22's HLT-1E (DEC-2026-11-30-01); 110.8 before R22's tier-3 booking (DEC-2026-12-01-01 to -04); 111.1 before the December 1 household goals (DEC-2026-12-01-07, -08, -12)
        self.assertEqual(D['G']['B']['goal'], ('end', 2056, 110.0))
        self.assertTrue(R.met(D['G']['B']['goal'], FP.simulate(booked, {})))   # missed before P4's trims (R07-R17 stage 2 batches 7-9)

    def test_take_home_base(self):
        # 69.0 before D3's exemption (DEC-2026-12-01-08), which lowers the contribution between 138% and 300% of poverty
        self.assertAlmostEqual(D['th']['base']['workers'], 70.3, delta=0.05)   # 70.1 before R07-R17 stage 2 batches 7-9

    def test_note_current(self):
        self.assertEqual(R.OUT.read_text(), R.markdown(D))


if __name__ == '__main__':
    unittest.main()
