#!/usr/bin/env python3
"""Tests that the October story page stays retired (stage H step H10). `run-all.sh` still runs this file with
PUBLIC_STORY_REPORT_ONLY=1; the variable no longer changes anything. Status: retired, December 9, 2026."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_story as story  # noqa: E402


class Retired(unittest.TestCase):
    def test_the_repository_holds_no_october_page(self):
        self.assertEqual(story.problems(), [])

    def test_a_returning_page_is_caught(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'public/site').mkdir(parents=True)
            (root / 'public/site/story.html').write_text('<!doctype html>')
            p = story.problems(root)
            self.assertTrue(any('story.html is back' in x for x in p))
            self.assertTrue(any('has no builder' in x for x in p))


if __name__ == '__main__':
    unittest.main()
