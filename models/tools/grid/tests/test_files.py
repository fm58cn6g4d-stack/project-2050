"""Checks that run from a fresh clone with plain Python and Node, so the project's own checks can run them.
They cover the inputs, their labels and the page's code. They don't run the model: that needs about 20 GB of public downloads and solver packages (README.md, "Run it").
  python3 tests/test_files.py"""
import ast, csv, glob, json, os, re, shutil, subprocess, sys, unittest
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
J = lambda *p: os.path.join(HERE, *p)
def text(p):
    with open(p, encoding='utf-8') as f: return f.read()
def rows(p): return list(csv.DictReader(text(p).splitlines()))
WHOLE = 1e-9


class Files(unittest.TestCase):
    def test_every_assumption_is_labeled(self):
        R = rows(J('data', 'assumptions.csv')); self.assertGreater(len(R), 60)
        self.assertEqual(len({r['key'] for r in R}), len(R), 'a key appears twice')
        for r in R:
            self.assertIn(r['tag'], ('sourced', 'project', 'assumption'), r['key']); self.assertTrue(r['basis'].strip(), r['key']); v = float(r['value'])
            if r['low'] and r['high']: lo, hi = sorted((float(r['low']), float(r['high']))); self.assertTrue(lo-WHOLE <= v <= hi+WHOLE, r['key'])      # for a response to price, low means weaker

    def test_every_supply_chain_value_is_labeled(self):
        R = rows(J('data', 'industries.csv')); self.assertEqual(len({(r['chain'], r['key']) for r in R}), len(R), 'a value appears twice')
        for r in R:
            n = f"{r['chain']}.{r['key']}"; self.assertIn(r['tag'], ('sourced', 'project', 'assumption'), n); self.assertTrue(r['basis'].strip(), n); self.assertTrue(float(r['low'])-WHOLE <= float(r['value']) <= float(r['high'])+WHOLE, n)

    def test_every_input_is_in_the_register(self):
        reg = text(J('DATA-REGISTER.md'))+text(J('README.md'))
        for f in glob.glob(J('data', '*.*'))+glob.glob(J('data', 'research', '*.*')):
            n = os.path.basename(f); ok = n in reg or any(re.fullmatch(re.escape(p).replace(r'\*', '.*'), n) for p in re.findall(r'`(?:\w+/)?([\w*]+\*[\w.*]*)`', reg)); self.assertTrue(ok, f'{n} is not in DATA-REGISTER.md')

    def test_research_rows_have_a_link(self):
        for f in glob.glob(J('data', 'research', '*.csv')):
            for i, r in enumerate(rows(f), 2): self.assertTrue('http' in (s := ' '.join(str(v) for v in r.values())) or 'NOT FOUND' in s, f'{os.path.basename(f)} line {i} has no link')

    def test_zones_and_links_agree(self):
        z = {r['r'] for r in rows(J('data', 'zones.csv'))}; self.assertEqual(len(z), 55)
        L = rows(J('data', 'links.csv')); ends = [k for k in L[0] if {r[k] for r in L} <= z]; self.assertGreaterEqual(len(ends), 2, 'links.csv names a zone that is not in zones.csv')
        self.assertAlmostEqual(sum(float(r['twh_2025']) for r in rows(J('data', 'zone_energy.csv'))), 4412.8, delta=5)

    def test_sales_share(self):
        a = {r['key']: float(r['value']) for r in rows(J('data', 'assumptions.csv'))}; self.assertAlmostEqual(a['sales_share'], 4064.7/4412.8, places=3)   # EIA-861M sales over the zones' 2025 demand

    def test_bills_match_the_regional_check(self):
        from gridsim import regional_bills as T
        d = T.read(); self.assertEqual(len(d['bills']), 15); self.assertEqual(len(d['mid']), 8)
        for b in d['bills']: self.assertLessEqual(b['y35'][0], b['y35'][1]); self.assertLessEqual(b['y40'][0], b['y40'][1])

    def test_no_keys_and_no_run_files(self):
        out = subprocess.run(['git', '-C', HERE, 'ls-files', '.'], capture_output=True, text=True).stdout.split('\n')
        if not any(out): self.skipTest('not a Git checkout')
        self.assertEqual([f for f in out if (f.startswith('web/data/') and f != 'web/data/policies.json') or f.endswith(('.npz', '.npy', '.pkl', '.h5'))], [], 'run files and page data are made by the scripts, not committed')
        bad = re.compile(r'(api[_-]?key|token|secret|password)\s*[=:]\s*["\'][A-Za-z0-9_\-]{12,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}', re.I)
        for f in out:
            if f.endswith(('.py', '.js', '.md', '.csv', '.json', '.html')) and not f.endswith('highs.js'): self.assertIsNone(bad.search(text(J(f))), f)

    def test_code_parses(self):
        for f in glob.glob(J('*', '*.py')): ast.parse(text(f), f)
        node = shutil.which('node')
        if not node: self.skipTest('no Node')
        for f in glob.glob(J('web', '*.js'))+glob.glob(J('tests', '*.js')):
            r = subprocess.run([node, '--check', f], capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stderr[:400])
        page = text(J('web', 'index.html'))
        for s in re.findall(r'<script src="([^"]+)"', page): self.assertTrue(os.path.exists(J('web', s)), s)
        for k in re.findall(r"\['(\w+)', '[^']+'\]", re.search(r'const TABS = (.*)', text(J('web', 'app.js')))[1]): self.assertIn(f'id="v-{k}"', page)


if __name__ == '__main__': unittest.main()
