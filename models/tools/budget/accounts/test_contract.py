#!/usr/bin/env python3
"""test_contract.py: the tests of the model-ledger contract (R24.3a, `CONTRACT.md` in this folder).

Role: enforces what the budget model (`MOD-budget`: the engine, the recovery budget's booked case and `run.py`), the
account ledger and the scenario app promise each other (`DEC-2026-12-01-22`, option B's "contract now"). Status:
R24.3a, December 5, 2026. Standard library, plus Node.js for the page's own arithmetic.

  1. Manifest pins (CONTRACT.md part 2): the ledger's manifest names the MOD-budget version and the sha256 of the
     adopted baseline and the recovery audit it was built from; the scenario app was built on that ledger.
  2. The round trip (part 3): three reference scenarios, made with the page's own code, export the same `rows` reform
     from the page and from `scenario_reform.py`; `run.py` recomputes each on the booked plan; the recompute adds
     exactly the scenario's rows to the booked plan, which is the whole budget the app starts from; the page's
     illustrative interest and debt stay within the stated tolerance of the engine's; and the page accepts the
     results back for that scenario and refuses them for a changed one.
  3. Decade sums (part 4): ten-year totals equal the sum of their years, in the engine's results and in the page.
  4. Coverage (part 5): the manifest reports the share of the booked plan placed by account, and the explorer and the
     app show it; a booked line placed on no account fails unless `unplaced-lines.csv` names it (and a listed line
     that has since been placed fails too, so the list only shrinks); every proposed row's mapping file in
     `dossiers/` (`*-accounts.csv`) passes `mapping.py check`.

    python3 models/tools/budget/accounts/test_contract.py
    P2050_BUILD=build python3 models/tools/budget/accounts/test_contract.py    # reuse run-all.sh's engine run

`P2050_BUILD` reuses an engine run (`run.py --from-build`); `P2050_BUDGET_CSV` points the app at a freshly rebuilt
whole budget, as run-all.sh does. Without them the test builds the engine itself (about a minute).
"""
import csv, hashlib, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUDGET = HERE.parent
ROOT = BUDGET.parents[2]
APP = BUDGET / 'scenario-app'
sys.path.insert(0, str(APP))
sys.path.insert(0, str(HERE))
import build_scenario_app as A   # noqa: E402
import scenario_reform as SR     # noqa: E402
import build_ledger as BL        # noqa: E402
import mapping as MP             # noqa: E402

LEDGER_DIR = Path(os.environ.get('P2050_LEDGER_DIR') or ROOT / 'models' / 'data' / 'budget' / 'accounts')
BUDGET_CSV = os.environ.get('P2050_BUDGET_CSV') or None
AUDIT_CSV = os.environ.get('P2050_AUDIT_CSV') or None
DATA = A.page_data(BUDGET_CSV, AUDIT_CSV)
YB = DATA['meta']['budget_years']
# CONTRACT.md part 3: the page's illustrative interest against the engine's, on the reference scenarios
TOL_INTEREST_BN = 0.01        # $B in any year (rounding only: the page stores $1,000s and rates to six places)
TOL_DEBT_POINTS = 0.005       # points of GDP, FY2056 debt held by the public
TOL_DECADE_BN = 0.05          # $B over FY2030-2039

# Three fixed reference scenarios (rules only: the page makes their account parts at test time, on the current ledger)
REFERENCE = [
    {'name': 'Contract reference 1: NIH up 10% from FY2030', 'description': 'a program-group edit',
     'edits': [('group', 'PRG-NIH', {'type': 'pct', 'pct': 10, 'from': 2030})], 'whatifs': []},
    {'name': 'Contract reference 2: paid leave halved, HLT-9 halved (the health fund rate held, as decided), Head Start at its FY2019 real level',
     'description': 'a plan-line edit that scales its own receipts, a locked plan-line edit and a restore rule',
     'edits': [('plan', 'LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE', {'type': 'pct', 'pct': -50, 'from': 2030}),
               ('plan', 'HLT-9', {'type': 'pct', 'pct': -50, 'from': 2030}),   # v4: paid by the health fund, counted in full (its rate held)
               ('group', 'PRG-HEAD-START', {'type': 'restore', 'ref': 2019, 'mode': 'real', 'from': 2031})], 'whatifs': []},
    {'name': 'Contract reference 3: the VAT fails, WIC held flat', 'description': 'what-if cases and an account edit',
     'edits': [('account', '012-3510:discretionary', {'type': 'flat', 'from': 2032})], 'whatifs': ['vat', 'rates'],
     'pkg': 'p4-espen'},   # scenario app v2: a draft package (memo R07-R17-P4-trims) rides along as reform rows
]

TMP = RUNS = None


def core_js():
    t = Path(A.TEMPLATE).read_text()
    return t[t.index('/*CORE-START*/'):t.index('/*CORE-END*/')]


def node(script):
    js = core_js() + '\nCore.init(' + json.dumps(DATA) + ');\n' + script
    r = subprocess.run(['node', '-'], input=js, capture_output=True, text=True, timeout=300)
    if r.returncode:
        raise AssertionError(r.stderr)
    return json.loads(r.stdout)


def make_scenarios():
    """Each reference scenario as the page saves it, its page reform and its illustrative totals (the what-ifs the
    recompute takes: the rate case adds interest directly and is left out of both)."""
    specs = []
    for s in REFERENCE:
        edits = [list(e) for e in s['edits']]
        pk = None
        if s.get('pkg'):
            st = next(x for x in DATA['p4']['sets'] if x['id'] == s['pkg'])
            pk = {'on': True, 'footing': st['footing'], 'top': st['top'], 'vat': st['vat'], 'hold': st['hold'], 'trims': st['trims']}
        specs.append({'name': s['name'], 'description': s['description'], 'edits': edits, 'whatifs': s['whatifs'], 'pkg': pk})
    return node("""
var out = %s.map(function (s) {
  var recs = s.edits.map(function (e) { return Core.makeRecord(e[0], e[1], e[2]); });
  var sc = {name: s.name, description: s.description, records: recs, whatifs: s.whatifs, pkg: s.pkg, app_version: %s, ledger_version: %s, inputs_sha256: %s};
  var rf = Core.reform(sc), kept = s.whatifs.filter(function (w) { return rf.scenario.not_recomputed.indexOf(w) < 0; });
  return {sc: sc, reform: rf, totals: Core.totals(recs, kept, s.pkg), booked: Core.totals([], [])};
});
console.log(JSON.stringify(out));""" % (json.dumps(specs), json.dumps(DATA['meta']['app_version']), json.dumps(DATA['meta']['ledger_version']),
                                        json.dumps(DATA['meta']['inputs_sha256'])))


def setUpModule():
    global TMP, RUNS
    (ROOT / 'build').mkdir(exist_ok=True)
    TMP = tempfile.TemporaryDirectory(prefix='contract-', dir=ROOT / 'build')   # run.py names repository files only
    RUNS = []
    build = os.environ.get('P2050_BUILD')
    for i, s in enumerate(make_scenarios()):
        f = Path(TMP.name) / ('scenario-%d.json' % (i + 1))
        f.write_text(json.dumps(s['sc']), encoding='utf-8')
        out = Path(TMP.name) / ('run-%d' % (i + 1))
        cmd = [sys.executable, '-W', 'ignore::ResourceWarning', str(BUDGET / 'run.py'), '--reform', str(f), '--out', str(out)]
        if build or RUNS:
            cmd += ['--from-build', str(build or RUNS[0]['out'])]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
        s.update(file=f, out=out, results=json.loads((out / 'results.json').read_text()),
                 paths={(r['scenario'], int(r['year'])): {k: float(v) for k, v in r.items() if k not in ('scenario', 'year')}
                        for r in csv.DictReader((out / 'paths.csv').read_text().splitlines())})
        RUNS.append(s)


def tearDownModule():
    TMP.cleanup()


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class ManifestPins(unittest.TestCase):
    """CONTRACT.md part 2."""
    def setUp(self):
        self.m = json.loads((LEDGER_DIR / 'manifest.json').read_text())

    def test_model_version_is_pinned(self):
        self.assertEqual(self.m.get('model'), {'id': 'MOD-budget', 'version': BL.model_version()['version']},
                         'the account ledger was built against another MOD-budget version: rebuild it (run-all.sh --write)')

    def test_baseline_and_audit_are_pinned(self):
        # The manifest hashes the audit it was built from under its committed path; run-all.sh builds the ledger from
        # this run's audit and passes it as P2050_AUDIT_CSV, so compare against that copy when given (Codex on #631)
        for rel, path in (('models/data/fiscal-baseline.csv', ROOT / 'models/data/fiscal-baseline.csv'),
                          ('legacy/sources/recovery-budget-audit.csv', Path(AUDIT_CSV) if AUDIT_CSV else ROOT / 'legacy/sources/recovery-budget-audit.csv')):
            self.assertEqual(self.m['inputs'].get(rel), sha256(path), rel + ' moved without a ledger rebuild')

    def test_app_is_built_on_this_ledger(self):
        self.assertEqual(DATA['meta']['ledger_version'], self.m['version'])
        built = Path(os.environ.get('P2050_BUILD') or '/nonexistent') / 'scenario-app.html'   # run-all.sh's own page
        page = (built if built.exists() else APP / 'scenario-app.html').read_text()
        self.assertIn('"inputs_sha256":"%s"' % DATA['meta']['inputs_sha256'], page, 'scenario-app.html is stale')


class RoundTrip(unittest.TestCase):
    """CONTRACT.md part 3."""
    def test_page_and_python_export_the_same_reform(self):
        for s in RUNS:
            py = SR.reform_from_scenario(s['sc'], DATA)
            js = s['reform']
            self.assertEqual([(r['id'], r['side']) for r in py['rows']], [(r['id'], r['side']) for r in js['rows']], s['sc']['name'])
            for a, b in zip(py['rows'], js['rows']):
                for y in YB:
                    self.assertAlmostEqual(a['fy'].get(str(y), 0.0), b['fy'].get(str(y), 0.0), places=6, msg='%s FY%d' % (a['id'], y))
            self.assertEqual(py['scenario']['not_recomputed'], js['scenario']['not_recomputed'])
            self.assertEqual(py['scenario']['flags'], js['scenario']['flags'])
            self.assertEqual((py['id'], py['base'], py['case']), (js['id'], js['base'], js['case']))

    def test_booked_plan_is_the_apps_whole_budget(self):
        wfb = A.whole_budget(BUDGET_CSV)['booked_plan']
        p = RUNS[0]['paths']
        for y in YB:
            for k, w in (('revenue_bn', 'revenue_bn'), ('primary_outlays_bn', 'primary_spending_bn'), ('interest_bn', 'interest_bn'),
                         ('deficit_bn', 'deficit_bn'), ('debt_bn', 'debt_public_bn')):
                self.assertAlmostEqual(p[('booked-plan', y)][k], wfb[y][w], delta=0.002, msg='FY%d %s' % (y, k))

    def test_recompute_adds_exactly_the_rows(self):
        for s in RUNS:
            rid = s['results']['reform']['id']
            out = {y: 0.0 for y in YB}
            rev = dict(out)
            for r in s['reform']['rows']:
                for y, v in r['fy'].items():
                    (rev if r['side'] == 'revenue' else out)[int(y)] += v
            for y in YB:
                a, b = s['paths'][('booked-plan', y)], s['paths'][(rid, y)]
                self.assertAlmostEqual(b['primary_outlays_bn'] - a['primary_outlays_bn'], out[y], delta=0.002, msg='%s FY%d' % (rid, y))
                self.assertAlmostEqual(b['revenue_bn'] - a['revenue_bn'], rev[y], delta=0.002, msg='%s FY%d' % (rid, y))

    def test_illustrative_interest_within_tolerance(self):
        for s in RUNS:
            rid, t, bk = s['results']['reform']['id'], s['totals'], s['booked']
            for i, y in enumerate(YB):
                eng = s['paths'][(rid, y)]['interest_bn'] - s['paths'][('booked-plan', y)]['interest_bn']
                app = t['interest'][i] - bk['interest'][i]
                self.assertLess(abs(app - eng), TOL_INTEREST_BN, '%s FY%d: page %.3f, engine %.3f' % (rid, y, app, eng))
            i56 = YB.index(2056)
            app56 = 100 * t['debt_public'][i56] / t['gdp'][i56]
            self.assertLess(abs(app56 - s['results']['reform_result']['2056']['debt_gdp']), TOL_DEBT_POINTS, rid)

    def test_what_the_recompute_cannot_fix_is_flagged(self):
        # Fable's review, points for the recompute worker 4 and 7: a plan-line edit scales outlays only; a scenario
        # made on other inputs is flagged, not silently recomputed
        f = RUNS[1]['results']['reform']['scenario']['flags']
        # v2 (Espen's answer B) locked HLT-9; v4 (diagnosis F2) counts it in full, the health fund's rate held as decided
        # (DEC-2026-12-06-03), flagged; with the rate held there is no fund-response row
        self.assertTrue(any(x.startswith('plan:HLT-9: paid by the health fund; the fund\'s rate is held') for x in f), f)
        self.assertNotIn('locked:plan:HLT-9', RUNS[1]['results']['reform']['scenario']['not_recomputed'])
        self.assertTrue(any(r['id'] == 'plan:HLT-9' and r['side'] == 'outlays' for r in RUNS[1]['reform']['rows']))
        self.assertFalse(any(r['id'] == 'plan:HLT-9:fund' for r in RUNS[1]['reform']['rows']))
        self.assertTrue(any(r['id'] == 'plan:LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE:receipts' and r['side'] == 'revenue'
                            for r in RUNS[1]['reform']['rows']))
        self.assertEqual(RUNS[0]['results']['reform']['scenario']['flags'], [])
        old = dict(RUNS[0]['sc'], inputs_sha256='0' * 16)
        self.assertIn('made on other inputs', SR.reform_from_scenario(old, DATA)['scenario']['flags'][-1])
        both = dict(RUNS[1]['sc'], whatifs=['states'])   # v4: HLT-9 counts, so an edit and the what-if on it count twice
        self.assertTrue(any('plan:HLT-9 and the what-if states both change HLT-9: counted twice' in f for f in SR.reform_from_scenario(both, DATA)['scenario']['flags']))
        s07 = {'records': [{'kind': 'plan', 'id': 'SETTLEMENT-S07', 'rule': {'type': 'pct', 'pct': -10, 'from': 2030}, 'parts': []}],
               'whatifs': ['risk-rsk-08']}   # a register risk names its booked lines too
        self.assertIn('plan:SETTLEMENT-S07 and the what-if risk-rsk-08 both change SETTLEMENT-S07: counted twice',
                      SR.reform_from_scenario(s07, DATA)['scenario']['flags'])

    def test_rate_case_is_named_not_recomputed(self):
        rf = RUNS[2]['results']['reform']
        self.assertEqual(rf['scenario']['not_recomputed'], ['rates'])
        self.assertFalse(any(r['id'].startswith('whatif:rates') for r in RUNS[2]['results']['rows']))

    def test_results_load_back_into_the_page(self):
        o = node("""
var runs = %s, out = [];
runs.forEach(function (r) {
  var a = Core.recomputed(r.sc, r.res), sc2 = JSON.parse(JSON.stringify(r.sc));
  sc2.records[0] = Core.makeRecord(sc2.records[0].kind, sc2.records[0].id, {type: 'pct', pct: 3, from: 2033});
  var old = JSON.parse(JSON.stringify(r.res)); old.reform.scenario.inputs_sha256 = '0000000000000000';
  var sc3 = JSON.parse(JSON.stringify(r.sc)); sc3.whatifs = sc3.whatifs.indexOf('rates') >= 0 ? sc3.whatifs.filter(function (w) { return w !== 'rates'; }) : sc3.whatifs.concat(['rates']);
  out.push([a.ok, a.rec && a.rec.model_version, a.rec && a.rec.years['2056'].debt_gdp, Core.recomputed(sc2, r.res).ok,
            Core.recomputed(r.sc, {header: {model_id: 'MOD-x'}}).ok, Core.recomputed(r.sc, old).ok, Core.recomputed(sc3, r.res).ok,
            a.rec && a.rec.key === Core.recomputeKey(r.sc), a.rec && a.rec.key !== Core.recomputeKey(sc3)]);
});
console.log(JSON.stringify(out));""" % json.dumps([{'sc': s['sc'], 'res': s['results']} for s in RUNS]))
        for s, (ok, ver, d56, changed_ok, other_ok, old_ok, rates_ok, key_same, key_moves) in zip(RUNS, o):
            self.assertTrue(ok, s['sc']['name'])
            self.assertEqual(ver, s['results']['header']['model_version'])
            self.assertEqual(d56, s['results']['reform_result']['2056']['debt_gdp'])
            self.assertFalse(changed_ok, 'a changed scenario must not take the old results')
            self.assertFalse(other_ok)
            # Codex on #631: a run made on other inputs, or with the rate what-if toggled since, is refused, and the
            # kept mark moves with the what-ifs (the rate case adds no row, so the rows alone would not show it)
            self.assertFalse(old_ok, 'a run on other inputs must not pass as current')
            self.assertFalse(rates_ok, 'toggling the rate what-if must not keep the recompute')
            self.assertTrue(key_same and key_moves)

    def test_a_scenario_is_never_a_booking(self):
        for s in RUNS:
            rf = s['results']['reform']
            self.assertEqual(rf['base'], 'plan')
            self.assertIn('not a booking', rf['note'])
        # the recompute writes only to its own folder: the adopted inputs are untouched
        st = subprocess.run(['git', 'status', '--porcelain', '--', 'models/data/inputs'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(st.stdout.strip(), '', 'a recompute changed an adopted input')


class DecadeSums(unittest.TestCase):
    """CONTRACT.md part 4."""
    def test_engine_decade_is_the_sum_of_its_years(self):
        for s in RUNS:
            rid = s['results']['reform']['id']
            for name, key in ((rid, 'reform_result'), ('booked-plan', 'booked_plan')):
                years = sum(s['paths'][(name, y)]['deficit_bn'] for y in range(2030, 2040))
                self.assertAlmostEqual(s['results'][key]['FY2030-2039']['deficit_bn'], years, delta=0.01, msg=name)

    def test_page_decade_matches_the_engine(self):
        for s in RUNS:
            rid, t = s['results']['reform']['id'], s['totals']
            page = sum(t['deficit'][YB.index(y)] for y in range(2030, 2040))
            self.assertLess(abs(page - s['results']['reform_result']['FY2030-2039']['deficit_bn']), TOL_DECADE_BN, rid)



class Coverage(unittest.TestCase):
    """CONTRACT.md part 5 (Espen, December 5: keep raising the share of the plan costed and covered by account)."""
    @classmethod
    def setUpClass(cls):
        cls.plan = list(csv.DictReader((LEDGER_DIR / 'policy-layer.csv').read_text().splitlines()))
        cls.m = json.loads((LEDGER_DIR / 'manifest.json').read_text())

    def test_manifest_reports_coverage(self):
        self.assertEqual(self.m.get('coverage'), BL.coverage(self.plan))
        for y in ('FY2030', 'FY2035', 'FY2040'):
            self.assertGreater(self.m['coverage'][y]['outlays'], 0.75, y)

    def test_explorer_and_app_show_it(self):
        self.assertEqual(DATA['meta']['coverage'], self.m['coverage'])
        self.assertIn('placed by account', Path(A.TEMPLATE).read_text())
        self.assertIn('placed by account', (HERE / 'explorer-template.html').read_text())

    def test_every_booked_line_is_placed_or_listed(self):
        with open(HERE.parents[2] / 'data' / 'budget' / 'accounts' / 'unplaced-lines.csv', newline='') as f:
            listed = [(r['policy_id'], r['kind']) for r in csv.DictReader(f)]
        self.assertEqual(len(listed), len(set(listed)))
        got = BL.unplaced(self.plan)
        self.assertEqual(sorted(set(got) - set(listed)), [],
                         'booked lines on no account: allocate them in policy-accounts.csv (or, with a reason, list them in unplaced-lines.csv)')
        self.assertEqual(sorted(set(listed) - set(got)), [], 'now placed: remove them from unplaced-lines.csv')

    def test_mapping_files_in_the_dossiers(self):
        for p in MP.files():
            self.assertEqual(MP.check(p), [], p)

    def test_mapping_check_catches_what_it_should(self):
        acct = next(k for k in MP.targets() if k.startswith('CBO-'))
        head = ','.join(MP.COLUMNS) + '\n'
        good = head + 'X-1,outlay,,,%s,0.6,a source,PRG-NIH,OUT-05\nX-1,outlay,,,UNALLOCATED,,the rest has no split,,\n' % acct
        bad = head + ('X-1,outlay,,,%s,0.6,a source,,OUT-99\nX-2,receipt,,,REC-REV_VAT,1,x,PRG-X,OUT-01\n'
                      'X-3,outlay,,,CBO-NOT-AN-ACCOUNT,0.5,x,PRG-NIH,OUT-01\n' % acct)
        with tempfile.TemporaryDirectory() as t:
            g, b = Path(t) / 'good-accounts.csv', Path(t) / 'bad-accounts.csv'
            g.write_text(good)
            b.write_text(bad)
            self.assertEqual(MP.check(str(g)), [])
            errs = ' | '.join(MP.check(str(b)))
            for want in ('group_id is blank', 'OUT-99', 'REC-REV_VAT is not a receipt category', 'CBO-NOT-AN-ACCOUNT',
                         'shares add to 0.6000', 'X-3 outlay: shares add to 0.5000'):
                self.assertIn(want, errs)
            pol, grp = MP.promote(str(g))
            self.assertEqual([r['account_line'] for r in pol], [acct, 'UNALLOCATED'])
            self.assertEqual(list(pol[0]), MP.POLICY_COLUMNS)


if __name__ == '__main__':
    unittest.main()
