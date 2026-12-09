"""run-all's step cache: skip a step whose every input is byte-for-byte what it was when the step last ran.

Role: used by `models/tools/run_steps.py` for the steps run-all.sh marks `cache`. Status: current.
Standard library only. The cache lives in a gitignored folder (run-all.sh: `.run-all-cache/` at the repository root).

**What is recorded.** While a cached step runs, every Python process in it loads `step_trace/sitecustomize.py`, which
notes each file it opens (imports included), each folder it lists, each path it checks and whether it existed, and
anything it cannot see into. When the step succeeds, its record keeps:
  * the step's own commands, the environment (less a few names that change with every shell), the Python version,
    today's date (UTC) and a fingerprint of every code file in the repository: any difference is a miss, so any
    code edit anywhere reruns every cached step (a wrong hit costs far more than a slow run);
  * the sha256 of every file read or checked, imported modules' sources included even when Python read only their
    compiled .pyc (the standard library aside: the Python version stands for it; installed packages are hashed), the
    names in every folder listed, and every checked path that did not exist;
  * the step's output text, and a copy of every file it left in $BUILD.
**When it is reused.** Only when all of the above match now. Then the output is replayed and the files are put back.
**When a step is never cached** (on any doubt, rebuild): it starts a program other than Python (node, git, a shell
tool), uses the network or a database, starts Python without its site hook, a process ends without its record (a
crash or os._exit), a watcher error, it writes a file outside $BUILD and the temporary folder that is still there at
the end, or it reads a file in $BUILD that existed before it started and that it also writes (an in-place edit). A
step whose commands use anything but Python and bash builtins is not marked `cache` in run-all.sh at all.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import sysconfig
import tempfile
import time

TRACE_SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "step_trace")
VOLATILE_ENV = {"_", "PWD", "OLDPWD", "SHLVL", "RUN_ALL_TRACE", "PYTHONPATH", "TERM", "COLUMNS", "LINES", "TMUX",
                "TMUX_PANE", "PROF_LOG", "SSH_CLIENT", "SSH_CONNECTION", "SSH_TTY", "WINDOWID", "STY",
                "RUN_ALL_JOBS", "RUN_ALL_EXTRA_STEPS"}
SKIP_PREFIXES = tuple(p.rstrip("/") + "/" for p in {sysconfig.get_paths()["stdlib"], sysconfig.get_paths()["platstdlib"],
                                                    "/dev", "/proc", "/sys"})
# Installed packages sit under the standard library's folder but change on their own: never skipped.
PACKAGES = tuple(p.rstrip("/") + "/" for p in {sysconfig.get_paths()["purelib"], sysconfig.get_paths()["platlib"]}) \
    + ("/site-packages/", "/dist-packages/")
KEEP = 3              # records kept per step
CODE_EXT = (".py", ".js", ".mjs", ".cjs", ".sh")
VERSION = "3"         # bump to drop every record (a change in what a record means)


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _listing(path):
    return hashlib.sha256("\0".join(sorted(os.listdir(path))).encode()).hexdigest()


class Cache:
    def __init__(self, folder):
        self.dir = os.path.abspath(folder)
        os.makedirs(os.path.join(self.dir, "steps"), exist_ok=True)
        self.build = os.path.abspath(os.environ["BUILD"])
        self.tmp = os.path.realpath(tempfile.gettempdir()).rstrip("/") + "/"
        self._hashes = {}
        self.code = self._code_digest()

    def _code_digest(self, where=None):
        """One fingerprint of every code file in the repository (.py, .js, .mjs, .cjs, .sh, tracked or new): part of
        every key, so any code edit anywhere reruns every cached step, whatever the trace saw it read. The lead's rule
        (#660): a wrong hit costs far more than a slow run. Outside a git checkout, no step is cached."""
        try:
            root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=where or os.path.dirname(TRACE_SITE),
                                  capture_output=True, text=True, check=True).stdout.strip()
            files = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
                                    *[f"*{e}" for e in CODE_EXT]], cwd=root, capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            return None
        h = hashlib.sha256()
        for rel in sorted(set(files.decode().split("\0")) - {""}):
            path = os.path.join(root, rel)
            h.update(rel.encode() + b"\0" + (self._file_hash(path) or "absent").encode() + b"\n")
        return h.hexdigest()

    # ---- the key that does not depend on files
    def _key(self, step, env):
        e = {k: v for k, v in env.items() if k not in VOLATILE_ENV}
        blob = json.dumps({"v": VERSION, "script": step["script"], "env": e, "python": sys.version,
                           "date": time.strftime("%Y-%m-%d", time.gmtime()), "code": self.code}, sort_keys=True)
        return hashlib.sha256(blob.encode()).hexdigest()

    def _file_hash(self, path):
        try:
            st = os.stat(path)
        except OSError:
            return None
        sig = (st.st_mtime_ns, st.st_size, st.st_ino, st.st_ctime_ns)
        got = self._hashes.get(path)
        if got and got[0] == sig:
            return got[1]
        h = _sha(path)
        self._hashes[path] = (sig, h)
        return h

    def _skip(self, p):
        if "/__pycache__/" in p or p.endswith(".pyc") or p.startswith(self.dir + "/"):
            return True                       # compiled files: the tracer records their sources instead
        if p.startswith(PACKAGES[:-2]) or any(x in p for x in PACKAGES[-2:]):
            return False
        return p.startswith(SKIP_PREFIXES)

    def _holds(self, dep):
        kind, path, val = dep
        if kind == "f":
            return os.path.isfile(path) and self._file_hash(path) == val
        if kind == "d":
            return os.path.isdir(path) and _listing(path) == val
        if kind == "x":
            return os.path.isdir(path)
        if kind == "m":
            return not os.path.lexists(path)
        return False

    # ---- lookup
    def lookup(self, step):
        if not step["cache"] or self.code is None:
            return None
        key = self._key(step, os.environ)
        folder = os.path.join(self.dir, "steps", step["name"])
        if not os.path.isdir(folder):
            return None
        for entry in sorted(os.listdir(folder), reverse=True):
            meta_path = os.path.join(folder, entry, "meta.json")
            try:
                with open(meta_path) as f:
                    meta = json.load(f)
            except (OSError, ValueError):
                continue
            if meta.get("key") != key:
                continue
            if not all(self._holds(d) for d in meta["deps"]):
                continue
            files = os.path.join(folder, entry, "files")
            for rel, sha in meta["outputs"].items():
                src, dst = os.path.join(files, rel), os.path.join(self.build, rel)
                if not os.path.isfile(src) or _sha(src) != sha:
                    break
            else:
                for rel in meta["outputs"]:
                    dst = os.path.join(self.build, rel)
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copyfile(os.path.join(files, rel), dst)
                return {"out": meta["out"], "seconds": meta["seconds"]}
        return None

    # ---- recording
    def recorder(self, step, env):
        trace = tempfile.mkdtemp(prefix="run-all-trace-")
        site, log = os.path.join(trace, "site"), os.path.join(trace, "log")
        os.makedirs(site), os.makedirs(log)
        shutil.copyfile(os.path.join(TRACE_SITE, "sitecustomize.py"), os.path.join(site, "sitecustomize.py"))
        rec = {"step": step, "trace": trace, "log": log, "key": self._key(step, env), "before": self._build_files()}
        env["RUN_ALL_TRACE"] = log
        env["PYTHONPATH"] = site + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
        return rec

    def _build_files(self):
        out = set()
        for d, _dirs, files in os.walk(self.build):
            for f in files:
                out.add(os.path.join(d, f))
        return out

    def _why_not(self, rec):
        """Reads the trace; returns (reason, None) when the step cannot be cached, else (None, (deps, outputs))."""
        reads, checks, missing, lists, writes = [], set(), set(), set(), set()
        files = sorted(os.listdir(rec["log"]))
        if not files:
            return "no Python process recorded", None
        for name in files:
            ended = False
            with open(os.path.join(rec["log"], name), encoding="utf-8") as f:
                for line in f:
                    try:
                        kind, path = json.loads(line)
                    except ValueError:
                        return f"unreadable trace line in {name}", None
                    if kind == "nocache":
                        return path, None
                    if kind == "end":
                        ended = True
                    elif kind == "r":
                        reads.append(path)
                    elif kind == "w":
                        writes.add(path)
                    elif kind == "st":
                        checks.add(path)
                    elif kind == "no":
                        missing.add(path)
                    elif kind == "ls":
                        lists.add(path)
            if not ended:
                return f"process {name[:-6]} ended without its record", None
        build = self.build.rstrip("/") + "/"
        outputs = {}
        for p in writes:
            if self._skip(p):
                continue
            if not os.path.exists(p):
                continue                                    # a temporary file, gone again
            if p.startswith(build):
                if p in rec["before"] and p in reads:
                    return f"edits {p} in place", None
                if os.path.isfile(p):
                    outputs[os.path.relpath(p, self.build)] = p
            elif not os.path.realpath(p).startswith(self.tmp) and not p.startswith(rec["trace"]):
                return f"writes {p}, outside $BUILD", None
        written = set(writes)
        deps = []
        for p in sorted(set(reads) | checks):
            if self._skip(p) or p.startswith(rec["trace"]) or (p in written and p not in rec["before"]):
                continue
            if os.path.isfile(p):
                deps.append(["f", p, self._file_hash(p)])
            elif os.path.isdir(p):
                deps.append(["x", p, None])
            else:
                deps.append(["m", p, None])                 # read, then removed by the step: it must be absent again
        for p in sorted(lists):
            if self._skip(p) or p.startswith(rec["trace"]):
                continue
            deps.append(["d", p, _listing(p)] if os.path.isdir(p) else ["m", p, None])
        for p in sorted(missing - set(reads) - checks - written):
            if not self._skip(p):
                deps.append(["m", p, None])
        return None, (deps, outputs)

    def store(self, rec, out_text, seconds):
        try:
            why, got = self._why_not(rec)
            name = rec["step"]["name"]
            if self.code is None:
                why = "no git checkout to fingerprint the code"
            if why:
                self._note(name, why)
                return
            deps, outputs = got
            folder = os.path.join(self.dir, "steps", name)
            entry = os.path.join(folder, time.strftime("%Y%m%dT%H%M%S") + f"-{os.getpid()}")
            os.makedirs(os.path.join(entry, "files"), exist_ok=True)
            sums = {}
            for rel, src in outputs.items():
                dst = os.path.join(entry, "files", rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(src, dst)
                sums[rel] = _sha(dst)
            with open(os.path.join(entry, "meta.json"), "w") as f:
                json.dump({"key": rec["key"], "deps": deps, "outputs": sums, "out": out_text,
                           "seconds": round(seconds, 2)}, f)
            for old in sorted(os.listdir(folder))[:-KEEP]:
                shutil.rmtree(os.path.join(folder, old), ignore_errors=True)
            self._note(name, None)
        finally:
            shutil.rmtree(rec["trace"], ignore_errors=True)

    def _note(self, name, why):
        """Why a marked step was not stored (or that it was), for `run_steps.py --explain`."""
        path = os.path.join(self.dir, "notes.json")
        try:
            with open(path) as f:
                notes = json.load(f)
        except (OSError, ValueError):
            notes = {}
        notes[name] = why or "stored"
        with open(path, "w") as f:
            json.dump(notes, f, indent=1, sort_keys=True)

    # ---- timings, for the scheduler's order
    def last_seconds(self):
        try:
            with open(os.path.join(self.dir, "seconds.json")) as f:
                return json.load(f)
        except (OSError, ValueError):
            return {}

    def save_seconds(self, seconds):
        s = self.last_seconds()
        s.update({k: round(v, 2) for k, v in seconds.items()})
        with open(os.path.join(self.dir, "seconds.json"), "w") as f:
            json.dump(s, f, indent=1, sort_keys=True)
