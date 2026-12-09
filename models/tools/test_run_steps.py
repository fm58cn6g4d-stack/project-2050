#!/usr/bin/env python3
"""Tests for run-all's step runner (`run_steps.py`) and step cache (`step_cache.py`).

Role: protects the parallel runner and the cache behind `models/tools/run-all.sh`. Status: current. Standard library
only; each test runs the runner on a small step list in a scratch folder. Run: python3 models/tools/test_run_steps.py
"""
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_steps  # noqa: E402


def run(steps, build, *args, env=None):
    e = dict(os.environ, BUILD=build, **(env or {}))
    e.pop("GITHUB_ACTIONS", None)
    return subprocess.run([sys.executable, os.path.join(HERE, "run_steps.py"), *args], input=textwrap.dedent(steps),
                          capture_output=True, text=True, cwd=build, env=e)


class Parse(unittest.TestCase):
    def test_header(self):
        s = run_steps.parse("@ a ~3\necho a\n@ b after a cache\necho b\n")
        self.assertEqual([(x["name"], x["after"], x["cache"], x["hint"]) for x in s],
                         [("a", [], False, 3.0), ("b", ["a"], True, None)])

    def test_only_earlier_steps(self):
        with self.assertRaises(ValueError):
            run_steps.parse("@ a after b\necho a\n@ b\necho b\n")
        with self.assertRaises(ValueError):
            run_steps.parse("@ a\n@ a\n")

    def test_run_all_list_parses(self):
        src = open(os.path.join(HERE, "run-all.sh"), encoding="utf-8").read()
        a = src.index("STEP_LIST=\"$(cat <<'STEPS'\n") + len("STEP_LIST=\"$(cat <<'STEPS'\n")
        steps = run_steps.parse(src[a:src.index("\nSTEPS\n)\"")])
        self.assertGreater(len(steps), 50)


class Runner(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.build = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_order_of_output_and_dependencies(self):
        steps = """\
        @ slow ~5
        sleep 0.4; echo slow > slow.txt; echo "1 slow"
        @ fast
        echo "2 fast"
        @ reader after slow
        cat slow.txt; echo "3 reader"
        """
        r = run(steps, self.build, "--jobs", "3", "--no-cache")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines(), ["1 slow", "2 fast", "slow", "3 reader"])

    def test_failure_stops_and_returns_the_status(self):
        steps = """\
        @ bad
        echo before; exit 7
        @ later after bad
        echo never
        @ other
        echo other
        """
        r = run(steps, self.build, "--jobs", "1", "--no-cache")
        self.assertEqual(r.returncode, 7)
        self.assertIn("before", r.stdout)
        self.assertNotIn("never", r.stdout)
        self.assertIn("step bad failed (exit 7)", r.stdout)

    def test_pipefail_inside_a_step(self):
        r = run("@ a\nfalse | tail -1\n", self.build, "--no-cache")
        self.assertNotEqual(r.returncode, 0)


class Cache(unittest.TestCase):
    """A cached step is reused only while every file it read is unchanged, and its outputs come back."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = self.tmp.name
        self.build, self.cache, self.src = (os.path.join(root, d) for d in ("build", "cache", "src"))
        for d in (self.build, self.src):
            os.makedirs(d)
        self.inp = os.path.join(self.src, "input.txt")
        with open(self.inp, "w") as f:
            f.write("one\n")
        self.script = os.path.join(self.src, "step.py")
        with open(self.script, "w") as f:
            f.write("import os, sys\n"
                    "extra = os.path.exists(sys.argv[2])\n"
                    "text = open(sys.argv[1]).read().strip() + (' +extra' if extra else '')\n"
                    "open('out.txt', 'w').write(text)\n"
                    "print('ran', text)\n")
        self.steps = f"@ s cache\npython3 {self.script} {self.inp} {os.path.join(self.src, 'extra.txt')}\n"

    def tearDown(self):
        self.tmp.cleanup()

    def go(self):
        for f in os.listdir(self.build):
            os.remove(os.path.join(self.build, f))
        r = run(self.steps, self.build, "--cache-dir", self.cache)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r, open(os.path.join(self.build, "out.txt")).read()

    def test_hit_miss_and_probe(self):
        r, out = self.go()
        self.assertIn("1 ran, 0 from the cache", r.stderr)
        r, out = self.go()                              # nothing changed: replayed, output file restored
        self.assertIn("0 ran, 1 from the cache", r.stderr)
        self.assertEqual((r.stdout.strip(), out), ("ran one", "one"))
        with open(self.inp, "w") as f:                 # an input changed: runs again
            f.write("two\n")
        r, out = self.go()
        self.assertEqual((r.stderr.count("1 ran"), out), (1, "two"))
        open(os.path.join(self.src, "extra.txt"), "w").close()   # a path it checked now exists: runs again
        r, out = self.go()
        self.assertEqual((r.stderr.count("1 ran"), out), (1, "two +extra"))
        os.remove(os.path.join(self.src, "extra.txt"))
        with open(self.inp, "w") as f:                 # back to the first input: the older record serves it
            f.write("one\n")
        r, out = self.go()
        self.assertEqual((r.stderr.count("0 ran"), out), (1, "one"))

    def test_no_cache_and_non_python(self):
        self.go()
        r = run(self.steps, self.build, "--cache-dir", self.cache, "--no-cache")
        self.assertIn("no cache", r.stderr)
        steps = f"@ n cache\npython3 -c \"import subprocess; subprocess.run(['true'])\"\n"
        run(steps, self.build, "--cache-dir", self.cache)
        r = run(steps, self.build, "--cache-dir", self.cache)
        self.assertIn("1 ran, 0 from the cache", r.stderr)   # it started a program the cache cannot see into


if __name__ == "__main__":
    unittest.main(verbosity=1)
