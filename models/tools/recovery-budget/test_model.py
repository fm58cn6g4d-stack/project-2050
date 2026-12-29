#!/usr/bin/env python3
"""Financial accounting and regression checks, not validation of economic assumptions."""
import hashlib, json, unittest
import model as M

class BudgetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths=['models/data/fiscal-baseline.csv','models/data/fiscal-paths.csv','models/data/inputs/education-adoption.json']
        cls.hashes={p:hashlib.sha256((M.ROOT/p).read_bytes()).hexdigest() for p in cls.paths}
        cls.d=M.run(); cls.f,cls.b,cls.m,cls.u=M.load()

    def test_capacity_integration_single_housing_charge(self):
        c=self.d['cases']['mixed']
        housing=[r for r in c['audit'] if r['line']=='HOU-4A PHA administration correction' and r['year'] in M.W]
        self.assertAlmostEqual(sum(r['primary_outlay_change_bn'] for r in housing),M.ADOPTION['spending']['housing_base_admin_tn']*1000)
        self.assertAlmostEqual(sum(r['revenue_change_bn'] for r in c['audit'] if r['line']=='IRS yield allowance with smaller capacity budget' and r['year'] in M.W),-250)
        self.assertEqual(M.ADOPTION['spending']['cap_sustained_tn'],.25)   # .3 before R07-R17 stage 2 batch 7 (P4 row 24, CAP-7 at 0.10% of GDP)

    def test_added_allocation_profile_defaults_and_override(self):
        self.assertEqual(M.extra_profile({},'housing_extra'),dict(ramp=4,grow='gdp'))
        prof=M.extra_profile({'housing_extra_profile':dict(start=2036,ramp=3)},'housing_extra')
        self.assertEqual(prof,dict(start=2036,ramp=3,grow='gdp'))
        p=self.f.row_path(self.b,.1,prof)
        self.assertEqual(p[2035],0); self.assertAlmostEqual(sum(p[y] for y in M.W),100)

    def test_administration_costs_and_fund_routing(self):
        c=self.d['cases']['mixed']
        for r in c['leave']['rows']:
            self.assertAlmostEqual(r['administration'],.03*r['benefits']+(3 if r['year']==2030 else 0))
        self.assertAlmostEqual(sum(r['development_program_bn'] for r in c['rows'] if r['year'] in M.W),92)
        for r in c['rows']:
            self.assertAlmostEqual(r['smi_admin_premiums_bn'],.25*r['smi_admin_bn'])

    def test_exploratory_ceiling_changes_do_not_mutate_adoption(self):
        import copy
        before=copy.deepcopy(M.ADOPTION)
        c=M.build_case('ceiling',self.f,self.b,self.m,self.u,spending_adjustments={'test':{'delta_tn':-.1,'profile':{'ramp':4,'grow':'gdp','perm':1}}})
        base=self.d['cases']['mixed']
        delta=sum(a['program_primary_bn']-b['program_primary_bn'] for a,b in zip(c['rows'],base['rows']) if a['year'] in M.W)
        self.assertAlmostEqual(delta,-100)
        self.assertEqual(M.ADOPTION,before)
        self.assertLess(c['summary']['debt_gdp_2056'],base['summary']['debt_gdp_2056'])

    def test_component_gross_net_identity_and_named_old_scope(self):
        for r in self.d['education_components']:
            self.assertAlmostEqual(r['full_fund_outlays_bn'],r['current_law_transfer_bn']+r['old_agenda_transfer_bn']+r['change_over_old_agenda_bn'])
        w=[r for r in self.d['education_components'] if r['year'] in M.W]
        # 1.23 until care parts B-D were booked: FAM-2 on the decided path is $1.484T, not the legacy $0.6T;
        # 2.114 until stage 2 batch 3b's dates (FAM-2 $1.255T)
        self.assertAlmostEqual(sum(r['old_agenda_transfer_bn'] for r in w)/1000,1.779001,places=5)   # 1.885 before R07-R17 stage 2 batch 9 (FAM-2 10% leaner from FY2034, P4 row 12)
        self.assertGreater(sum(r['current_law_transfer_bn'] for r in w)/1000,.85)
        self.assertLess(sum(r['change_over_old_agenda_bn'] for r in w)/1000,.50)

    def test_consolidating_existing_childcare_is_not_new_spending(self):
        base=self.d['education_components']; full=self.d['consolidated_childcare']
        for a,b in zip(base,full):
            self.assertAlmostEqual(a['increment_over_current_law_bn'],b['increment_over_current_law_bn'])
            self.assertAlmostEqual(b['full_fund_outlays_bn']-a['full_fund_outlays_bn'],b['current_law_transfer_bn']-a['current_law_transfer_bn'])
        self.assertGreater(sum(r['full_fund_outlays_bn'] for r in full),sum(r['full_fund_outlays_bn'] for r in base))

    def test_source_rounding_and_early_policy_tension_not_hidden(self):
        # 441 with the legacy care anchor (143); care is now FAM-2's booked path (care parts B-D booking), so the source
        # rounding check reads the other components (441 - 143)
        self.assertAlmostEqual(sum(r['full_fund_outlays_bn'] for r in self.d['education_components'] if r['year']==2049 and r['component']!='care'),270.3999,places=4)   # 229.37435 before the education booking (stage I step I-4: IDEA's share on a GDP-grown base, Title I held harmless, the staff line); 298 before R07-R17 stage 2 batch 9 (P4 rows 9 and 10 hold the added IDEA, Title I and staffing money)
        early=next(r for r in self.d['education_components'] if r['year']==2032 and r['component']=='idea')
        self.assertTrue(early['lower_than_old_component'])
        self.assertLess(early['change_over_old_agenda_bn'],0)

    def test_total_budget_identities(self):
        for c in self.d['cases'].values():
            for r in c['rows']:
                self.assertAlmostEqual(r['deficit_bn'],r['outlays_bn']-r['revenue_bn'])
                self.assertAlmostEqual(r['program_primary_bn'],r['primary_outlay_change_bn']-r['revenue_change_bn'])
                ar=[x for x in c['audit'] if x['year']==r['year']]
                self.assertAlmostEqual(r['revenue_change_bn'],sum(x['revenue_change_bn'] for x in ar))
                self.assertAlmostEqual(r['primary_outlay_change_bn'],sum(x['primary_outlay_change_bn'] for x in ar))

    def test_ss_starts_2031_no_legacy_net_receipt_double_count(self):
        ar=self.d['cases']['mixed']['audit']
        self.assertFalse(any(r['line']=='SS-1' for r in ar))
        r=next(r for r in ar if r['line'].startswith('SS actual') and r['year']==2030)
        self.assertEqual(r['revenue_change_bn'],0)
        routed=next(r for r in ar if r['line']=='SSA OASDI capacity reclassification' and r['year']==2030)
        self.assertAlmostEqual(r['primary_outlay_change_bn'],-routed['primary_outlay_change_bn'])
        self.assertTrue(any(r['line'].startswith('SS actual') and r['year']==2031 for r in ar))

    def test_offbudget_receipts_and_reserves_are_counted_once(self):
        from unittest.mock import patch
        base = self.d['cases']['mixed']
        for pid in ('IMM-EV-SS', 'WRK-UI-SS', 'IMM-1-SS', 'HX-SS'):
            with patch.dict(self.u.SSF, {pid: lambda y: (0, 0)}):
                omitted = M.build_case('omit-'+pid, self.f, self.b, self.m, self.u)
            self.assertNotAlmostEqual(base['ss']['balance'], omitted['ss']['balance'])
            for a, b in zip(base['rows'], omitted['rows']):
                expected = (0 if pid == 'HX-SS' else self.u.SSF[pid](a['year'])[0]
                            / 100 * self.u.payroll(a['year']))
                self.assertAlmostEqual(a['revenue_change_bn'] - b['revenue_change_bn'], expected)
                # These three external cash effects belong to OASDI, not the GF.
                self.assertAlmostEqual(a['agenda_gf_primary_bn'], b['agenda_gf_primary_bn'])
                self.assertAlmostEqual(a['primary_outlay_change_bn'], b['primary_outlay_change_bn'])
            omitted_reserves={r['year']:r for r in omitted['ss']['rows']}
            for r in base['ss']['rows']:
                if r['year'] < min(self.b):
                    continue
                y=r['year']; anchor=y if y in self.b else 2056
                factor=self.b[anchor]['gdp']/self.u.gdp(anchor)
                # Convert the native reserve-side income back to booked dollars.
                # It must equal the nominal input, not nominal input *factor.
                reserve_cash=(r['income']-omitted_reserves[y]['income'])/100*self.u.payroll(y)*factor
                encoded_cash=self.u.SSF[pid](y)[0]/100*self.u.payroll(y)
                self.assertAlmostEqual(reserve_cash,encoded_cash,places=6)
        # The pre-settlement case cannot receive the settlement's HX allocation.
        with patch.dict(self.u.SSF, {'HX-SS': lambda y: (1e6, 0)}):
            a = M.build_case('pre', self.f, self.b, self.m, self.u, settlement=False)
        b = M.build_case('pre', self.f, self.b, self.m, self.u, settlement=False)
        self.assertEqual(a['ss'], b['ss'])

    def test_2029_cash_and_surge_advance_not_free(self):
        ar=self.d['cases']['mixed']['audit']
        advances=[r['primary_outlay_change_bn'] for r in ar if r['line'].startswith('2029 delivery')]
        self.assertAlmostEqual(sum(advances),0)
        row=next(r for r in self.d['cases']['mixed']['rows'] if r['year']==2029)
        # the settlement ends the $300 adult credit (DEC-2026-11-20-05), so FY2029 carries the $5.35B advance ($5B before
        # R07-R17 stage 2 batch 5 fronted CAP-13's records build, DEC-2026-12-04-45) and the
        # priced rows fiscal-fy2029.csv adds (R22: HLT-1E, FAM-1E, APP-29 as outlays; G31P's tax-year-2029 receipts as revenue), each once
        added=[r['primary_outlay_change_bn'] for r in ar if r['line'].startswith('FY2029 line: ') and r['year']==2029]
        # 11 since memo 14 added LAB-8's first intake (DEC-2026-12-29-10); 10 since the December 22 climate booking added CLI-11R1 and CLI-5HA (climate_r1_booking.py); 8 since R07-R17
        # stage 2 batch 5 added HLT-4, DEM-11, LAB-8L and CLI-14P's FY2029 lines (4 before it)
        self.assertEqual(len(added),11)
        g31=[r for r in ar if r['line'].startswith('FY2029 line: G31P') and r['year']==2029]
        self.assertEqual(len(g31),1); self.assertEqual(g31[0]['primary_outlay_change_bn'],0); self.assertGreater(g31[0]['revenue_change_bn'],200)
        self.assertAlmostEqual(row['program_primary_bn'],M.credit(2029)*M.SETTLEMENT['switches']['recovery_credit_multiple']+5.35+sum(added)-g31[0]['revenue_change_bn'])
        self.assertTrue(all(r['year']==2029 for r in ar if r['line'].startswith('FY2029 line: ')))

    def test_fund_grant_is_not_consolidated_revenue(self):
        a=self.d['cases']['mixed']; b=self.d['cases']['mixed_reserve_corridor']
        self.assertGreater(b['summary']['education_grants_tn'],a['summary']['education_grants_tn'])
        for x,y in zip(a['rows'],b['rows']):
            self.assertAlmostEqual(x['program_primary_bn'],y['program_primary_bn'])
            self.assertAlmostEqual(y['agenda_gf_primary_bn']-x['agenda_gf_primary_bn'],y['education_gf_grant_bn']-x['education_gf_grant_bn'])

    def test_leave_extension_reproduces_existing_engine(self):
        cap=self.u.P['leave_cap']; self.u.P['leave_cap']=1.1
        try: old=self.u.run_leave('high')
        finally: self.u.P['leave_cap']=cap
        new=M.leave_fund(self.u,1.1,'high',admin_fraction=0)
        for a,b in zip(old['rows'],new['rows']):
            for k in ('rate','receipts','benefits','reserve','loan'): self.assertAlmostEqual(a[k],b[k],places=6)
        self.assertEqual(new['rows'][-1]['year'],2100)
        self.assertEqual(new['terminal_loan'],0)

    def test_all_debt_rate_shock_and_downside_fail_visible(self):
        c=self.d['cases']
        # +28.7 points with G24 B booked (DEC-2026-11-28-01: less debt for the shock to compound on); more than 30 before
        self.assertGreater(c['mixed_all_debt_rate_plus1']['summary']['debt_gdp_2056'],c['mixed']['summary']['debt_gdp_2056']+25)
        # R07-R17 stage 2 batches 7-9 (P4's trims) stopped the downside's debt ratio rising over FY2045-56; the education
        # booking (stage I step I-4) makes it rise again, and the test keeps that visible rather than hiding it
        self.assertFalse(c['mixed_downside']['summary']['debt_ratio_nonincreasing_2045_56'])
        # 2036, not 2035, since G31.2 B (DEC-2026-12-01-03) runs the bridge grant through FY2035
        self.assertEqual(c['mixed_downside']['summary']['education_depletion'],2037)   # 2075 before the education booking (stage I step I-4: the fund pays more, so under stress its reserve runs out in FY2037); 2036 before R07-R17 stage 2 batch 9 (P4 rows 9, 10 and 12 lower the fund's outlays)
        self.assertIsNone(c['mixed_corridor_downside']['summary']['education_depletion'])

    def test_income_tax_solution_actually_stabilizes_not_just_endpoint(self):
        for name,options in [('mixed',{}),('mixed_downside',{'stress':True})]:
            rate=self.d['required_broad_rate_points'][name]
            c=M.build_case('solve',self.f,self.b,self.m,self.u,broad_rate=rate,**options)
            self.assertTrue(c['summary']['debt_ratio_nonincreasing_2045_56'])

    def test_long_term_model_books_the_same_trims(self):
        """The long-term model's program scenarios carry the capacity and AI trims the gap model books (financing audit
        part D, item 4): its trim line is the budget model's "Smaller capacity and AI authorizations", year by year."""
        c=self.d['cases']['mixed']
        line={r['year']:r['primary_outlay_change_bn'] for r in c['audit'] if r['line']=='Smaller capacity and AI authorizations'}
        self.assertIn('trim',self.m)
        for y in M.W:
            self.assertAlmostEqual(self.m['trim'][str(y)],line[y],delta=.005,msg=y)   # its rows are rounded to $1M
        self.assertAlmostEqual(-sum(line[y] for y in M.W),923.5,delta=.1)   # 718.8 before R07-R17 stage 2 batch 7 (P4 rows 1, 24, 7)

    def test_d3_rows_are_what_mixed_books(self):
        """Scenario Q-H7 runs D3 on the package case mixed books (financing audit part D, item 2): its education-fund
        and income-contribution rows (incidence-rows.csv EDUP, EDUB, ICH, ICB) carry mixed's FY2030-39 amounts."""
        import csv
        inc={r['id']:r for r in csv.DictReader((M.ROOT/'models/data/inputs/incidence-rows.csv').open(newline=''))}
        # Q-H7 is the package before the settlement; scenario Q-G carries the settlement's rows (EDUPg below)
        c=M.build_case('pre',self.f,self.b,self.m,self.u,settlement=False); aud=[r for r in c['audit'] if r['year'] in M.W]
        edu=[r for r in aud if r['line'].startswith('EDU replacement')]
        booked=[r for r in self.d['cases']['mixed']['audit'] if r['year'] in M.W and r['line'].startswith('EDU replacement')]
        self.assertAlmostEqual(float(inc['EDUPg']['amount']),sum(r['revenue_change_bn'] for r in booked)/1000/(1-.125),delta=.0006)
        self.assertAlmostEqual(float(inc['EDUP']['amount']),sum(r['revenue_change_bn'] for r in edu)/1000,delta=.0006)
        self.assertAlmostEqual(float(inc['EDUB']['amount']),sum(r['primary_outlay_change_bn'] for r in edu)/1000,delta=.0006)
        t=M.A['tax']; h=t['additional_yield_haircut']
        hi=sum(M.tax_yield(self.b,y,t['high_rate_points'],0,h) for y in M.W)/1000
        broad=sum(M.tax_yield(self.b,y,0,t['broad_rate_points'],h) for y in M.W)/1000
        self.assertAlmostEqual(float(inc['ICH']['amount']),hi,delta=.0006)
        self.assertAlmostEqual(float(inc['ICB']['amount']),broad,delta=.0006)
        self.assertAlmostEqual(hi+broad,sum(r['new_income_tax_bn'] for r in c['rows'] if r['year'] in M.W)/1000,places=9)

    def test_no_unsupported_household_pass(self):
        h=self.d['household_diagnostic']['per_household_annual_dollars']
        self.assertLess(h['mixed'][2039]['Q4'],0)
        self.assertLess(h['larger_payroll'][2039]['Q4'],h['mixed'][2039]['Q4'])
        self.assertGreater(h['mixed_larger_credit'][2039]['Q4'],h['mixed'][2039]['Q4'])

    def test_historical_numeric_inputs_unchanged(self):
        for p,h in self.hashes.items(): self.assertEqual(hashlib.sha256((M.ROOT/p).read_bytes()).hexdigest(),h)

if __name__=='__main__': unittest.main()
