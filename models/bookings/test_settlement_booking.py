"""Checks on stage G's financing settlement as booked (step 7; `models/data/inputs/settlement.json`).

Role: the booking's guard, as `test_fiscal_health.py` is health's. Status: current. Run after the common rebuild:
    python3 models/tools/test_settlement_booking.py
It checks that the committed paths and D3 rows equal `settlement_booking.py`'s derivation; that the budget model's
booked case equals the same package priced the screens' way; that it closes FY2040 and every later year to FY2056 on
the general fund at the booked base rate and not 0.05 points below it; and that the duty to house's HOU-1 component
is gone (G14 C). That every DEC- row the booking names exists is checked in test_decisions_cited.py, which needs no
rebuild, so a PR that only edits the decision log can take the fast checks.
"""
import csv
import json
import unittest
from pathlib import Path

import settlement_booking as SB

ROOT = Path(__file__).resolve().parents[2]
INPUTS = ROOT / 'models/data/inputs'


class SettlementBooking(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ctx = SB.K.Context()
        cls.doc = SB.doc()
        cls.der = SB.derive(cls.ctx, cls.doc)
        cls.booked = SB.gap(SB.booked_case(cls.ctx))

    def test_paths_are_the_derivation(self):
        committed = {r['id']: r for r in csv.DictReader((INPUTS / 'settlement-paths.csv').open(newline=''))}
        self.assertEqual(set(committed), {it['id'] for it in self.doc['items']})
        for it, o, p in self.der:
            for y in SB.YEARS:
                self.assertAlmostEqual(float(committed[it['id']]['y%d' % y]), p[y], delta=0.0006, msg=(it['id'], y))

    def test_current_booking_note_is_fresh(self):
        note=ROOT/'dossiers/foundations/fair-financing/notes/booking-results.md'
        self.assertEqual(note.read_text(),SB.markdown(SB.report(self.ctx,self.doc)),
                         'Regenerate settlement_booking.py --report; current figures must not silently lag the model')

    def test_d3_rows_are_the_derivation(self):
        rows = {r['id']: r for r in csv.DictReader((INPUTS / 'incidence-rows.csv').open(newline=''))}
        for rid, amt in SB.d3_amounts(self.der).items():
            self.assertAlmostEqual(float(rows[rid]['amount']), amt, delta=0.0006, msg=rid)
        q = next(s for s in json.loads((INPUTS / 'scenarios.json').read_text())['incidence'] if s['id'] == 'Q-G')
        self.assertNotIn('ICB', q['options'])
        self.assertEqual(set(q['replace'].values()) | {'GXg', 'OUTg', 'DEDg', 'VATg', 'VATRg', 'HXMg', 'H7cm', 'VATPs', 'VATPi', 'VATPn', 'VATPc', 'SURg', 'SUR3g', 'G11Tg'}, set(SB.D3_ROWS))
        # G24 B's rows (DEC-2026-11-28-01): in Q-G, each on its own booked FY2030-39 profile, the rebate on G30's key
        rev = SB.revision_d3(self.der)
        # and the December 1 rows: D3's exemption (S18, HXMg) and the narrow C2 credit (S19, H7cm), each on its own key
        # and C5's price step on its recipients' keys (S20; batch 3's follow-up): the four rows sum to S20's FY2030-39 cost
        # and P4's top-end measures (R07-R17 stage 2 batch 6): the surtax's FY2037-39 (SURg), its third point (SUR3g) and
        # G11's band and tier (G11Tg)
        self.assertEqual(set(rev), {'OUTg', 'DEDg', 'VATg', 'VATRg', 'HXMg', 'H7cm', 'VATPs', 'VATPi', 'VATPn', 'VATPc', 'SURg', 'SUR3g', 'G11Tg'})
        self.assertAlmostEqual(sum(rev[r][1] for r in ('VATPs', 'VATPi', 'VATPn', 'VATPc')), 0.4882, delta=0.0005)
        self.assertTrue(set(rev) <= set(q['options']))
        prof = {r['id']: r for r in csv.DictReader((INPUTS / 'incidence-phase-in.csv').open(newline=''))}
        for rid, (side, amt, key, label, path, src) in rev.items():
            self.assertEqual((rows[rid]['side'], rows[rid]['parts']), (side, key), rid)
            top = max(path.values())
            for y in range(2030, 2040):
                self.assertAlmostEqual(float(prof[rid]['y%d' % y]), path[y] / top, delta=0.0006, msg=(rid, y))
        self.assertEqual([prof['VATg']['y%d' % y] for y in range(2030, 2035)], ['0'] * 5)   # the VAT from FY2035 (G24.2)
        key = next(r for r in csv.DictReader((INPUTS / 'incidence-keys.csv').open(newline='')) if r['key'] == 'vat_rebate')
        sh, t1 = SB.rebate_key()
        self.assertEqual([float(key[q_]) for q_ in ('q1', 'q2', 'q3', 'q4', 'q5')] + [float(key['top1'])], sh + [t1])
        for rid, (k, fn, note) in SB.NEW_KEYS.items():
            key = next(r for r in csv.DictReader((INPUTS / 'incidence-keys.csv').open(newline='')) if r['key'] == k)
            sh, t1 = fn()
            self.assertEqual([float(key[q_]) for q_ in ('q1', 'q2', 'q3', 'q4', 'q5')] + [float(key['top1'])], sh + [t1], k)
            self.assertEqual(rows[rid]['parts'], k)

    def test_booked_equals_screened(self):
        hr = self.doc['health_contribution_base_rate']
        screened = SB.gap(SB.screened_case(self.ctx, self.doc, hr['rate'], hr['path']))
        # the screens have no health fund: compare the general fund with the fund's own balance after its transfer
        # put back (DEC-2026-11-25-28 moves health money between the accounts, not out of the budget)
        # and HX's OASDI part, which G29 A sends to Social Security's funds from FY2031 (current law), put back too (off-budget)
        case = SB.booked_case(self.ctx)
        fund = case['health_fund']
        ssp = SB.K.m.social_security_part(case['audit'], self.doc['health_fund'])
        self.assertEqual(min(ssp), 2031)
        for y in range(2030, 2057):
            own = fund[y]['spending'] - fund[y]['sources'] - fund[y]['transfer']
            self.assertAlmostEqual(self.booked[y] + own - ssp.get(y, 0.0), screened[y], delta=0.05, msg=y)

    def test_health_fund_rule(self):
        # G27 A as booked: the share and the rate path are the rule's on the booked case; the steps are quarter points,
        # at most one a year, never below 3.25%; FY2040 stays at 3.80% (G26 A); FY2030-34's surplus stays in the fund
        hr, hf = self.doc['health_contribution_base_rate'], self.doc['health_fund']
        rule = SB.rate_rule(self.ctx, self.doc)
        self.assertAlmostEqual(hf['contribution_share'], rule['share'], places=6)
        # R07-R17 stage 2 batch 7: the path is pinned at path (a) (DEC-2026-12-07-03; DEC-2026-12-06-03, -15), not the
        # rule's on the trimmed fund (before batch 7 this test read the rule's path): the committed path is the pin, and
        # what --write books keeps it whatever path the rule would choose
        path_a = {2041: 3.8, 2042: 3.8, 2043: 4.05, 2044: 4.05, 2045: 4.05, 2046: 4.05, 2047: 4.3, 2048: 4.3, 2049: 4.3,
                  2050: 4.3, 2051: 4.3, 2052: 4.3, 2053: 4.3, 2054: 4.3, 2055: 4.3, 2056: 4.55}
        self.assertEqual(SB.PINNED_PATH, path_a)
        self.assertEqual({int(k): v for k, v in hr['path'].items()}, path_a)
        other = dict(rule, path={y: 3.25 for y in range(2041, 2057)})
        self.assertEqual(SB.pinned_rule(other)['path'], path_a)
        self.assertEqual(SB.pinned_rule(other)['share'], rule['share'])
        held = SB.rate_rule(self.ctx, self.doc, fixed=SB.PINNED_PATH)
        self.assertEqual(held['path'], path_a)
        self.assertAlmostEqual(held['share'], rule['share'], places=12)
        prev = hr['rate']
        for y in range(2041, 2057):
            r = hr['path'][str(y)]
            self.assertIn(round(abs(r - prev), 2), (0.0, 0.25), y)
            self.assertGreaterEqual(r, hf['floor'])
            prev = r
        fund = SB.booked_case(self.ctx)['health_fund']
        # R07-R17 stage 2 batch 4 (the states keep 10%, DEC-2026-12-04-09): the fund runs short in FY2033-34, so its
        # FY2030-34 balances add to about $242B, under the $250B standing reserve; the general fund's FY2034 transfer
        # (about $8B) tops the reserve up. Before batch 4 no transfer was needed before FY2035.
        self.assertEqual([fund[y]['transfer'] for y in range(2030, 2034)], [0.0] * 4)
        self.assertLess(fund[2034]['transfer'], 10)
        built = sum(fund[y]['balance'] + fund[y]['transfer'] for y in range(2030, 2035))
        keep = built if hf['standing_reserve_bn'] is None else hf['standing_reserve_bn']   # None: as built
        self.assertEqual(hf['standing_reserve_bn'], 250)   # G29 R2 (DEC-2026-11-26-03): $250B standing, the rest drawn in FY2035
        self.assertGreaterEqual(built + 1e-6, keep)
        self.assertAlmostEqual(fund[2039]['reserve'], keep, places=6)
        # G29: OASDI's part is 0.28 of HX and of HEX alike (sourced, EV-FIN-094, -095), out of the fund's sources
        self.assertEqual(hf['source_shares'], {'HX': 0.72, 'HEX': 0.72})
        self.assertEqual(hf['social_security_part']['from'], 2031)   # G29 A: Social Security's from HX's first year, as current law

    def test_closes_2040_on_at_g16b_rate(self):
        rate = self.doc['health_contribution_base_rate']['rate']
        # G29.1 option 1 (DEC-2026-11-28-01): with G24 B's sources and PH-3 booked (S12-S17), the general fund closes in
        # FY2035 and every year from FY2039; FY2036-38 stay short (the VAT's first years, before the deduction limits and
        # the surtax are whole). Without them (G29 A alone, DEC-2026-11-26-03) it was short in FY2040-44, closing from
        # FY2045; before HX's OASDI part it closed every year from FY2040. The health contribution can't fill the gap
        # (DEC-2026-11-25-12).
        # December 1 (DEC-2026-12-01-07, -08, -12): D3's exemption (S18), the narrow C2 credit (S19) and the calendar-year
        # leave ramp cost the general fund about $27B, $22B and nothing in FY2040: it is now short in FY2035 and every year
        # FY2035-39 (S18 from FY2031 and S19 from FY2035; the leave fund's lower contributions in FY2031-35), and still
        # closes every year from FY2040 with G24 B's room.
        # R07-R17 stage 2 batch 3b (DEC-2026-12-04-15, -16, -50): with long-term care a year later and child care's places
        # growing to 2037-38, FY2035 closes again (about -$6B); FY2036-39 stay short.
        # R07-R17 stage 2 batch 4 (the states keep 10%, DEC-2026-12-04-09, and the holdout states' gap, -12): FY2035 is
        # short again (about $73B); FY2040 on still closes. P4's offsets (batches 6-9) are booked after.
        # R07-R17 stage 2 batch 6 (P4's top-end measures, DEC-2026-12-06-01, -05-13, -06-14): with the surtax and its
        # third point from FY2037 and G11's band and tier, FY2037-39 close (about -$31B, -$54B, -$105B); FY2035-36 stay
        # short (about $29B and $289B). FY2037-39 were short before batch 6.
        ssp = SB.K.m.social_security_part(SB.booked_case(self.ctx)['audit'], self.doc['health_fund'])
        # R07-R17 stage 2 batches 7-9 (P4's trims, DEC-2026-12-06-02): FY2035 closes (about -$248B); only FY2036 stays short
        # (about $41B). FY2035-36 were short before them.
        self.assertTrue(self.booked[2036] > 0.05)
        self.assertTrue(all(self.booked[y] <= 0.05 for y in [2035] + list(range(2037, 2057))))
        with SB.K.m.without_items(SB.K.m.revision_items()):
            alone = SB.gap(SB.booked_case(self.ctx))
        # S20 and S21, the VAT's price step (C5, R07-R17 stage 2 batch 3), go with the VAT: without it there is no price step
        # S23, the surtax's third point (batch 6), is booked from fiscal_revision too
        self.assertEqual(sorted(SB.K.m.revision_items()), ['S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S20', 'S21', 'S23'])
        # without G24 B and PH-3 (and C5's price step, which goes with the VAT) it is short through FY2046 and closes from
        # FY2047 since R07-R17 stage 2 batch 3 (C4 holds the health line to its own cap after FY2040; with M1 A alone,
        # DEC-2026-12-05-15, it was short in every year through FY2056; before M1 A short through FY2046, FY2044 before
        # December 1). Net of HX's Social Security part it closes from FY2043 (FY2046 with M1 A alone, FY2042 before it).
        # R07-R17 stage 2 batch 4 (the states keep 10%, DEC-2026-12-04-09; the holdout states' gap, -12): without G24 B
        # and PH-3 it is short in every year through FY2056 (about $100B in FY2056); net of HX's Social Security part it
        # closes from FY2046 (from FY2047 and FY2043 before batch 4).
        # R07-R17 stage 2 batch 5 (the decided items, about +$10B in FY2040): net of HX's Social Security part it closes
        # from FY2047 (about $3.5B short in FY2046; from FY2046 before batch 5).
        # R07-R17 stage 2 batch 6: G11's band and tier (S24) stay in this case (not a fiscal_revision item), the surtax
        # points (S14, S23) leave it: net of HX's Social Security part it closes from FY2045 (from FY2047 before batch 6).
        # R07-R17 stage 2 batches 7-9 (P4's trims): without G24 B and PH-3 it closes every year from FY2040 (about -$55B in
        # FY2040, -$580B in FY2056), net of HX's Social Security part too; before them it was short through FY2056.
        # The education booking (stage I step I-4, about +$68B in FY2040): without G24 B and PH-3 it is about $5B short in
        # FY2040 and closes every year from FY2041 (about -$465B in FY2056)
        # Option D on G6 (DEC-2026-12-18-01) is paid partly by S23's quarter point (DEC-2026-12-18-02), a revision item, so
        # without the revision items FY2041 falls about $2B short; it closes from FY2042 (FY2041 before). With #730's review
        # fixes (the estate step's deduction on the gains tax paid and on its own scored path; GX on G6's change by year) FY2041 is
        # about $7.3B short; it still closes from FY2042. With the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03; about
        # +$6.5B in FY2041) FY2041 is about $13.9B short; it still closes from FY2042. With the Corps' expansion, option C
        # (DEC-2026-12-20-02; about +$4.4B of outlays in FY2041, plus interest) FY2041 is about $18.3B short; it still
        # closes from FY2042. With option C (Espen, December 24, 2026: BAAJA in every case, the clean standard on sales, its
        # payments following the energy model after FY2040, and CLI-1's matching credit cost; about +$23B in FY2040 and more
        # later, as the standard's payments no longer grow with GDP) FY2041 is about $45B short and FY2042 about $6.5B; it
        # closes from FY2043. With MOD-energy 0.6.0 (solar is charged for the batteries built with it: more credits still being
        # paid after FY2039) FY2041 is about $50B short and FY2042 about $10.5B; it still closes from FY2043. With
        # MOD-energy 0.7.0 (more is built, so more credits are still being paid after FY2039) FY2041 is about $54B short and
        # FY2042 about $15B; it still closes from FY2043. With
        # MOD-energy 0.8.0 (line workers limit the grid; more is built late, so more credits are still being paid after FY2039) FY2041
        # is about $58B short and FY2042 about $18B; it still closes from FY2043.
        self.assertTrue(all(alone[y] <= 0.05 for y in range(2043, 2057)))
        self.assertTrue(alone[2041] < 60 and alone[2042] < 20)
        self.assertTrue(all(alone[y] - ssp[y] <= 0.05 for y in range(2043, 2057)))
        # The rate's own check, on the settlement before G24 B and PH-3 (step 7's package). Step 7 booked 3.80% as the
        # lowest closing rate and G16 B (DEC-2026-11-25-02) held it to FY2040; since December 1's S18 and S19 the step 7
        # package at 3.80% is about $35B short in FY2040 (about 4.0% would close it), which G24 B's room covers in the booked
        # case. The rate is not reopened: the health contribution doesn't fill the general fund's gap (DEC-2026-11-25-12).
        self.assertEqual(rate, 3.80)
        d = dict(self.doc, items=[it for it in self.doc['items'] if it.get('from') != 'fiscal_revision'])
        at = SB.gap(SB.screened_case(self.ctx, d, rate))
        # Since M1 A (DEC-2026-12-05-15: G1 and G5 at JCT's scores) the step 7 package at 3.80% is short at its worst
        # (FY2040) by about $106B since R07-R17 stage 2 batch 3 (C7's child benefit at the outside score, about $30B less
        # in FY2040), $136B with M1 A alone, not about $35B; the R07-R17 package (P4, DEC-2026-12-06-01) is what closes
        # it, not the rate. Batch 4 (the states keep 10%, DEC-2026-12-04-09; the holdout states' gap, -12) adds about $90B:
        # about $196B short in FY2040. Batch 6 (G11's band and tier, S24, about -$57B in FY2040, stay in this package; the
        # stack cap's netting of the surtax points, S04, adds about $7.5B): about $157B short in FY2040 (180-210 before
        # batch 6).
        # P4's trims (batches 7-9, DEC-2026-12-06-02): the step 7 package at 3.80% closes every year from FY2040 (about
        # -$155B in FY2040, its tightest year); 140-170 short before them.
        self.assertTrue(max(at[y] for y in range(2040, 2057)) < 0)

    def test_duty_to_house_removed(self):
        comps = list(csv.DictReader((INPUTS / 'fiscal-components.csv').open(newline='')))
        self.assertFalse(any(r['component'] == 'hou-4d-01-duty-to-house' for r in comps))
        hou = [float(r['mid10']) for r in comps if r['owner'] == 'HOU-1']
        mid = next(float(r['cost_mid']) for r in csv.DictReader((INPUTS / 'ledger-bills.csv').open(newline='')) if r['id'] == 'HOU-1')
        self.assertAlmostEqual(sum(hou), mid, places=9)


if __name__ == '__main__':
    unittest.main()
