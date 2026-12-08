"""Cash timing, authority conservation and debt identities for the FY2029 scenarios."""
import hashlib
import importlib.util
import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('cash29', ROOT/'models/bookings/fy2029_cash.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

ANCHOR = dict(current_credit_bn=120.0, current_nonrefundable_bn=90.0,
              current_refundable_bn=30.0, cpi_2030_over2029=1.0)


class CashTiming(unittest.TestCase):
    def test_gross_payments_precede_filing_offsets(self):
        r = c.child_flows(ANCHOR, 120, passage=4)
        self.assertEqual(r['gross_annual2029_bn'], 240)
        self.assertEqual(r['cash'][2029], 120)  # April–September, not half the net120
        self.assertEqual(r['cash'][2030], 60)  # October–December
        self.assertEqual(r['displaced_credit_total_bn'], 90)  # nine months; filing2030
        self.assertEqual(r['displaced_nonrefundable_bn'], 67.5)
        self.assertEqual(r['displaced_refundable_bn'], 22.5)
        self.assertEqual(r['delta_net_budget'][2030], 30)  # pre-passage old credit stays

    def test_earlier_passage_increases_2029_entitlement(self):
        feb = c.child_flows(ANCHOR, 120, passage=2)
        july = c.child_flows(ANCHOR, 120, passage=7)
        self.assertGreater(feb['cash'][2029], july['cash'][2029])
        self.assertEqual(sum(feb['entitlement'].values()), 11*20)
        self.assertEqual(sum(july['entitlement'].values()), 6*20)

    def test_delay_changes_cash_year_not_entitlement_or_lifetime_primary_cost(self):
        now = c.child_flows(ANCHOR, 120, passage=4)
        delayed = c.child_flows(ANCHOR, 120, passage=4, lag=6)
        self.assertEqual(now['entitlement'], delayed['entitlement'])
        self.assertNotIn(2029, delayed['cash'])
        self.assertEqual(delayed['cash'][2030], 180)
        self.assertEqual(sum(now['delta_net_budget'].values()), sum(delayed['delta_net_budget'].values()))

    def test_unsupported_or_nonfinite_anchors_fail(self):
        for passage, lag in [(1,0),(10,0),(4,-1),(4,12)]:
            with self.subTest(passage=passage,lag=lag), self.assertRaises(ValueError):
                c.child_flows(ANCHOR,120,passage,lag)
        with self.assertRaises(ValueError):
            c.child_flows(dict(ANCHOR,current_credit_bn=math.nan),120)
        with self.assertRaises(ValueError):
            c.appropriations(math.inf)

    def test_authority_spends_once_and_four_year_option_is_not_one_year(self):
        once = c.appropriations(50,4,1)
        repeat = c.appropriations(50,4,4)
        self.assertAlmostEqual(sum(once.values()),50)
        self.assertAlmostEqual(sum(repeat.values()),200)
        self.assertGreater(once[2030],once[2029])
        self.assertEqual(c.appropriations(0),{2029:0,2030:0,2031:0,2032:0})

    def test_health_existing_enrollees_do_not_wait_for_enrollment_ramp(self):
        anchor = dict(existing_aca_annual2029_bn=12,new_aca_annual2029_bn=12,
                      medicaid_annual2029_bn=0,marketplace_rules_annual2029_bn=0,
                      total_mature2030_bn=24,old_calendar2030_bn=12)
        h = c.health_flows(anchor,passage=7,enrollment_months=6)
        # July–September: three existing-enrollee months plus 1/6+2/6+3/6 new.
        self.assertAlmostEqual(h['cash_2029_cohort'][2029],4)
        self.assertAlmostEqual(h['delta_net_budget'][2031],3)
        with self.assertRaises(ValueError):
            c.health_flows(anchor,passage=9,enrollment_months=6)


class ScenarioResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = c.build()
        cls.base = json.loads((ROOT/'models/data/recovery-budget.json').read_text())
        cls.fiscal = c.module('cash29_test_fiscal','models/tools/budget/engine/fiscal-model.py')

    def test_health_components_sum_to_the_total(self):
        h=self.d['health']
        self.assertAlmostEqual(sum(h[k] for k in ('existing_aca_annual2029_bn','new_aca_annual2029_bn',
                               'medicaid_annual2029_bn','marketplace_rules_annual2029_bn')),h['total_mature2029_bn'])
        self.assertGreater(h['total_mature2030_bn'],h['old_calendar2030_bn'])

    def test_2030_health_run_actually_uses_2030_coverage_counts(self):
        h=c.module('cash29_count_health','models/tools/health-coverage/model.py')
        i=h.central(h.load_inputs())
        flows=self.d['health']['restored2030_flow_millions']
        self.assertAlmostEqual(flows['restore: enhanced credits'],i['credits_insured_2030'],places=4)
        self.assertAlmostEqual(flows['restore: marketplace provisions'],i['mkt_insured_2030'],places=4)
        loss30=i['law_unins_2029']+(i['law_unins_2034']-i['law_unins_2029'])/5
        self.assertAlmostEqual(flows['restore: Medicaid'],i['law_mcd_unins_2034']*loss30/i['law_unins_2034'],places=4)

    def test_existing_full_fy2030_admin_is_not_added_a_second_time(self):
        path=c.child_delivery(passage=4)
        # October–December monthly items plus filing-season safe harbor only.
        expected=(2.5+2+2)/1.023/4 + .75/1.023
        self.assertAlmostEqual(path[2030],expected)
        self.assertAlmostEqual(path[2029],(2.5+1.5+2+2)/1.023/2)

    def test_child_calibration_reproduces_the_existing_net_anchor(self):
        hh=self.d['household'];g=self.d['cases']['april']['child']['gross_annual2029_bn']
        net=(.25+.75*hh['cpi_2030_over2029'])*g-hh['current_credit_bn']
        self.assertAlmostEqual(net,self.d['booked_child_benefit_fy2030_bn'])
        self.assertAlmostEqual(hh['current_refundable_bn']+hh['current_nonrefundable_bn'],hh['current_credit_bn'])

    def test_zero_bridge_reproduces_booked_values(self):
        rows=c.bridge(self.base,{},self.fiscal)
        old={r['year']:r for r in self.base['cases']['mixed']['rows']}
        for row in rows:
            for key in ('revenue_bn','outlays_bn','interest_bn','deficit_bn','debt_bn'):
                self.assertEqual(row[key],old[row['year']][key])

    def test_annual_identities_and_incremental_debt_roll_forward(self):
        for name,case in self.d['cases'].items():
            previous=0
            for row in case['rows']:
                with self.subTest(case=name,year=row['year']):
                    self.assertAlmostEqual(row['deficit_bn'],row['outlays_bn']-row['revenue_bn'])
                    self.assertAlmostEqual(row['debt_change_bn']-previous,row['primary_change_bn']+row['interest_change_bn'])
                    self.assertAlmostEqual(row['debt_pct_gdp'],100*row['debt_bn']/row['gdp_bn'])
                    previous=row['debt_change_bn']

    def test_proposed_appropriations_add_cost_and_earlier_cash_adds_interest(self):
        cases=self.d['cases'];by=lambda case:{r['year']:r for r in case['rows']}
        april=by(cases['april']);delay=by(cases['april_cash_delay']);plus=by(cases['april_50ba'])
        self.assertGreater(plus[2056]['debt_bn'],april[2056]['debt_bn'])
        self.assertGreater(april[2029]['deficit_bn'],delay[2029]['deficit_bn'])
        self.assertGreater(april[2056]['debt_bn'],delay[2056]['debt_bn'])
        self.assertGreater(april[2056]['debt_pct_gdp'],90)   # 110 before P4's trims (R07-R17 stage 2 batches 7-9): about 95.2% now

    def test_february_health_is_booked_once(self):
        # The February health path is booked as HLT-1E (health_booking.early_restoration, fiscal-fy2029.csv and
        # fiscal-years.csv): the February scenario adds no health cost, and other months add only their difference.
        self.assertEqual(self.d['booked_health_passage_month'],2)
        feb=self.d['cases']['february']['health']
        self.assertTrue(all(abs(v)<1e-9 for v in feb['delta_vs_booked'].values()))
        import csv
        with (ROOT/'models/data/inputs/fiscal-fy2029.csv').open() as f:
            row=next(r for r in csv.DictReader(f) if r['id']=='HLT-1E')
        self.assertEqual((row['status'],row['treatment']),('priced','added'))
        self.assertEqual(float(row['fy2029_bn']),round(self.d['booked_health_bn'][2029],2))
        apr=self.d['cases']['april']['health']
        for y,v in apr['delta_vs_booked'].items():
            self.assertAlmostEqual(v,apr['delta_net_budget'].get(y,0)-self.d['booked_health_bn'].get(y,0))

    def test_february_child_is_booked_once(self):
        # The February child path (memo 8 A) is booked as FAM-1E (DEC-2026-12-01-01): the February scenario adds nothing.
        self.assertEqual(self.d['booked_child_passage_month'],2)
        feb={r['year']:r for r in self.d['cases']['february']['rows']}
        self.assertTrue(all(abs(r['primary_change_bn'])<1e-9 for r in feb.values()))
        import csv
        with (ROOT/'models/data/inputs/fiscal-fy2029.csv').open() as f:
            row=next(r for r in csv.DictReader(f) if r['id']=='FAM-1E')
        self.assertEqual(float(row['fy2029_bn']),round(self.d['booked_child_bn'][2029],2))
        with (ROOT/'models/data/inputs/fiscal-years.csv').open() as f:
            row=next(r for r in csv.DictReader(f) if r['id']=='FAM-1E')
        self.assertEqual(float(row['y2030']),round(self.d['booked_child_bn'][2030],2))

    def test_generated_outputs_and_every_source_hash_are_current(self):
        ref=json.loads((ROOT/'models/data/fy2029-cash-estimates.json').read_text())
        hashes=ref.pop('source_sha256')
        for path,digest in hashes.items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),digest,path)
        # JSON normalizes fiscal-year mapping keys to strings.
        self.assertEqual(ref,json.loads(json.dumps(self.d)))
        self.assertEqual((ROOT/'dossiers/foundations/fair-financing/notes/fy2029-cash-estimates.md').read_text(),c.report(self.d))


if __name__=='__main__':
    unittest.main()
