#!/usr/bin/env python3
"""Tests for "The state of the plan" (stage H, the plain public brief): every figure traces to a passage or a model
output, a booking that moves an output moves the page and fails the check until it is rebuilt, the honest box
lists what the risk register says, and the page links both ways. Status: current; run by .github/scripts/run-checks.sh (step H11). Standard library."""
import copy
import csv
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'site'))
import build_brief as brief  # noqa: E402
import build_site as site  # noqa: E402
day = brief.day


def copy_outputs(content, day_content, root):
    """A scratch tree holding every file the brief's and the front door's outputs read."""
    files = {s['file'] for c in (content, day_content) for s in c.get('outputs', {}).values() if 'file' in s}
    for f in files:
        (root / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(brief.ROOT / f, root / f)


class Traces(unittest.TestCase):
    def setUp(self):
        self.content, self.day = brief.load(), day.load()

    def test_the_brief_traces(self):
        self.assertEqual(brief.validate(self.content, self.day), [])
        self.assertEqual(brief.lock_problems(self.content, brief.read_lock()), [])

    def test_a_typed_figure_fails(self):
        c = copy.deepcopy(self.content)
        c['open']['items'][0]['text'][0] += ' On our estimates it misses by 2.3 points.'
        self.assertTrue(any("['2.3']" in p for p in brief.validate(c, self.day)))

    def test_an_estimate_must_say_so(self):
        c = copy.deepcopy(self.content)
        c['budget']['after'].append('Revenue is {o:rev-2040} of the economy in 2040.')
        self.assertTrue(any('does not say' in p for p in brief.validate(c, self.day)))

    def test_a_source_outside_the_dossiers_fails(self):
        c = copy.deepcopy(self.content)
        c['claims']['purpose']['sources'][0]['path'] = 'legacy/README.md'
        self.assertTrue(any('not a dossier file' in p for p in brief.validate(c, self.day)))

    def test_a_banned_phrase_fails(self):
        c = copy.deepcopy(self.content)
        c['lead'][0] += ' It pays for itself.'
        self.assertTrue(any('banned phrase' in p for p in brief.validate(c, self.day)))


class Moves(unittest.TestCase):
    """A booking moves the outputs; the page follows them, and nothing on it is typed."""

    def setUp(self):
        self.content, self.day = brief.load(), day.load()

    def test_a_moved_debt_path_moves_the_figures_and_the_aim(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            copy_outputs(self.content, self.day, root)
            path = root / 'models/data/whole-federal-budget.csv'
            rows = list(csv.DictReader(path.read_text().splitlines()))
            for r in rows:
                if r['scenario'] == 'booked_plan' and r['year'] == '2056':
                    r['debt_public_pct_gdp'] = '94.2'
                if r['scenario'] == 'current_law' and r['year'] == '2056':
                    r['debt_public_pct_gdp'] = '175.04'
            with path.open('w', newline='') as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
            outs = brief.resolve(self.content, self.day, root)
            self.assertEqual(outs['debt-2056']['text'], '94.2%')
            self.assertEqual(outs['debt-2056-law']['text'], '175.0%')
            self.assertEqual(outs['aim-miss']['text'], '-0.8')
            self.assertEqual(outs['goal-room']['text'], '5.8')
            self.assertEqual(outs['path-plan']['points'][-1], (2056, 94.2))

    def test_a_moved_household_table_moves_the_page(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            copy_outputs(self.content, self.day, root)
            note = root / 'dossiers/foundations/fair-financing/notes/household-distribution.md'
            text = note.read_text()
            text = re.sub(r'(\| \*\*Net \(D3, scenario Q-G\)\*\* \| )\*\*\+\$14,917\*\*', r'\1**+$15,002**', text)   # +$14,913 before MOD-energy 0.8.0; +$14,897 before MOD-energy 0.7.0; +$14,909 before MOD-energy 0.6.0; +$14,910 before memo 11; +$14,921 before MOD-energy 0.5.0; +$14,852 before option C (DEC-2026-12-24-05)
            note.write_text(text)
            self.assertEqual(brief.resolve(self.content, self.day, root)['hh-q1']['text'], '+$15,002')

    def test_a_moved_risk_size_moves_the_page(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            copy_outputs(self.content, self.day, root)
            reg = root / 'dossiers/foundations/risk/risk-register.md'
            text = reg.read_text()
            line = next(x for x in text.splitlines() if x.startswith('| RSK-08 |'))
            cells = line.split(' | ')
            cells[4] = '+7.9'
            reg.write_text(text.replace(line, ' | '.join(cells)))
            self.assertEqual(brief.resolve(self.content, self.day, root)['risk-08']['text'], '+7.9')

    def test_a_stale_page_fails_the_check(self):
        files, _, _ = site.build()
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            for k, v in files.items():
                (out / k).parent.mkdir(parents=True, exist_ok=True)
                (out / k).write_bytes(v)
            self.assertEqual(site.compare(files, out), ([], []))
            page = (out / 'plan.html').read_text()
            (out / 'plan.html').write_text(page.replace('102.6%', '95.9%', 1))   # the booked FY2056 path (102.4% before MOD-energy 0.7.0; 102.5% before MOD-energy 0.6.0; 102.6% with option C, DEC-2026-12-24-05; still 100.9% with the farm bill's SNAP cost-share delay, ADJ-S1 and ADJ-S2; 100.7% before the Corps' expansion, option C, DEC-2026-12-20-02; 100.3% before the NIH, NSF and Corps restores, DEC-2026-12-19-01, -03; 100.2% before #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, the estate step's deduction on the gains tax paid, GX and C35 on their own annual paths); 99.8% before DEC-2026-12-18-01, -02)
            self.assertEqual(site.compare(files, out)[0], ['plan.html'])

    def test_the_committed_page_is_current(self):
        self.assertEqual(brief.main(['--check']), 0)


class HonestBox(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content, cls.day = brief.load(), day.load()
        cls.files, _, _ = site.build()
        cls.plan = cls.files['plan.html'].decode()
        cls.outs = brief.resolve(cls.content, cls.day)

    def test_every_sized_risk_without_a_backup_is_listed(self):
        rows = list(csv.DictReader((brief.ROOT / 'dossiers/foundations/risk/risks.csv').read_text().splitlines()))
        named = {r['id'] for r in rows if r['standing'] == 'named only' and r['size'] != 'not_sized'}
        risks = next(x for x in self.content['open']['items'] if x['id'] == 'risks')
        listed = {'RSK-' + o.split('-')[1] for r in risks['table']['rows'] for o in day.OMARK.findall(' '.join(r['cells']))}
        self.assertEqual(listed, named)

    def test_the_sentences_that_rest_on_a_comparison_still_hold(self):
        # "Any one of these, on its own, would push debt in 2056 above the goal."
        room = self.outs['goal-room']['value']
        for k in ('risk-03', 'risk-07', 'risk-04', 'risk-13', 'risk-05', 'risk-06', 'risk-08'):
            self.assertGreater(self.outs[k]['value'], room, k)
        # "Counted without the ... surpluses, debt in 2056 would be about ..., above the goal."
        self.assertGreater(self.outs['debt-2056-funds']['value'], self.outs['goal-100']['value'])
        # "Debt keeps rising at first ... then falls"; "the top fifth pays more"; "every fifth below the top comes out ahead".
        self.assertGreater(self.outs['debt-peak']['value'], self.outs['path-plan']['points'][0][1])
        self.assertGreater(self.outs['debt-peak']['value'], self.outs['debt-2056']['value'])
        self.assertLess(self.outs['hh-q5']['value'], 0)
        for q in ('hh-q1', 'hh-q2', 'hh-q3', 'hh-q4', 'f2'):
            self.assertGreater(self.outs[q]['value'], 0, q)
        # "The debt aim is missed": rewrite the box when the aim is met.
        self.assertGreater(self.outs["aim-miss"]["value"], 0)
        # "Most of the gap is two choices": education's booking and the guard's 1.29 points against the miss.
        self.assertGreater(self.outs['edu-debt']['value'] + 1.29, self.outs['aim-miss']['value'] / 2)

    def test_the_aim_and_its_miss_are_on_the_page(self):
        aim = self.outs['debt-2056']['value'] - 95
        self.assertIn(f'<span class="fig">{aim:.1f}</span>', self.plan)
        self.assertIn('still being worked out', self.plan)
        self.assertIn('id="open-ltc"', self.plan)
        self.assertIn('id="open-levels"', self.plan)

    def test_the_lead_leads_with_aims_and_holds(self):
        # Espen, December 9, lead session: the public pages lead with aims and outcomes, not benchmark jargon.
        top = ' '.join(self.content['lead'] + self.content['glance']['tiles'])
        for word in ('A2', 'B3', 'F2', 'aim-95', 'aim-miss', 'goal test', '95%'):
            self.assertNotIn(word, top)
        self.assertIn('rein in long-term debt and deficits', top)
        # "rein in long-term debt and deficits": debt falls from 2040 to 2056 and the deficit shrinks from 2030 (FY2029 is not fully priced).
        self.assertLess(self.outs['debt-2056']['value'], self.outs['debt-2040']['value'])
        self.assertLess(self.outs['deficit-2056']['value'], self.outs['deficit-2030']['value'])
        self.assertLess(self.outs['debt-2056']['value'], self.outs['debt-2056-law']['value'])
        # "still borrows every year": never claim a balanced budget; checked in every year of the booked path.
        rows = [r for r in csv.DictReader((brief.ROOT / 'models/data/whole-federal-budget.csv').read_text().splitlines())
                if r['scenario'] == 'booked_plan' and 2029 <= int(r['year']) <= 2056]
        self.assertTrue(rows)
        for r in rows:
            self.assertGreater(float(r['deficit_pct_gdp']), 0, r['year'])

    def test_every_figure_is_in_the_register(self):
        import json
        register = {e['n']: e for e in json.loads(self.files['claims.json'])['entries']}
        cited = {int(n) for n in re.findall(r'href="claims\.html#e(\d+)"', self.plan)}
        self.assertTrue(cited <= set(register))
        self.assertTrue(any('plan' in ' '.join(register[n]['used_in']) for n in cited))

    def test_linked_both_ways(self):
        self.assertIn('href="plan.html"', self.files['index.html'].decode())
        self.assertIn('href="plan.html"', self.files['toolkit.html'].decode())
        self.assertIn('href="index.html#scene-money"', self.plan)

    def test_no_official_scores(self):
        self.assertIn('not an official score', self.plan)
        self.assertEqual(day.banned_hits(re.sub(r'<[^>]+>', ' ', self.plan)), [])


if __name__ == '__main__':
    unittest.main()
