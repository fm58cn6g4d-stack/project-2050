#!/usr/bin/env python3
"""Tests for check_path.py: which changes may take the fast checks. Standard library only.

  python3 .github/scripts/test_check_path.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import agent_gate  # noqa: E402
import check_path  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
POLICY = agent_gate.load_policy()
INDEX = check_path.CodeIndex(ROOT)


def mode(*paths):
    return check_path.decide(list(paths), ROOT, POLICY, INDEX)[0]


class RepositoryPaths(unittest.TestCase):
    """The real policy, the real run-all.sh and the real code."""

    def test_dossier_text_goes_fast(self):
        self.assertEqual(mode("dossiers/care/notes/test-only-note.md"), "fast")
        self.assertEqual(mode("dossiers/foundations/notes/fable-open-review.md", "charter/PROGRESS.md"), "fast")

    def test_board_and_standards_go_fast(self):
        self.assertEqual(mode("charter/PROGRESS.md"), "fast")
        self.assertEqual(mode("charter/STANDARDS.md"), "fast")

    def test_decision_log_goes_fast(self):
        # Every check that reads it is one the fast path runs (FAST_READERS).
        self.assertEqual(mode("charter/decisions.md", "charter/PROGRESS.md"), "fast")

    def test_not_a_source_list_goes_fast_and_only_its_test_reads_it(self):
        # The exception for this file under models/ holds only while no model or booking script but
        # test_decided_revenue.py reads it: the scan of every other code file must find no reader.
        p = "models/bookings/decided-revenue-not-a-source.csv"
        self.assertEqual(check_path.FAST_DATA, (p,))
        self.assertIsNone(INDEX.reader(p, folders=False))
        self.assertEqual(mode(p, "charter/decisions.md"), "fast")
        with open(os.path.join(ROOT, "models/bookings/test_decided_revenue.py")) as f:
            self.assertIn("decided-revenue-not-a-source.csv", f.read())

    def test_fast_readers_exist_and_are_run(self):
        with open(os.path.join(ROOT, ".github/scripts/run-checks.sh")) as f:
            script = f.read()
        for p in check_path.FAST_READERS:
            self.assertTrue(os.path.exists(os.path.join(ROOT, p)), p)
            self.assertIn(p, script, p)

    def test_models_go_full(self):
        self.assertEqual(mode("models/tools/goal_cost.py"), "full")
        self.assertEqual(mode("models/tools/budget/README-test-only.md"), "full")   # any file under models/

    def test_github_goes_full(self):
        self.assertEqual(mode(".github/workflows/pr-checks.yml"), "full")
        self.assertEqual(mode(".github/merge-policy.json"), "full")
        self.assertEqual(mode(".github/scripts/check_path.py"), "full")

    def test_provisions_evidence_inputs_catalog_agenda_go_full(self):
        for p in ("dossiers/home/provisions.json", "dossiers/care/evidence.json", "models/data/inputs/ledger-test.csv",
                  "library/catalog.csv", "agenda/agenda.csv", "dossiers/foundations/risk/risks.csv"):
            self.assertEqual(mode(p), "full", p)

    def test_generated_outputs_go_full(self):
        for p in ("models/data/goals.csv", "legacy/index/recovery-budget.md", "legacy/index/check-report.md",
                  "dossiers/foundations/fair-financing/notes/whole-federal-budget.md",   # run-all.sh OUT only
                  "models/tools/budget/MODEL-CARD.md"):
            self.assertEqual(mode(p), "full", p)

    def test_documents_the_full_checks_read_go_full(self):
        self.assertEqual(mode("charter/outcomes.md"), "full")        # the account explorer
        self.assertEqual(mode("dossiers/clean-power/6-cost.md"), "full")
        self.assertEqual(mode("dossiers/foundations/fair-financing/notes/test-only-note.md"), "full")  # folder read

    def test_code_and_tools_folders_go_full(self):
        self.assertEqual(mode("dossiers/foundations/notes/tools/test_only.py"), "full")
        self.assertEqual(mode("dossiers/care/tools/notes-test-only.md"), "full")

    def test_legacy_and_entry_files_go_full(self):
        for p in ("legacy/domains/domain-test-only.md", "legacy/sources/test-only.md", "AGENTS.md", "CLAUDE.md"):
            self.assertEqual(mode(p), "full", p)

    def test_unlisted_paths_fast_only_for_documents(self):
        self.assertEqual(mode(".claude/skills/sessions/SKILL.md"), "fast")
        self.assertEqual(mode("LICENSE"), "full")
        self.assertEqual(mode(".claude/settings.json"), "full")

    def test_one_full_path_makes_the_change_full(self):
        self.assertEqual(mode("dossiers/care/notes/test-only-note.md", "models/tools/goal_cost.py"), "full")

    def test_no_change_is_full(self):
        self.assertEqual(mode(), "full")

    def test_fast_rules_are_rules_in_the_policy(self):
        # A rule renamed in merge-policy.json must not silently widen or drop the fast path.
        patterns = {r["pattern"] for r in POLICY["rules"]}
        self.assertLessEqual(check_path.FAST_RULES, patterns)
        self.assertNotIn("models/*", check_path.FAST_RULES)
        self.assertNotIn("legacy/*", check_path.FAST_RULES)

    def test_generated_list_is_read(self):
        outs = check_path.generated_outputs(ROOT)
        self.assertIn("models/data/goals.csv", outs)
        self.assertGreater(len(outs), 40)


class CodeIndexMatching(unittest.TestCase):
    """How a code line counts as reading a path, on a small made-up repository."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.git("init", "-q")
        self.write("models/tools/reader.py", "\n".join([
            "A = os.path.join(ROOT, 'dossiers', 'work', '6-cost.md')",
            "B = ROOT / 'dossiers/alpha/notes'",
            "C = sorted((ROOT / 'dossiers' / 'beta').glob('*.md'))",
            "D = glob.glob('dossiers/*/plan.md')",
            "E = Path(x).rglob('**/*')",
            "if 'walked.md' in files: pass",
            "F = os.path.join(ROOT, 'dossiers', 'gamma', 'tools', 'x.py')",
        ]))
        self.write("models/registry/fast_reader.py", "X = 'dossiers/delta/read-by-fast.md'")
        self.git("add", "-A")
        self.index = check_path.CodeIndex(self.dir)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def git(self, *a):
        subprocess.run(["git", *a], cwd=self.dir, check=True, capture_output=True)

    def write(self, rel, text):
        os.makedirs(os.path.dirname(os.path.join(self.dir, rel)), exist_ok=True)
        with open(os.path.join(self.dir, rel), "w") as f:
            f.write(text + "\n")

    def read(self, path):
        return self.index.reader(path)

    def test_joined_path(self):
        self.assertIsNotNone(self.read("dossiers/work/6-cost.md"))
        self.assertIsNone(self.read("dossiers/care/6-cost.md"))      # same name, another folder

    def test_folder_read(self):
        self.assertIsNotNone(self.read("dossiers/alpha/notes/anything.md"))
        self.assertIsNotNone(self.read("dossiers/beta/anything.md"))   # a folder followed only by a pattern
        self.assertIsNone(self.read("dossiers/gamma/anything.md"))     # the line goes on to tools/x.py

    def test_anchored_glob(self):
        self.assertIsNotNone(self.read("dossiers/any/plan.md"))
        self.assertIsNone(self.read("dossiers/any/other.md"))          # '**/*' alone anchors nothing

    def test_bare_name(self):
        self.assertIsNotNone(self.read("dossiers/any/walked.md"))

    def test_code_the_fast_path_runs_is_not_scanned(self):
        self.assertIsNone(self.read("dossiers/delta/read-by-fast.md"))


class CommandLine(unittest.TestCase):
    """check_path.py against a branch and a working tree, as run-checks.sh --fast uses it."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        for a in (["init", "-q", "-b", "main"], ["config", "user.email", "t@example.com"], ["config", "user.name", "t"]):
            self.git(*a)
        self.write("models/tools/run-all.sh", "OUT=(\n  'goals.csv|models/data/goals.csv'\n)")
        self.write("dossiers/care/note.md", "text")
        self.git("add", "-A"); self.git("commit", "-qm", "base")
        self.git("checkout", "-qb", "work")

    def tearDown(self):
        shutil.rmtree(self.dir)

    def git(self, *a):
        subprocess.run(["git", *a], cwd=self.dir, check=True, capture_output=True)

    def write(self, rel, text):
        os.makedirs(os.path.dirname(os.path.join(self.dir, rel)), exist_ok=True)
        with open(os.path.join(self.dir, rel), "w") as f:
            f.write(text + "\n")

    def run_cli(self, *a):
        r = subprocess.run([sys.executable, os.path.join(HERE, "check_path.py"), "--root", self.dir, "--base", "main", *a],
                           capture_output=True, text=True)
        return r.returncode, r.stdout

    def test_working_tree(self):
        self.write("dossiers/care/note.md", "edited")
        self.assertEqual(self.run_cli()[0], 0)
        self.write("models/data/goals.csv", "goal,value")             # untracked generated output
        code, out = self.run_cli()
        self.assertEqual(code, 1)
        self.assertIn("generated output", out)

    def test_committed_head_and_github_output(self):
        self.write("dossiers/care/note.md", "edited"); self.git("commit", "-qam", "text")
        self.assertEqual(self.run_cli("--head", "work")[0], 0)
        self.write("models/tools/new.py", "x = 1"); self.git("add", "-A"); self.git("commit", "-qm", "code")
        gh = os.path.join(self.dir, "out.txt")
        code, _ = self.run_cli("--head", "work", "--github-output", gh)
        self.assertEqual(code, 0)
        with open(gh) as f:
            self.assertEqual(f.read(), "mode=full\n")

    def test_errors_choose_full(self):
        gh = os.path.join(self.dir, "out.txt")
        code, out = self.run_cli("--head", "no-such-branch", "--github-output", gh)
        self.assertEqual(code, 0)
        self.assertIn("could not decide", out)
        with open(gh) as f:
            self.assertEqual(f.read(), "mode=full\n")


if __name__ == "__main__":
    unittest.main()
