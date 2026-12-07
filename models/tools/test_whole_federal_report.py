#!/usr/bin/env python3
"""Scope/sign regression and broken-accounting rejection for the reporting layer."""
import copy
import json
import unittest
from unittest import mock
import whole_federal_report as wfr
from whole_federal_report import ROOT, borrowing_bridge, build_rows, debt_two_ways, fund_balances, markdown


class ReportingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT/'models/data/recovery-budget.json').read_text())

    def change_revenue(self, data, year, change):
        """A consistent hypothetical one-year primary change, not a new model score."""
        for r in data['cases']['mixed']['rows']:
            if r['year']==year:
                r['revenue_bn'] += change
                r['revenue_change_bn'] += change
                r['deficit_bn'] -= change
                r['program_primary_bn'] -= change
            if r['year']>=year:
                r['debt_bn'] -= change

    def test_every_year_margin_and_primary_balance_reduce_borrowing_once(self):
        bridge = borrowing_bridge(self.data)
        self.assertEqual(len(bridge),28)
        for r in bridge:
            self.assertAlmostEqual(r['plan_deficit_bn'],r['current_law_deficit_bn']+
                r['gf_primary_change_bn']+r['other_primary_residual_bn']+r['interest_change_bn'])
            self.assertAlmostEqual(r['plan_deficit_bn'],r['plan_interest_bn']-r['plan_primary_balance_bn'])
            self.assertAlmostEqual(r['plan_public_debt_change_bn'],r['plan_deficit_bn']+r['baseline_stock_flow_adjustment_bn'])
        r=next(r for r in bridge if r['year']==2040)
        self.assertLess(r['gf_primary_change_bn'],0)
        # R07-R17 stage 2 books P4's decided costs (batch 4: the states keep 10%, about $110B in FY2040) before its
        # offsets (batches 6-9), so FY2040's primary balance is briefly below zero (about -$47B after batch 4); batch 11
        # restores the test to a surplus once the package is booked
        self.assertGreater(r['plan_primary_balance_bn'],-100)
        self.assertGreater(r['plan_deficit_bn'],0)

    def test_second_subtraction_is_rejected_even_if_spending_identities_match(self):
        d=copy.deepcopy(self.data)
        r=next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        # Wrongly spend the already-counted margin again, while keeping the
        # simple revenue/outlay/deficit identities internally consistent.
        self.change_revenue(d,2040,-r['agenda_gf_primary_bn'])
        r['program_primary_bn'] -= r['agenda_gf_primary_bn']  # conceal its absence from the primary ledger
        build_rows(d)
        with self.assertRaisesRegex(ValueError,'primary-change source'):
            borrowing_bridge(d)

    def test_debt_change_cannot_subtract_the_primary_surplus_again(self):
        d=copy.deepcopy(self.data)
        r=next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        r['debt_bn'] -= r['revenue_bn']-r['primary_outlays_bn']
        with self.assertRaisesRegex(ValueError,'stock-flow bridge'):
            borrowing_bridge(d)

    def test_all_years_and_current_law_plan_difference_reconcile(self):
        rows = build_rows(self.data)
        self.assertEqual(len(rows), 28*3)
        by = {(r['year'],r['scenario']):r for r in rows}
        for y in range(2029,2057):
            b,p,d = [by[y,s] for s in ('current_law','booked_plan','plan_minus_current_law')]
            for k in p:
                if k not in ('year','scenario','gdp_bn'): self.assertAlmostEqual(d[k],p[k]-b[k])
            self.assertAlmostEqual(p['deficit_bn'],p['interest_bn']-p['primary_balance_bn'])

    def test_primary_surplus_and_incremental_margin_do_not_hide_overall_deficit(self):
        d = copy.deepcopy(self.data)
        r = next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        change = r['primary_outlays_bn'] + 100 - r['revenue_bn']
        self.change_revenue(d,2040,change)
        rows = build_rows(d)
        p = next(r for r in rows if r['year']==2040 and r['scenario']=='booked_plan')
        self.assertAlmostEqual(p['primary_balance_bn'],100)
        self.assertGreater(p['deficit_bn'],0)
        text = markdown(d,rows,'test-hash')
        first = text.index('overall deficit')
        self.assertLess(first,text.index('incremental general-fund margin'))
        self.assertIn('not an overall federal surplus',text)
        self.assertIn('incremental general-fund margin (primary, before interest)',text)
        self.assertIn('debt held by the public, not gross federal debt',text)

    def test_broken_spending_identity_is_rejected(self):
        d = copy.deepcopy(self.data)
        next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)['outlays_bn'] += 1
        with self.assertRaisesRegex(ValueError,'spending'): build_rows(d)

    def test_missing_duplicate_and_nonfinite_data_are_rejected(self):
        for mutation in ('missing','duplicate','nonfinite'):
            with self.subTest(mutation=mutation):
                d = copy.deepcopy(self.data); rows=d['cases']['mixed']['rows']
                if mutation=='missing': rows[:]=[r for r in rows if r['year']!=2040]
                elif mutation=='duplicate': rows.append(copy.deepcopy(rows[-1]))
                else: next(r for r in rows if r['year']==2040)['revenue_bn']=float('nan')
                with self.assertRaises((KeyError,ValueError)): build_rows(d)

    def test_primary_and_overall_surplus_labels_are_not_hardcoded(self):
        d = copy.deepcopy(self.data)
        r = next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        self.change_revenue(d,2040,10000)
        text = markdown(d,build_rows(d),'test-hash')
        self.assertIn('runs an overall surplus',text)

    def test_worse_deficit_is_reported_as_worse(self):
        d = copy.deepcopy(self.data)
        r = next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        self.change_revenue(d,2040,-10000)
        text = markdown(d,build_rows(d),'test-hash')
        self.assertIn('increases the annual deficit',text)


    def test_debt_two_ways_on_the_booked_output(self):
        """Social Security and the health fund breaking even: a report on the booked path, never below it."""
        two = {r['year']: r for r in debt_two_ways(self.data)}
        raw = {r['year']: r for r in self.data['cases']['mixed']['rows']}
        self.assertEqual(sorted(two), list(range(2029, 2057)))
        for y, r in two.items():
            self.assertAlmostEqual(r['booked_debt_public_bn'], raw[y]['debt_bn'])   # the booked figure is untouched
            self.assertGreaterEqual(r['extra_debt_bn'], 0)
            self.assertAlmostEqual(r['funds_break_even_debt_bn'], r['booked_debt_public_bn'] + r['extra_debt_bn'])
            for k in ('social_security', 'health_fund'):
                self.assertGreaterEqual(r[k+'_set_aside_stock_bn'], 0)
        self.assertLess(two[2029]['social_security_balance_bn'], 0)    # current-law shortfall before the act: kept as booked
        self.assertEqual(two[2029]['extra_debt_bn'], 0)
        self.assertGreater(two[2040]['social_security_balance_bn'], 0)
        self.assertGreater(two[2056]['funds_break_even_debt_pct_gdp'], two[2056]['booked_debt_pct_gdp'])
        # the health fund's balance is its reserve change: sources less spending plus the general fund's transfer
        r = raw[2030]
        self.assertAlmostEqual(two[2030]['health_fund_balance_bn'],
            r['health_fund_sources_bn'] - r['health_fund_spending_bn'] + r['health_fund_gf_transfer_bn'])
        # the second health-fund reading: its own sources less spending, no general-fund transfer
        r40 = raw[2040]
        self.assertAlmostEqual(two[2040]['health_fund_own_balance_bn'],
            r40['health_fund_sources_bn'] - r40['health_fund_spending_bn'])
        for y, r in two.items():
            self.assertLessEqual(r['own_surpluses_debt_bn'], r['funds_break_even_debt_bn'] + 1e-6)
            self.assertGreaterEqual(r['own_surpluses_debt_bn'], r['booked_debt_public_bn'] - 1e-6)
        text = markdown(self.data, build_rows(self.data), 'test-hash')
        self.assertIn('own surpluses only', text)
        self.assertIn('## What if the trust funds only broke even', text)
        self.assertLess(text.index('overall deficit'), text.index('What if the trust funds only broke even'))
        self.assertNotIn('cushion', text.lower())

    def test_two_ways_arithmetic(self):
        """A one-year surplus is set aside and carries interest; a later draw uses it up first; zero surpluses change nothing."""
        years = range(2029, 2057)
        zero = {y: dict(social_security=0.0, health_fund=0.0, health_fund_own=0.0) for y in years}
        with mock.patch.object(wfr, 'fund_balances', return_value=zero):
            for r in debt_two_ways(self.data):
                self.assertAlmostEqual(r['funds_break_even_debt_bn'], r['booked_debt_public_bn'])
                self.assertAlmostEqual(r['funds_break_even_deficit_bn'], r['booked_deficit_bn'])
        flows = copy.deepcopy(zero)
        flows[2031]['health_fund'] = 100.0; flows[2032]['health_fund'] = -60.0; flows[2033]['health_fund'] = -60.0
        flows[2033]['social_security'] = -50.0          # a shortfall with nothing set aside stays as booked
        raw = {r['year']: r for r in self.data['cases']['mixed']['rows']}
        rate = lambda y: raw[y]['interest_bn'] / raw[y-1]['debt_bn']
        with mock.patch.object(wfr, 'fund_balances', return_value=flows):
            two = {r['year']: r for r in debt_two_ways(self.data)}
        self.assertAlmostEqual(two[2031]['extra_debt_bn'], 100.0)
        self.assertAlmostEqual(two[2032]['health_fund_set_aside_stock_bn'], 40.0)
        self.assertAlmostEqual(two[2032]['extra_debt_bn'], 100.0*(1+rate(2032)) - 60.0)
        self.assertAlmostEqual(two[2033]['health_fund_set_aside_bn'], -40.0)
        self.assertAlmostEqual(two[2033]['social_security_set_aside_bn'], 0.0)
        self.assertAlmostEqual(two[2033]['extra_debt_bn'], two[2032]['extra_debt_bn']*(1+rate(2033)) - 40.0)

    def test_two_ways_rejects_a_reserve_path_that_does_not_reconcile(self):
        d = copy.deepcopy(self.data)
        next(r for r in d['cases']['mixed']['ss']['rows'] if r['year']==2040)['reserve'] *= 2
        with self.assertRaisesRegex(ValueError, 'does not reconcile'):
            fund_balances(d)
        d = copy.deepcopy(self.data)
        next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)['health_fund_reserve_bn'] += 50
        with self.assertRaisesRegex(ValueError, 'health fund reserve change'):
            fund_balances(d)


if __name__ == '__main__': unittest.main()
