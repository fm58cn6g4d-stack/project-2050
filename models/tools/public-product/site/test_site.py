#!/usr/bin/env python3
"""Tests for the public site's builder (stage H step H10): the committed pages are current, model-output figures
are read from their files and move with them, the toolkit page carries every model with its stage and the
never-official-scores line, and nothing reaches outside the repository; every page carries the research-preview label and every link resolves under
the Pages base path. Status: current; run by .github/scripts/run-checks.sh (step H11). Standard library."""
import copy
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_site as site  # noqa: E402
day, outs_mod = site.day, site.model_outputs


class Built(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files, cls.gone, cls.changed = site.build()
        cls.index = cls.files['index.html'].decode()
        cls.toolkit = cls.files['toolkit.html'].decode()
        cls.content = day.load()

    def test_committed_site_is_current(self):
        stale, extra = site.compare(self.files, site.OUT)
        self.assertEqual((stale, extra), ([], []), 'run build_site.py and commit public/site/')

    def test_money_figures_are_the_model_outputs(self):
        outs = outs_mod.resolve(self.content, site.ROOT)
        for oid in ('debt-2040', 'debt-2050', 'debt-2056', 'b3', 'a2', 'f2', 'ss75'):
            self.assertIn(f'<span class="fig">{outs[oid]["text"]}</span>', self.index, oid)
        goals = {r['goal']: r for r in site.read_csv(site.ROOT / 'models/data/goals.csv')}
        self.assertEqual(outs['debt-2056']['text'], f'{float(goals["debt_fy2056"]["value"]):.1f}%')
        self.assertEqual(outs['debt-2040']['text'], f'{float(goals["debt_fy2040"]["value"]):.1f}%')
        self.assertEqual(outs['b3']['text'], f'{float(goals["b3"]["value"]):.1f}%')

    def test_every_figure_in_the_register(self):
        register = json.loads(self.files['claims.json'])
        cited = {int(n) for page in (self.index, self.files['plan.html'].decode())
                 for n in re.findall(r'href="claims\.html#e(\d+)"', page)}
        self.assertEqual(cited, {e['n'] for e in register['entries']})
        self.assertTrue(any(e['kind'] == 'output' and e['source']['file'] == 'models/data/goals.csv'
                            for e in register['entries']))

    def test_every_moment_has_its_picture_and_alt_text(self):
        for f in self.content['families']:
            for m in f['moments']:
                uid = f'{f["id"]}-{m["scene"]}'
                self.assertIn(f'art/{uid}.svg', self.files, uid)
                self.assertRegex(self.index, rf'src="art/{uid}\.svg"[^>]*alt="[^"]{{20,}}"')
                svg = self.files[f'art/{uid}.svg'].decode()
                self.assertNotIn('<text', svg, f'{uid}: a picture carries no words (briefs.md)')

    def test_toolkit_lists_every_model_with_stage_and_the_line(self):
        self.assertIn(site.esc(site.NEVER), self.toolkit)
        for row in site.read_csv(site.TOOLKIT):
            self.assertIn(f'id="{row["model_id"]}"', self.toolkit)
        self.assertIn('Research preview', self.toolkit)
        self.assertIn('Released', self.toolkit)

    def test_the_brief_is_linked_both_ways(self):
        plan = self.files['plan.html'].decode()
        for name in ('index.html', 'toolkit.html', 'claims.html'):
            self.assertIn('href="plan.html"', self.files[name].decode(), name)
        self.assertIn('href="index.html#scene-money"', plan)
        self.assertIn('href="toolkit.html"', plan)

    def test_release_stage_follows_the_checklist(self):
        criteria = site.read_csv(site.CRITERIA)
        row = {c['id']: 'pass' for c in criteria}
        self.assertEqual(site.release_stage(dict(row, status='working'), criteria)[1], 'preview')
        self.assertEqual(site.release_stage(dict(row, status='released'), criteria)[1], 'released')
        self.assertEqual(site.release_stage(dict(row, status='working', rc_review='fail'), criteria)[1], 'dev')

    def test_no_outside_resources(self):
        for name in ('index.html', 'plan.html', 'toolkit.html', 'claims.html', 'site.css'):
            text = self.files[name].decode()
            self.assertNotRegex(text, r'(src|href)="(https?:)?//(?!github\.com/fm58cn6g4d-stack/project-2050/)', name)
            self.assertNotRegex(text, r'url\((https?:)?//', name)

    def test_research_preview_label(self):
        """H11 (DEC-2026-12-12-02): every page carries the research-preview label at the top, before the content,
        saying what it is, that the plan is still being built, and that its figures are estimates, never official
        scores; no page still calls itself an unpublished draft. noindex stays until a full public release."""
        for name in ('index.html', 'plan.html', 'toolkit.html', 'claims.html'):
            text = self.files[name].decode()
            label = f'<p class="preview" role="note"><span class="wrap">{site.PREVIEW}</span></p>'
            self.assertEqual(text.count(label), 1, name)
            self.assertLess(text.index(label), text.index('<main id="main">'), name)
            self.assertGreater(text.index(label), text.index('</header>'), name)
            for words in ('Research preview', 'still being built', 'estimate', 'never an official score'):
                self.assertIn(words, site.PREVIEW)
            low = text.lower()
            for stale in ('working draft', 'not published', 'not yet reviewed by espen', 'draft for review'):
                self.assertNotIn(stale, low, f'{name}: {stale}')
            self.assertIn('name="robots" content="noindex"', text)

    def test_links_resolve_under_the_pages_base_path(self):
        """The site is served from a subpath (https://<owner>.github.io/project-2050/): every link and file the
        pages load inside the site is relative, and names a file the build writes (or an anchor on a page)."""
        written = set(self.files)
        attr = re.compile(r'(?:src|href)="([^"]*)"')
        for name in ('index.html', 'plan.html', 'toolkit.html', 'claims.html'):
            for ref in attr.findall(self.files[name].decode()):
                if ref.startswith('https://github.com/fm58cn6g4d-stack/project-2050/'):
                    continue
                self.assertFalse(ref.startswith(('/', 'http:', 'https:', '//')), f'{name}: {ref}')
                path = ref.split('#')[0]
                if path:
                    self.assertIn(path, written, f'{name}: {ref}')
        css = self.files['site.css'].decode()
        for ref in re.findall(r'url\(([^)]*)\)', css):
            self.assertFalse(ref.strip('"\'').startswith('/'), ref)
            self.assertIn(ref.strip('"\''), written, ref)

    def test_the_october_edition_is_gone(self):
        for old in ('analysis.html', 'directions.html', 'story.html', 'story-claims.json', 'public-map.json'):
            self.assertFalse((site.OUT / old).exists(), old)


class Outputs(unittest.TestCase):
    def setUp(self):
        self.content = day.load()

    def test_a_moved_output_moves_the_page(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'models/data').mkdir(parents=True)
            src = site.ROOT / 'models/data/goals.csv'
            text = src.read_text()
            (root / 'models/data/goals.csv').write_text(re.sub(r'^b3,[\d.]+,', 'b3,9.4,', text, flags=re.M))
            shutil.copy(site.ROOT / 'models/data/whole-federal-budget.csv', root / 'models/data/')
            for spec in self.content['outputs'].values():
                if spec['kind'] == 'passage':
                    (root / spec['file']).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(site.ROOT / spec['file'], root / spec['file'])
            self.assertEqual(outs_mod.resolve(self.content, root)['b3']['text'], '9.4%')

    def test_a_passage_figure_must_be_in_its_passage(self):
        c = copy.deepcopy(self.content)
        c['outputs']['b3-max']['value'] = '9.9%'
        with self.assertRaises(outs_mod.OutputError):
            outs_mod.resolve(c, site.ROOT)

    def test_a_missing_row_fails(self):
        c = copy.deepcopy(self.content)
        c['outputs']['debt-2056']['where']['year'] = '2099'
        with self.assertRaises(outs_mod.OutputError):
            outs_mod.resolve(c, site.ROOT)

    def test_an_unknown_output_mark_fails_validation(self):
        c = copy.deepcopy(self.content)
        money = next(s for s in c['scenes'] if s['id'] == 'money')
        money['detail']['cost'][0] += ' About {o:nope} more.'
        self.assertTrue(any('unknown output nope' in p for p in day.validate(c)))

    def test_a_figure_next_to_an_output_still_needs_a_source(self):
        c = copy.deepcopy(self.content)
        money = next(s for s in c['scenes'] if s['id'] == 'money')
        money['detail']['cost'][0] += ' About 42% more by 2061.'
        self.assertTrue(any("figures without a cited claim: ['2061', '42']" in p for p in day.validate(c)))


if __name__ == '__main__':
    unittest.main()
