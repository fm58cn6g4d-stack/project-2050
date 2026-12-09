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

    def test_one_job_runs_in_list_order(self):
        steps = "@ first ~1\necho first >> order.txt\n@ long ~500\necho long >> order.txt\n"
        r = run(steps, self.build, "--jobs", "1", "--no-cache")
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(os.path.join(self.build, "order.txt")) as f:
            self.assertEqual(f.read().split(), ["first", "long"])
        self.assertNotEqual(run("@ a\necho a\n", self.build, "--jobs", "0").returncode, 0)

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


class CodeFingerprint(unittest.TestCase):
    """Any code file in the checkout, read by the step or not, is in every key; data files are not."""

    def test_code_edits_change_it_and_data_edits_do_not(self):
        import step_cache
        with tempfile.TemporaryDirectory() as repo, tempfile.TemporaryDirectory() as build:
            subprocess.run(["git", "init", "-q", repo], check=True)
            for name, text in (("a.py", "x = 1\n"), ("data.csv", "1\n")):
                with open(os.path.join(repo, name), "w") as f:
                    f.write(text)
            subprocess.run(["git", "-C", repo, "add", "."], check=True)
            os.environ["BUILD"] = build
            c = step_cache.Cache(os.path.join(build, "cache"))
            first = c._code_digest(repo)
            with open(os.path.join(repo, "data.csv"), "w") as f:
                f.write("2\n")
            self.assertEqual(c._code_digest(repo), first)
            with open(os.path.join(repo, "a.py"), "w") as f:
                f.write("x = 2\n")
            second = c._code_digest(repo)
            self.assertNotEqual(second, first)
            with open(os.path.join(repo, "new_helper.sh"), "w") as f:     # a new, untracked script counts too
                f.write("true\n")
            self.assertNotEqual(c._code_digest(repo), second)


class CacheImportsAndRefusals(unittest.TestCase):
    """An edited imported module is a miss even when Python read only its compiled .pyc; each refusal rule holds."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = self.tmp.name
        self.build, self.cache, self.src = (os.path.join(root, d) for d in ("build", "cache", "src"))
        for d in (self.build, self.src):
            os.makedirs(d)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        with open(os.path.join(self.src, name), "w") as f:
            f.write(textwrap.dedent(text))

    def go(self, steps, *args):
        tmpdir = os.path.join(self.tmp.name, "tmp")      # the runner's own temp folder, apart from src/
        os.makedirs(tmpdir, exist_ok=True)
        r = run(steps, self.build, "--cache-dir", self.cache, *args, env={"TMPDIR": tmpdir})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r

    def test_warm_pyc_import_is_a_dependency(self):
        self.write("helper.py", "VALUE = 1\n")
        self.write("step.py", "import sys; sys.path.insert(0, %r)\nimport helper\nprint('value', helper.VALUE)\n" % self.src)
        steps = f"@ s cache\npython3 {os.path.join(self.src, 'step.py')}\n"
        self.go(steps, "--no-cache")                      # compiles helper's .pyc
        self.assertTrue(os.listdir(os.path.join(self.src, "__pycache__")))
        self.assertIn("1 ran", self.go(steps).stderr)      # runs with the .pyc warm, and is recorded
        self.assertIn("0 ran, 1 from the cache", self.go(steps).stderr)
        self.write("helper.py", "VALUE = 22\n")            # the imported module changes: must run again
        r = self.go(steps)
        self.assertIn("1 ran, 0 from the cache", r.stderr)
        self.assertIn("value 22", r.stdout)

    def refused(self, body, setup=None):
        self.write("step.py", body)
        steps = f"@ s cache\npython3 {os.path.join(self.src, 'step.py')}\n"
        if setup:
            setup()
        self.go(steps)
        if setup:
            setup()
        r = self.go(steps)
        self.assertIn("1 ran, 0 from the cache", r.stderr)
        import json
        with open(os.path.join(self.cache, "notes.json")) as f:
            return json.load(f)["s"]

    def test_write_outside_build(self):
        why = self.refused("open(%r, 'w').write('x')\n" % os.path.join(self.src, "out.txt"))
        self.assertIn("outside $BUILD", why)

    def test_in_place_edit(self):
        f = os.path.join(self.build, "data.txt")
        def setup():
            with open(f, "w") as h:
                h.write("1")
        why = self.refused("t = open(%r).read()\nopen(%r, 'w').write(t + '1')\n" % (f, f), setup)
        self.assertIn("in place", why)

    def test_crash_without_exit_handlers(self):
        why = self.refused("import os\nprint('x', flush=True)\nos._exit(0)\n")
        self.assertIn("without its record", why)

    def test_network(self):
        why = self.refused("import socket\ntry:\n    socket.getaddrinfo('localhost', 80)\nexcept OSError:\n    pass\n")
        self.assertIn("socket", why)

    def test_child_without_the_watcher(self):
        why = self.refused("import subprocess, sys\nsubprocess.run([sys.executable, '-c', 'pass'], env={'PATH': '/usr/bin'})\n")
        self.assertIn("drops the watcher", why)


if __name__ == "__main__":
    unittest.main(verbosity=1)
