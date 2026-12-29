#!/usr/bin/env python3
"""Tests and validation benchmarks for the delivery-capacity model (`MOD-delivery`).

    python3 models/tools/delivery/test_delivery.py              # the tests
    python3 models/tools/delivery/test_delivery.py --write-card # rewrite the card's generated tables

1. The parameter file meets the schema, and its BLS rows are the ones in the library's text of BLS's table (SRC-3330).
2. The arithmetic: demand at maturity is the care dossier's; nothing is counted twice; supply and the flags behave.
3. The committed results.json is the one the code writes.
4. Validation: benchmarks on `models/schema/validation.py`, tolerances fixed here before the model figure is filled in.
"""
import contextlib, io, json, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'models'))
sys.path.insert(0, os.path.join(ROOT, 'models', 'schema'))
import parameters as PS  # noqa: E402
import validation as V  # noqa: E402
import runlog  # noqa: E402
import delivery_model as m  # noqa: E402
import delivery_run as run  # noqa: E402

CARD = os.path.join(HERE, 'MODEL-CARD.md')
VSTART, VEND = '<!-- generated:validation:start -->', '<!-- generated:validation:end -->'
BLS_TEXT = os.path.join(ROOT, 'library', 'text', 'bls-2026-occupational-projections-table.txt')
PHYSICIAN_CODES = ['29-1211', '29-1212', '29-1213', '29-1214', '29-1215', '29-1216', '29-1217', '29-1218', '29-1221',
                   '29-1222', '29-1223', '29-1224', '29-1229', '29-1241', '29-1242', '29-1243', '29-1249']
SOC = {'home_care': ['31-1120'], 'nursing_asst': ['31-1131'], 'rn': ['29-1141'], 'early_ed': ['39-9011', '25-2011'],
       'physicians': PHYSICIAN_CODES, 'electricians': ['47-2111'], 'line_workers': ['49-9051'], 'hvac': ['49-9021']}


def construction_codes():
    """Every detailed construction and extraction occupation (47-) in BLS's table, less electricians."""
    import re
    t = [l.strip() for l in open(BLS_TEXT, encoding='utf-8')]
    out = []
    for i, l in enumerate(t):
        if re.fullmatch(r'47-\d{4}', l) and l != '47-2111':
            try:
                float(t[i + 1].replace(',', '')); float(t[i + 2].replace(',', '')); float(t[i + 5].replace(',', ''))
                out.append(l)
            except ValueError:
                pass
    return out


def bls(codes):
    """(employment 2025, employment 2035, openings a year), thousands, summed over the SOC codes, from the library text."""
    t = [l.strip() for l in open(BLS_TEXT, encoding='utf-8')]
    f = lambda s: float(s.replace(',', ''))
    out = [0.0, 0.0, 0.0]
    for c in codes:
        i = t.index(c)
        out[0] += f(t[i + 1]); out[1] += f(t[i + 2]); out[2] += f(t[i + 5])
    return out


class Parameters(unittest.TestCase):
    def test_schema(self):
        self.assertEqual(PS.validate(PS.read(m.PARAMETERS)), [])

    def test_bls_rows_are_the_library_text(self):
        for g, codes in list(SOC.items()) + [('construction', construction_codes())]:
            a, b, o = bls(codes)
            self.assertAlmostEqual(m.p('emp_2025_' + g, 2025), a, places=1, msg=g)
            self.assertAlmostEqual(m.p('emp_2035_' + g, 2035), b, places=1, msg=g)
            self.assertAlmostEqual(m.p('openings_' + g, 'FY2025-FY2035'), o, places=1, msg=g)

    def test_ramps_reach_one_and_never_fall(self):
        for l in m.LINES:
            if m.is_build(l):
                continue
            vals = [m.ramp(l[4], y) for y in m.YEARS]
            self.assertEqual(vals, sorted(vals), l[0])
            self.assertAlmostEqual(vals[-1], 1.0, msg=l[0])


class Arithmetic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = m.run()

    def test_maturity_is_the_care_dossiers(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            m.W.main()
        text = buf.getvalue()
        home = m.MATURE['home_care_recruits']
        child = [m.MATURE['under3'][i] + m.MATURE['prek'][i] for i in range(3)]
        self.assertIn(', '.join(f'{x / 1e3:.2f}M' for x in home), text)       # "of whom new recruits, memo 9 E"
        self.assertIn(', '.join(f'{x / 1e3:.2f}M' for x in child), text)      # "child care and pre-K together"
        self.assertIn(', '.join(f'{x / 1e3:.2f}M' for x in m.MATURE['rn_plan']), text)
        self.assertIn(', '.join(f'{(home[i] + child[i]) / 1e3:.2f}M' for i in range(3)), text)   # the 2.8 million

    def test_filled_never_exceeds_demand_or_supply_and_lines_sum(self):
        for case in m.CASES:
            for g, gb in self.res['cases'][case]['groups'].items():
                for y, r in gb['years'].items():
                    self.assertLessEqual(r['filled'], r['demand'] + 1e-9)
                    self.assertLessEqual(r['filled'], r['feasible'] + 1e-9)
                    self.assertAlmostEqual(sum(v['demand'] for v in r['by_line'].values()), r['demand'])
                    self.assertAlmostEqual(sum(v['filled'] for v in r['by_line'].values()), r['filled'])
                    self.assertAlmostEqual(r['shortfall'], r['demand'] - r['filled'])

    def test_cases_are_ordered(self):
        for s in self.res['initiatives']:
            self.assertLessEqual(s['mature_k']['favourable'], s['mature_k']['central'])
            self.assertLessEqual(s['mature_k']['central'], s['mature_k']['stress'])
            self.assertGreaterEqual(s['ceiling_pts']['favourable'], s['ceiling_pts']['central'])
            self.assertGreaterEqual(s['ceiling_pts']['central'], s['ceiling_pts']['stress'])
            self.assertLessEqual(s['required_pts']['favourable'], s['required_pts']['stress'] + 1e-9)

    def test_the_ceiling_adds_to_baseline_growth(self):
        # points ADDED to the baseline rate, not compounded on top of it (review of #570)
        g, start = 'home_care', int(m.p('supply_start_home_care'))
        b, c0 = m.baseline_rate(g), m.ceiling(g, 'central') / 100
        for y in (2031, 2035, 2040):
            n = y - start + 1
            self.assertAlmostEqual(m.feasible(g, y, 'central') + m.baseline(g, y), m.baseline(g, start - 1) * (1 + b + c0) ** n)

    def test_staffed_means_staying_staffed(self):
        for case in m.CASES:
            for g, gb in self.res['cases'][case]['groups'].items():
                for k, l in gb['lines'].items():
                    if isinstance(l['delivered_year'], int):
                        self.assertFalse([y for y in l['short_years'] if y >= l['delivered_year']], (case, k))

    def test_build_paths_are_current(self):
        import build_paths
        self.assertEqual(open(build_paths.OUT).read(), build_paths.text(build_paths.build()),
                         'build_paths.csv is stale: run python3 models/tools/delivery/build_paths.py')

    def test_groups_do_not_overlap(self):
        # electricians are taken out of the construction group, so no worker is in two groups
        self.assertAlmostEqual(m.p('emp_2025_construction', 2025) + m.p('emp_2025_electricians', 2025), 7492.9, places=1)

    def test_care_pool_is_between_its_members(self):
        cp = self.res['care_pool']['cases']['central']
        cs = [m.ceiling(g, 'central') for g in m.POOL]
        self.assertTrue(min(cs) <= cp['ceiling_pts'] <= max(cs))
        self.assertGreater(cp['required_pts'], 0)

    def test_required_growth_meets_demand_exactly(self):
        for g in m.CARE_GROUPS + m.BUILD_GROUPS:
            need = m.required_pts(g, 'central')
            for y in m.YEARS:
                d = sum(m.demand(l, y, 'central') for l in m.LINES if l[2] == g)
                self.assertGreaterEqual(m.feasible(g, y, 'central', pts=need), d - 1e-6)
            self.assertTrue(any(abs(m.feasible(g, y, 'central', pts=need) - sum(m.demand(l, y, 'central') for l in m.LINES if l[2] == g)) < 1e-6
                                for y in m.YEARS))

    def test_flag_follows_the_ceiling_bands(self):
        for g in m.CARE_GROUPS + m.BUILD_GROUPS:
            need, lo, hi = m.required_pts(g, 'central'), m.p('ceiling_pts_' + g, 'none', 'low'), m.p('ceiling_pts_' + g, 'none', 'high')
            self.assertEqual(m.price_flag(g, 'central'), 'low' if need <= lo else 'raised' if need <= hi else 'high')

    def test_a_late_line_is_short_at_its_target(self):
        for case in m.CASES:
            for g, gb in self.res['cases'][case]['groups'].items():
                for k, l in gb['lines'].items():
                    if l['delay_years'] is None or l['delay_years'] > 0:
                        self.assertTrue(l['short_years'], (case, k))

    def test_labor_force_is_cbos(self):
        lf = self.res['supply']['labor_force_m']
        self.assertAlmostEqual(lf[2029], 174.79, places=2)
        self.assertAlmostEqual(lf[2036], 179.905, places=3)
        self.assertGreater(lf[2040], lf[2036])


class Institutions(unittest.TestCase):
    """Stage 3: the hiring calendar, the change-load calendar and the physical limits."""
    @classmethod
    def setUpClass(cls):
        cls.res = m.run()

    def test_hiring_path_never_passes_the_target_and_cases_are_ordered(self):
        for k, a in self.res['institutions']['hiring']['agencies'].items():
            c = a['cases']
            self.assertLessEqual(c['favourable']['added'], c['central']['added'], k)
            self.assertLessEqual(c['central']['added'], c['stress']['added'], k)
            for case in m.CASES:
                for y, v in c[case]['years'].items():
                    self.assertLessEqual(v['plan'], a['base_staff'] + c[case]['added'] + 1e-6, (k, y))
                    self.assertLessEqual(v['at_record_pace'], a['base_staff'] + c[case]['added'] + 1e-6, (k, y))
                    self.assertGreaterEqual(v['gap'], 0)
            # an agency that needs to grow faster than its record pace is late, and one that needs less is not
            if c['central']['growth_needed_pct'] > c['central']['record_pct'] + 1e-9:
                self.assertTrue(a['status'].startswith('late'), k)
            else:
                self.assertFalse(a['status'].startswith('late'), k)

    def test_hiring_by_number_reads_the_same_record(self):
        """The staff-a-year reading uses the numbers the record basis quotes, and its verdict follows its own arithmetic."""
        import re
        for r in m.INST.hiring_rows():
            quoted = [int(x.replace(',', '')) for x in re.findall(r'\+([\d,]+)', r['record_basis'])][:2]
            self.assertEqual([int(r['record_staff_sustained']), int(r['record_staff_best_year'])], quoted, r['id'])
            self.assertGreaterEqual(int(r['record_staff_best_year']), int(r['record_staff_sustained']), r['id'])
        h = self.res['institutions']['hiring']
        for k, a in h['agencies'].items():
            n = a['cases']['central']['by_number']
            self.assertEqual(a['status_by_number'].startswith('late'), n['needed_a_year'] > n['record_a_year'] + 1e-9, k)
            late = [a['status'].startswith('late'), a['status_by_number'].startswith('late')]
            if a['readings_agree'] == 'late under both readings':
                self.assertEqual(late, [True, True], k)
            self.assertEqual(k in h['depends_on_reading'], a['readings_agree'] == 'depends on the reading', k)
        irs = _series(HIRING_DATA, 'IRS', 'On-board staff, end of September: IRS (all staff)')
        best = max((irs[y] - irs[y - 3]) / 3 for y in irs if y - 3 in irs and y <= 2025)
        self.assertAlmostEqual(best, float({r['id']: r for r in m.INST.hiring_rows()}['irs']['record_staff_sustained']), delta=0.5)

    def test_hiring_sources_exist(self):
        import re
        for r in m.INST.hiring_rows():
            for f in re.findall(r'((?:dossiers|legacy)/[\w./-]+\.(?:md|csv))', r['due_basis'] + ' ' + r['plan_source'] + ' ' + r['record_source']):
                self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
            self.assertGreaterEqual(float(r['record_pct_best_year']), float(r['record_pct_sustained']), r['id'])

    def test_every_change_event_quotes_its_source_line(self):
        import re
        norm = lambda s: re.sub(r'[\W_]+', ' ', s.lower()).strip()
        cache = {}
        for r in m.INST.change_rows():
            f, line = re.match(r'([^:]+):(\d+)', r['source']).groups()
            lines = cache.setdefault(f, open(os.path.join(ROOT, f), encoding='utf-8').read().split('\n'))
            ctx = norm(' '.join(lines[max(0, int(line) - 3):int(line) + 2]))
            for part in re.split(r'\.\.\.|…', r['quote']):
                if len(norm(part)) > 8:
                    self.assertIn(norm(part), ctx, r['source'])
            self.assertIn(r['kind'], ('new_system', 'new_program', 'new_rule', 'workload_step', 'reorg'))
            self.assertIn(r['level'], ('state', 'federal', 'private'))

    def test_change_counts_add_up(self):
        cl = self.res['institutions']['change_load']
        rows = [r for r in m.INST.change_rows() if int(r['calendar_year']) in m.YEARS]
        self.assertEqual(sum(v['major'] + v['other'] for v in cl['by_year'].values()), len(rows))
        for o in cl['offices'].values():
            for y, d in o['years'].items():
                self.assertEqual(d['flag'], 'high' if d['major'] >= cl['thresholds']['high'] else 'raised' if d['major'] >= cl['thresholds']['raised'] else 'low')
                self.assertEqual(len(d['events']), d['major'] + d['other'])

    def test_physical_status_follows_the_record(self):
        for k, v in self.res['physical_limits'].items():
            if v['status'] == 'not sized':
                continue
            self.assertGreaterEqual(v['record'], v['best_three_year'], k)
            if v['peak_need'] > v['record']:
                self.assertEqual(v['status'], 'above the record', k)
                self.assertTrue(v['years_above_record'], k)
            elif v['peak_need'] <= v['best_three_year']:
                self.assertEqual(v['status'], 'inside what has been delivered', k)

    def test_first_building_year_is_phased(self):
        l = next(x for x in m.LINES if x[0] == 'MOV programs')
        full = m.BUILD_DEMAND['transportation'](2030, 'central')
        self.assertAlmostEqual(m.demand(l, 2030, 'central'), full * m.p('build_first_year_share'))
        self.assertAlmostEqual(m.demand(l, 2030, 'stress'), m.BUILD_DEMAND['transportation'](2030, 'stress'))

    def test_storage_counts_replacement_batteries(self):
        import csv
        d = {(r['scenario'], int(r['year_online'])): r for r in csv.DictReader(open(os.path.join(ROOT, 'dossiers/foundations/delivery-capacity/research/data/energy_additions_gw.csv')))}
        p_, c_ = d[('plan_decided', 2040)], d[('current_law', 2040)]
        want = sum(float(p_[k]) - float(c_[k]) for k in ('stor_net_gw', 'stor_replacement_gw'))
        self.assertAlmostEqual(m.q('storage_extra_gw', 2040), want, places=2)


class Economy(unittest.TestCase):
    """Stage 4: the spending sort, the two indicators and the price table."""
    @classmethod
    def setUpClass(cls):
        cls.res = m.run()

    def test_every_booked_line_is_sorted_once_and_shares_sum_to_one(self):
        E = m.ECON
        rows = E.sort_rows()
        keys = [(r['line'], r['side']) for r in rows]
        self.assertEqual(len(keys), len(set(keys)))
        for r in rows:
            cats = E.OUT_CATS if r['side'] == 'outlay' else E.REV_CATS
            self.assertAlmostEqual(sum(float(r[c]) for c in cats), 1.0, msg=r['line'])
            self.assertTrue(r['basis'].strip(), r['line'])
        need = set()
        for x in E.audit_rows():
            if abs(float(x['primary_outlay_change_bn'])) > 1e-12:
                need.add((x['line'], 'outlay'))
            if abs(float(x['revenue_change_bn'])) > 1e-12:
                need.add((x['line'], 'revenue'))
        self.assertEqual(need - set(keys), set())

    def test_stress_and_favourable_bound_the_central_reading(self):
        """Taxes are subtracted, so the cases must pair opposite ends of the spending and tax weights (Codex, #577)."""
        ec = m.run()['economy']['cases']
        for y in m.ECON.YEARS:
            for k in ('demand_push_pct', 'real_claim_pct'):
                self.assertGreaterEqual(ec['stress']['years'][y][k], ec['central']['years'][y][k] - 1e-9, (y, k))
                self.assertGreaterEqual(ec['central']['years'][y][k], ec['favourable']['years'][y][k] - 1e-9, (y, k))

    def test_categories_add_to_the_whole_budget(self):
        # the sort loses nothing: its totals are the booked plan less current law in the whole-budget file
        import csv
        with open(m.ECON.WHOLE, newline='') as fh:
            w = {int(r['year']): r for r in csv.DictReader(fh) if r['scenario'] == 'plan_minus_current_law'}
        cat = self.res['economy']['by_category_bn']
        for y in (2030, 2035, 2040):
            self.assertAlmostEqual(sum(v for k, v in cat[y].items() if k.startswith('o_')), float(w[y]['primary_spending_bn']), delta=0.6)
            self.assertAlmostEqual(sum(v for k, v in cat[y].items() if k.startswith('r_')), float(w[y]['revenue_bn']), delta=0.6)

    def test_indicators_are_consistent(self):
        e = self.res['economy']
        for case in m.CASES:
            prev = 0.0
            for y, v in e['cases'][case]['years'].items():
                self.assertAlmostEqual(v['impulse_pct'], v['demand_push_pct'] - prev)
                self.assertAlmostEqual(v['excess_pct'], v['impulse_pct'] + v['output_gap_pct'])
                self.assertEqual(v['flag'], 'high' if v['excess_pct'] > m.p('excess_demand_high') else 'raised' if v['excess_pct'] > m.p('excess_demand_raised') else 'low')
                prev = v['demand_push_pct']
        for y in m.YEARS:
            f, c, s = (e['cases'][k]['years'][y] for k in ('favourable', 'central', 'stress'))
            self.assertLessEqual(f['real_claim_pct'], c['real_claim_pct'] + 1e-9)
            self.assertLessEqual(c['real_claim_pct'], s['real_claim_pct'] + 1e-9)

    def test_output_gap_is_cbos(self):
        g = self.res['economy']['output_gap_pct']
        self.assertAlmostEqual(g[2029], 0.3)
        self.assertAlmostEqual(g[2036], -0.5)
        self.assertAlmostEqual(g[2040], -0.5)

    def test_replacing_private_spending_is_neutral_at_equal_amounts(self):
        # a dollar of spending that replaces a dollar households pay today, financed by a dollar of contributions that
        # replace premiums, pushes demand by nothing: both carry the broad-tax weight
        self.assertEqual(m.p('demand_weight_tax_broad'), m.p('demand_weight_tax_broad'))
        import inspect
        src = inspect.getsource(m.ECON.run)
        self.assertIn("c['o_replaces_private'] * m['tax_broad']", src)
        self.assertIn("(c['r_broad'] + c['r_health_swap']) * m['tax_broad']", src)

    def test_price_table_follows_the_flags(self):
        pt = self.res['price_table']
        for case in m.CASES:
            flags = {g: m.year_flags(g, case) for g in ('home_care', 'early_ed')}
            self.assertEqual(pt['home_care']['cases'][case]['years'], flags['home_care'])
            self.assertEqual(pt['child_care']['cases'][case]['years'], flags['early_ed'])
            for sid, s in pt.items():
                c = s['cases'][case]
                self.assertEqual(sorted(c['raised_years'] + c['high_years']), [y for y in m.YEARS if c['years'][y] != 'low'])
                if 'rough_added_cost_bn' in c:
                    self.assertLessEqual(c['rough_added_cost_bn']['low'], c['rough_added_cost_bn']['high'])
        self.assertEqual(pt['economy_wide']['cases']['central']['raised_years'], self.res['economy']['cases']['central']['flagged_years']['raised'])
        # the worst year of the year-by-year flag is the group's flag
        for g in m.CARE_GROUPS + m.BUILD_GROUPS:
            worst = max(m.year_flags(g, 'central').values(), key=lambda k: m.ECON.LEVEL[k])
            self.assertEqual(worst, m.price_flag(g, 'central'), g)


class Results(unittest.TestCase):
    def test_committed_results_are_current(self):
        want = runlog.dumps(runlog.stamp(run.build(), run.header()))
        with open(os.path.join(HERE, 'results.json'), encoding='utf-8') as fh:
            self.assertEqual(fh.read(), want, 'results.json is stale: run python3 models/tools/delivery/delivery_run.py')

    def test_findings_note_tables_are_current(self):
        import findings_tables as F
        with open(F.NOTE, encoding='utf-8') as fh:
            s = fh.read()
        self.assertEqual(F.apply(s), s, 'findings.md is stale: run python3 models/tools/delivery/findings_tables.py')

    def test_remedies_fit(self):
        res = m.run()
        for g, v in res['remedies'].items():
            k = v['years_later_to_fit_central']
            if k is not None:
                self.assertLessEqual(m.required_pts(g, 'central', shift=k), m.ceiling(g, 'central') + 1e-9)
                if k > 0:
                    self.assertGreater(m.required_pts(g, 'central', shift=k - 1), m.ceiling(g, 'central'))

    def test_report_prints(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            m.report()
        self.assertIn('HLT-9', buf.getvalue())


# ---------------------------------------------------------------- validation
def B(id, q, target, source, vintage, unit, tol, kind, basis, expl='', in_sample=False):
    return V.Benchmark(id, q, target, source, vintage, unit, tolerance=tol, tolerance_kind=kind, tolerance_basis=basis,
                       in_sample=in_sample, explanation=expl)


def validation_rows():
    ev = V.evaluate
    res = m.run()
    home, child = m.MATURE['home_care_recruits'][1], m.MATURE['under3'][1] + m.MATURE['prek'][1]
    rows = [
        ev(B('BM-DEL-1', 'New paid care recruits at maturity, home care plus child care and pre-K (central)', 2840,
             'EV-CAR-422; EV-CAR-494; EV-CAR-519', "The care dossier's own arithmetic (dossiers/care/tools/workforce_demand.py; 1d-problem-workforce.md), November 2026",
             'thousand workers', 5, 'absolute', 'the dossier prints to the nearest ten thousand; set before running',
             'In-sample by construction: the model imports the dossier\'s arithmetic. It checks that the two cannot drift apart, not that 2.8 million is right.',
             in_sample=True), home + child),
        ev(B('BM-DEL-2', 'Home health and personal care aides in 2035 on the baseline', 5524.4, 'SRC-3330',
             'BLS Employment Projections 2025-35', 'thousand jobs', 0.001, 'relative', 'an identity: the baseline is BLS\'s two end points',
             'In-sample by construction: the baseline is drawn through BLS\'s 2025 and 2035 figures.', in_sample=True),
           m.baseline('home_care', 2035)),
        ev(B('BM-DEL-3', 'U.S. labor force growth, 2029 to 2036', 5115, 'SRC-6154',
             "CBO, The Budget and Economic Outlook: 2026 to 2036, February 2026 (CBO's fiscal-year economic projections file under models/data/cbo/)", 'thousand people', 1, 'absolute',
             'the file is read directly, so it must match to rounding',
             'In-sample by construction: the model reads CBO\'s file.', in_sample=True), res['supply']['labor_force_growth_2029_36_k']),
    ] + history_rows(ev) + record_rows(ev) + episode_rows(ev)
    return rows


OEWS = 'https://www.bls.gov/oes/tables.htm'


def history_rows(ev):
    """The central growth ceilings against what each group has actually done. In-sample: the ceilings were set from these
    series, so the rows check that the parameter file still says what the card says, not that the ceilings are right."""
    def total(g):
        base = ((m.p('emp_2035_' + g, 2035) / m.p('emp_2025_' + g, 2025)) ** 0.1 - 1) * 100
        return base + m.ceiling(g, 'central')
    why = ('In-sample by construction: the ceiling was set from this history. An independent check, running the model on a '
           'past surge it was not set from, is the design note\'s stage 5.')
    basis = 'a tenth of a point: the published growth rates are rounded to a tenth'
    return [
        ev(B('BM-DEL-4', 'Home care aides: yearly job growth at the central ceiling, against the sustained five-year paces on record (2010-19 industry jobs to 2004-09 occupation jobs)',
             (5.2, 7.0), OEWS + '; https://fred.stlouisfed.org/series/CES6562160001', 'BLS OEWS May 2004-25 and CES, read December 2026', '% a year',
             0.1, 'range', basis, why, in_sample=True), total('home_care')),
        ev(B('BM-DEL-5', 'Child care and preschool staff: yearly job growth at the central ceiling, against the five-year paces on record (child care workers 2004-09 to the 2020-25 rebound)',
             (3.0, 5.0), OEWS + '; https://fred.stlouisfed.org/series/CES6562440001', 'BLS OEWS May 2004-25 and CES, read December 2026', '% a year',
             0.1, 'range', basis, why, in_sample=True), total('early_ed')),
        ev(B('BM-DEL-6', 'Registered nurses: yearly job growth at the central ceiling, against the five-year paces on record (2014-19 to 2020-25)',
             (2.1, 2.5), OEWS, 'BLS OEWS May 2004-25, read December 2026', '% a year', 0.1, 'range', basis, why, in_sample=True), total('rn')),
        ev(B('BM-DEL-7', 'Physicians: yearly growth at the central ceiling, against active physicians in 2016-25',
             (1.8, 2.0), 'https://www.aamc.org/data-reports/data/2025-key-findings', 'AAMC active physicians, 2016, 2022 and 2025', '% a year',
             0.1, 'range', basis, why, in_sample=True), total('physicians')),
        ev(B('BM-DEL-8', "Construction trades: yearly job growth at the central ceiling, between BLS's baseline and the best five years on record for construction and extraction occupations (2013-18)",
             (0.5, 3.2), OEWS, 'BLS OEWS 2004-25, read December 2026; BLS Employment Projections 2025-35', '% a year',
             0.1, 'range', basis, why + ' The central ceiling is set below the record on purpose: the record stretches were recoveries that rehired laid-off workers.', in_sample=True), total('construction')),
        ev(B('BM-DEL-9', "Electricians: yearly job growth at the central ceiling, between BLS's baseline and the best five years on record (2014-19)",
             (0.9, 4.0), OEWS, 'BLS OEWS 2004-25, read December 2026; BLS Employment Projections 2025-35', '% a year', 0.1, 'range', basis, why, in_sample=True), total('electricians')),
        ev(B('BM-DEL-10', "Line workers: yearly job growth at the central ceiling, between BLS's baseline and the best five years on record (2020-25)",
             (1.0, 2.7), OEWS, 'BLS OEWS 2004-25, read December 2026; BLS Employment Projections 2025-35', '% a year', 0.1, 'range', basis, why, in_sample=True), total('line_workers')),
        ev(B('BM-DEL-11', "Heating and cooling installers: yearly job growth at the central ceiling, between BLS's baseline and the best five years on record (2014-19)",
             (1.0, 5.5), OEWS, 'BLS OEWS 2004-25, read December 2026; BLS Employment Projections 2025-35', '% a year', 0.1, 'range', basis, why, in_sample=True), total('hvac')),
    ]


N5 = 'dossiers/foundations/delivery-capacity/research/05-building-trades-and-energy-evidence.md'
N3 = 'dossiers/foundations/delivery-capacity/research/03-care-workforce-history.md'
N10 = 'dossiers/foundations/delivery-capacity/research/10-macro-and-price-evidence.md'
HIRING_DATA = os.path.join(ROOT, 'dossiers', 'foundations', 'delivery-capacity', 'research', 'data', 'agency_hiring_history.csv')
PHYSICAL_DATA = os.path.join(ROOT, 'dossiers', 'foundations', 'delivery-capacity', 'research', 'data', 'physical_limits_series.csv')


def _series(path, agency_or_item, measure):
    import csv
    key = 'agency' if 'hiring' in path else 'item'
    ycol = 'fiscal_year' if 'hiring' in path else 'year'
    with open(path, newline='', encoding='utf-8') as fh:
        return {int(r[ycol]): float(r['value']) for r in csv.DictReader(fh) if r[key] == agency_or_item and r['measure'] == measure}


def best_three_year_pct(s, last=2025):
    """Best compound yearly growth over any three fiscal years ending by `last` (FY2026 is preliminary)."""
    return max(((s[y] / s[y - 3]) ** (1 / 3) - 1) * 100 for y in s if y - 3 in s and y <= last)


def record_rows(ev):
    """In-sample: the hiring and physical records in the model's tables against the research series they were read from."""
    why = 'In-sample by construction: the record in the model\'s table was read from this series. It checks the table, not the method.'
    hire = {r['id']: r for r in m.INST.hiring_rows()}
    phys = {r['id']: r for r in m.INST.physical_rows()}
    irs = _series(HIRING_DATA, 'IRS', 'On-board staff, end of September: IRS (all staff)')
    hud = _series(HIRING_DATA, 'HUD', 'On-board staff, end of September: HUD (all staff, excl. OFHEO)')
    wind = _series(PHYSICAL_DATA, '1 capacity additions', 'wind (onshore+offshore)')
    hp = _series(PHYSICAL_DATA, '5 heat pumps', 'air-source heat pump shipments')
    src = 'OPM Federal Workforce Data, September files 2005-2026, as summed in dossiers/foundations/delivery-capacity/research/data/agency_hiring_history.csv'
    return [
        ev(B('BM-DEL-12', 'IRS: best sustained three-year growth in staff on board', best_three_year_pct(irs), src, 'OPM, read December 2026', '% a year',
             0.05, 'absolute', 'the table is rounded to a tenth', why, in_sample=True), float(hire['irs']['record_pct_sustained'])),
        ev(B('BM-DEL-13', 'HUD: best sustained three-year growth in staff on board', best_three_year_pct(hud), src, 'OPM, read December 2026', '% a year',
             0.05, 'absolute', 'the table is rounded to a tenth', why, in_sample=True), float(hire['hud']['record_pct_sustained'])),
        ev(B('BM-DEL-14', 'Wind capacity added in the record year', max(v for y, v in wind.items() if y <= 2025),
             'EIA-860M (October 2026), as tabulated in dossiers/foundations/delivery-capacity/research/data/physical_limits_series.csv', 'EIA, October 2026', 'GW',
             0.005, 'absolute', 'the table is rounded to a hundredth', why, in_sample=True), float(phys['wind']['record'])),
        ev(B('BM-DEL-15', 'Air-source heat pumps shipped in the record year', max(hp.values()) / 1e6,
             'AHRI historical data, as tabulated in dossiers/foundations/delivery-capacity/research/data/physical_limits_series.csv', 'AHRI, 2006-2025', 'million units',
             0.001, 'absolute', 'the table is rounded to a thousandth', why, in_sample=True), float(phys['heat_pumps']['record'])),
    ]


def episode_rows(ev):
    """Stage 5: the model's readings against past surges. Independent rows use episodes no parameter was set from."""
    pe = lambda pid, field: m.p(pid, 'none', field)
    g = lambda grp, f: m.baseline_rate(grp) * 100 + m.p('ceiling_pts_' + grp, 'none', f)
    cal = ('In-sample: the two economy-wide thresholds were set between this episode and the others marked in-sample, so the row shows the '
           'thresholds reproduce the episodes they were set from.')
    korea = m.ECON.episode_excess(pe, {'purchases': 8.6 / 3}, 0.5)[0]
    reagan = m.ECON.episode_excess(pe, {'purchases': 1.6 / 7, 'tax_broad': 0.5}, -6.2)[0]
    arra = m.ECON.episode_excess(pe, {'direct': 2.4}, -3.3)[0]
    arp = m.ECON.episode_excess(pe, {'people': 4.9}, -1.6)[0]
    viet = m.ECON.episode_excess(pe, {'purchases': 2.6 / 3}, 3.1)[0]
    hi, rz = m.p('excess_demand_high'), m.p('excess_demand_raised')
    return [
        ev(B('BM-DEL-16', 'Construction, 2021-24: jobs grew 3.3% a year and building costs rose 17 to 50% in three years. The model should call that pace raised or high: the growth at which it first flags construction raised must be below 3.3',
             (0.0, 3.3), N5 + ' (BLS CES through FRED, USCONS); ' + N10, 'BLS and FHWA, Turner and Census cost indexes, read December 2026', '% a year',
             0.1, 'range', 'a tenth of a point: growth rates are rounded to a tenth',
             'Independent: the construction ceiling was set from 2013-18 and 1995-2000. The model flags raised from 1.5% a year and high above 3.5%, so 2021-24 reads raised, close to high; costs did rise.'),
           g('construction', 'low')),
        ev(B('BM-DEL-17', 'Construction, 2003-06: jobs grew 4.5% a year and highway costs rose 58%, house prices 23%. The model should call that pace high: the growth above which it flags construction high must be below 4.5',
             (0.0, 4.5), N5 + ' (BLS CES through FRED, USCONS; FHWA cost index; Census price index)', 'BLS, FHWA and Census, read December 2026', '% a year',
             0.1, 'range', 'a tenth of a point', 'Independent: this boom was not used to set the ceiling.'),
           g('construction', 'high')),
        ev(B('BM-DEL-18', 'Construction, 2013-18: jobs grew 4.5% a year while building prices rose about 2.5% a year. A pace with no unusual price rise should not read high: the growth above which the model flags construction high should be at least 4.5',
             (4.5, 99.0), N5 + ' (BLS CES through FRED, USCONS; producer price index for new warehouse building, PCU236221236221)', 'BLS, read December 2026', '% a year',
             0.1, 'range', 'a tenth of a point',
             'Partly in-sample, and a miss that teaches something: the construction ceiling\'s own evidence cites 2013-18 (`ceiling_pts_construction`), so this is not an independent test. The model would have flagged 2013-18 high, and little happened to prices. Those years rehired workers laid off in the 2008-10 bust (2.2 million construction jobs lost). The flags assume growth from full employment, as CBO projects for 2029-36; after a slump they overstate pressure.',
             in_sample=True),
           g('construction', 'high')),
        ev(B('BM-DEL-19', 'Health jobs after the 2014 coverage expansion: growth ran 0.9 point a year above its earlier trend in 2015-16 with no pay spike and waits up about a day. A pace that was absorbed should read low: the extra growth at which the model first flags nurses raised should be at least 0.9',
             (0.9, 99.0), N3 + ' (BLS CES through FRED, CES6562000101; Health Affairs and NEJM studies cited there)', 'BLS, read December 2026', 'points a year',
             0.05, 'range', 'half a tenth: the trend difference is rounded to a tenth',
             'Independent: the nurses\' ceiling was set from occupation counts, not this industry series. The margin is thin (1.0 against 0.9): the single plan asks for 0.95.'),
           m.p('ceiling_pts_rn', 'none', 'low')),
        ev(B('BM-DEL-20', 'Korean War build-up, 1950-53: defense purchases rose 2.9 points of GDP a year from an economy at full use, and consumer prices rose 8% in eight months before controls. The model\'s excess-demand reading should be in its high band',
             (hi, 99.0), N10 + ', part B1 (BEA and BLS through FRED)', 'BEA, BLS and CBO potential output, read December 2026', '% of potential output',
             0.0, 'range', 'the threshold itself', 'Independent: not used to set the thresholds. Taxes rose too and are left out, which overstates the push; the reading is far above the threshold either way.'),
           korea),
        ev(B('BM-DEL-21', 'Defense build-up and tax cuts, 1981-86, from a deep slump (output 6% below potential): inflation fell. The model\'s reading should be in its low band',
             (-99.0, rz), N10 + ', part B4 (BEA and BLS through FRED)', 'BEA, BLS and CBO potential output, read December 2026', '% of potential output',
             0.0, 'range', 'the threshold itself', 'Independent: not used to set the thresholds. The tax cuts are entered as half a point of GDP a year, a round figure.'),
           reagan),
        ev(B('BM-DEL-22', 'Recovery Act, FY2010: CBO puts its effect at 0.7 to 4.1% of GDP with output 3.3% below potential; core inflation stayed at 1 to 2%. The model\'s reading should be in its low band',
             (-99.0, rz), N10 + ', part B6 (CBO, February 2015)', 'CBO, February 2015; CBO potential output', '% of potential output',
             0.0, 'range', 'the threshold itself', cal, in_sample=True), arra),
        ev(B('BM-DEL-23', 'American Rescue Plan, FY2021: 4.9% of GDP, mostly payments to people, against a shortfall CBO put at 1.6% of GDP; core inflation rose from 1.7% to 5.6%. The model\'s reading should be in its high band',
             (hi, 99.0), N10 + ', part B3 (CBO, March 2021; BEA through FRED)', 'CBO, 2021; BEA', '% of potential output',
             0.0, 'range', 'the threshold itself', cal, in_sample=True), arp),
        ev(B('BM-DEL-24', 'Vietnam and Great Society, 1965-68: federal spending rose 0.9 point of GDP a year with output 3% above potential; inflation rose from 1.9% to 5.9% by 1969. The model\'s reading should be in its high band',
             (hi, 99.0), N10 + ', part B2 (BEA and BLS through FRED)', 'BEA, BLS and CBO potential output, read December 2026', '% of potential output',
             0.0, 'range', 'the threshold itself', cal, in_sample=True), viet),
    ]


def validation_block():
    return VSTART + '\n' + V.render(validation_rows()) + '\n' + VEND


def parameters_block():
    return PS.START + '\n' + PS.table(PS.read(m.PARAMETERS)) + '\n' + PS.END


def write_card():
    s = open(CARD, encoding='utf-8').read()
    for start, end, block in ((VSTART, VEND, validation_block()), (PS.START, PS.END, parameters_block())):
        a, b = s.index(start), s.index(end) + len(end)
        s = s[:a] + block + s[b:]
    with open(CARD, 'w', encoding='utf-8') as f:
        f.write(s)


class BaajaPaths(unittest.TestCase):
    """0.9.0: BAAJA in the baseline under two capacity paths (baaja.py; levers in baaja_paths.csv)."""

    @classmethod
    def setUpClass(cls):
        import baaja
        cls.B = baaja
        cls.L, cls.A = baaja.levers(), baaja.agencies()
        cls.R = baaja.run()

    def test_every_agency_row_is_sourced(self):
        for a in self.A:
            for k in ('target_basis', 'record_basis', 'source', 'base_year'):
                self.assertTrue(a[k].strip() and 'PLACEHOLDER' not in a[k], f"{a['id']}: {k} is empty")

    def test_every_lever_has_a_basis(self):
        import csv
        for r in csv.DictReader(open(self.B.PATHS_FILE, encoding='utf-8')):
            self.assertTrue(r['basis'].strip(), r['lever'])

    def test_staff_rise_to_target_and_never_past_it(self):
        sp = self.B.staff_paths(self.L, self.A)
        for a in self.A:
            for p in self.B.PATHS:
                for rd in self.B.READINGS:
                    path = sp[(a['id'], p, rd)]
                    prev = a['base_staff']
                    for fy in self.B.FYS:
                        self.assertGreaterEqual(path[fy], prev - 1e-9)
                        self.assertLessEqual(path[fy], max(a['target'], a['base_staff']) + 1e-6)
                        prev = path[fy]

    def test_early_path_is_never_behind_the_late_one(self):
        sp = self.B.staff_paths(self.L, self.A)
        for a in self.A:
            for rd in self.B.READINGS:
                for fy in self.B.FYS:
                    self.assertGreaterEqual(sp[(a['id'], 'E', rd)][fy], sp[(a['id'], 'L', rd)][fy] - 1e-9)
        la = self.R['line_arrival']
        self.assertLessEqual(la['E']['first_lines_in_service'], la['L']['first_lines_in_service'])

    def test_the_law_never_beats_its_statutory_strength(self):
        st = self.R['statutory_path']
        for p in self.B.PATHS:
            for y, v in self.R['permit_path'][p].items():
                self.assertGreaterEqual(v, 0.0)
                self.assertLessEqual(v, st[y] + 1e-12)

    def test_baaja_shortens_the_builders_lines(self):
        for p, la in self.R['line_arrival'].items():
            self.assertLess(la['first_lines_in_service'], la['without_baaja'] + 1e-9, p)


class DemandWorld(unittest.TestCase):
    """0.10.0: the energy model's demand-world build (demand_world.py, DEC-2026-12-04-49)."""

    @classmethod
    def setUpClass(cls):
        import demand_world
        cls.W = demand_world
        cls.R = demand_world.run(m)

    def test_build_is_the_energy_engines(self):
        self.assertEqual(open(self.W.OUT).read(), self.W.text(self.W.build()),
                         'demand_world_build.csv is stale: run python3 models/tools/delivery/demand_world.py')

    def test_plan_build_is_near_the_goal_ramp(self):
        # DEC-2026-12-04-47's round numbers; the demand world should stay within 10% of them, or the note needs rewriting.
        # On MOD-energy 0.6.0 (solar is charged for the batteries built with it) 2030 is back inside, at 63 GW against 70 (it was
        # 11% under on 0.5.0), but 2033 and 2035 are not: 96 GW against 110 and 111 against 140, stated in delivery-demand-world.md
        # and put to Espen. Those gaps are pinned here, so a further slip or a recovery fails.
        gap = {int(y): self.R['wind_solar_gw']['plan'][y] / gw - 1 for y, gw in self.R['goals_gw'].items()}
        self.assertAlmostEqual(gap.pop(2033), -0.129, delta=0.01)
        self.assertAlmostEqual(gap.pop(2035), -0.207, delta=0.01)
        for y, g in gap.items():
            self.assertLess(abs(g), 0.10, y)

    def test_the_scenario_leaves_the_results_of_record_alone(self):
        before = {k: dict(v) for k, v in m.BUILD.items()}
        p_before = {k: dict(v['none']) for k, v in m.P.items() if 'none' in v}
        self.W.run(m)
        self.assertEqual(before, m.BUILD)
        self.assertEqual(p_before, {k: dict(v['none']) for k, v in m.P.items() if 'none' in v})
        for g in self.W.TRADES:
            self.assertEqual(self.R['results_of_record'][g]['shortfall_k'],
                             {y: v['shortfall'] for y, v in m.group_balance(g, 'central')['years'].items()})

    def test_the_whole_ramp_is_never_below_the_plans_own(self):
        a, b = self.W.paths('A'), self.W.paths('B')
        for k in a:
            for y in a[k]:
                self.assertGreaterEqual(b[k][y], a[k][y] - 1e-9, (k, y))

    def test_levers_never_make_a_trade_shorter(self):
        for rd in ('A', 'B'):
            L = self.R['readings'][rd]['levers']
            for g in self.W.TRADES:
                for name in ('early_training', 'early_training_2', 'apprenticeships', 'both'):
                    self.assertLessEqual(L[name][g]['peak_shortfall_k'], L['as_planned'][g]['peak_shortfall_k'] + 1e-9, (rd, g, name))


class OutcomeCareJobs(unittest.TestCase):
    """OUT-03-T2's reading (ledger WS-142): the share of the three care lines' need filled, 2036-2045."""
    def test_need_is_the_care_lines_and_shares_are_bounded(self):
        o = m.outcome_care_jobs()
        for case, v in o['cases'].items():
            need = sum(m.MATURE[l[3]][m.DEMAND_INDEX[case]] for l in m.LINES if l[0] in m.OUTCOME_CARE_LINES)
            self.assertAlmostEqual(v['need_k'], need)
            prev = -1
            for y in m.OUTCOME_CARE_YEARS:
                s = v['years'][y]['share_pct']
                self.assertTrue(0 <= s <= 100 + 1e-9)
                self.assertGreaterEqual(s, prev - 1e-9)      # supply only grows
                prev = s

    def test_2040_matches_the_group_balance(self):
        # in 2040 every care line wants its full need, so the group balance's filled count is the same reading
        o = m.outcome_care_jobs()
        for case in m.CASES:
            gb = {g: m.group_balance(g, case) for g in ('home_care', 'early_ed')}
            filled = sum(sum(gb[l[2]]['years'][2040]['by_line'][l[0]]['filled'] for l in m.LINES if l[0] == lid)
                         for lid in m.OUTCOME_CARE_LINES)
            self.assertAlmostEqual(o['cases'][case]['years'][2040]['filled_k'], filled, places=6)

    def test_central_case_meets_the_target(self):
        c = m.outcome_care_jobs()['cases']['central']
        self.assertTrue(c['meets_2040'])
        self.assertTrue(c['meets_2045'])


class Validation(unittest.TestCase):
    def test_table_has_no_problems(self):
        self.assertEqual(V.problems(validation_rows()), [])

    def test_card_tables_are_the_ones_the_code_renders(self):
        s = open(CARD, encoding='utf-8').read()
        self.assertIn(validation_block(), s, "the card's validation table is stale: run test_delivery.py --write-card")
        self.assertIn(parameters_block(), s, "the card's evidence map is stale: run test_delivery.py --write-card")


if __name__ == '__main__':
    if '--write-card' in sys.argv:
        write_card()
        sys.exit(0)
    unittest.main()
