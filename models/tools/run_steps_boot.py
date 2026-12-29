#!/usr/bin/env python3
"""Runs run-all.sh's steps: in parallel where their order allows, and skipping a step whose inputs have not changed.

Role: the step runner behind `models/tools/run-all.sh` (the speed-up of the full rebuild and checks, December 9).
Status: current. Standard library only; the measurements behind it are in `models/tools/run-all-profile.md`.

The steps are read from standard input in run-all.sh's own format:

    @ name [after other-step ...] [cache]
    bash command lines

Each step's lines run in one `bash` with `set -euo pipefail`, in $BUILD, with the variables run-all.sh exports. A step
starts once every step it names after `after` has succeeded; the order of the list is itself a valid order (a step may
only name earlier steps), and `--jobs 1` runs the list one step at a time in exactly that order, as the script did
before. Each step's output is held and printed whole, in the list's order, so the log reads the same at any --jobs.
On the first failure no new step starts, the running ones are stopped, and the runner exits with the step's status.

A step marked `cache` may be skipped: see `step_cache.py` for what is recorded and when a recorded run is reused.
Options:
  --jobs N      steps at once (default: the cores, at most one per 3 GB of available memory; RUN_ALL_JOBS overrides);
                a new step also waits while less than 3 GB is free, so other work on the machine cannot starve it
  --no-cache    run every step (CI always does; see run-all.sh)
  --times FILE  write each step's seconds, peak memory and whether it ran or came from the cache, as CSV
"""
import argparse
import csv
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import step_cache  # noqa: E402

HEADER = re.compile(r"^@\s+(\S+)(.*)$")


def parse(text):
    """The steps, in order: [{name, after, cache, hint, script}]. Raises ValueError on a malformed list."""
    steps, names = [], set()
    for line in text.splitlines():
        m = HEADER.match(line)
        if m:
            name, rest = m.group(1), m.group(2).split()
            if name in names:
                raise ValueError(f"step {name} is listed twice")
            after, cache, hint, in_after = [], False, None, False
            for tok in rest:
                if tok == "after":
                    in_after = True
                elif tok == "cache":
                    cache, in_after = True, False
                elif tok.startswith("~"):
                    hint, in_after = float(tok[1:]), False
                elif in_after:
                    if tok not in names:
                        raise ValueError(f"step {name} runs after {tok}, which is not an earlier step")
                    after.append(tok)
                else:
                    raise ValueError(f"step {name}: unexpected {tok!r} in its header")
            steps.append({"name": name, "after": after, "cache": cache, "hint": hint, "lines": []})
            names.add(name)
        elif steps:
            steps[-1]["lines"].append(line)
        elif line.strip() and not line.lstrip().startswith("#"):
            raise ValueError(f"command before the first step: {line!r}")
    for s in steps:
        s["script"] = "\n".join(s["lines"]).strip() + "\n"
    return steps


def default_jobs():
    if os.environ.get("RUN_ALL_JOBS"):
        return max(1, int(os.environ["RUN_ALL_JOBS"]))
    cores = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else (os.cpu_count() or 1)
    try:
        with open("/proc/meminfo") as f:
            avail_kb = next(int(l.split()[1]) for l in f if l.startswith("MemAvailable:"))
        by_memory = max(1, avail_kb // STEP_MEMORY_KB)
    except (OSError, StopIteration, ValueError):
        by_memory = cores
    return max(1, min(cores, by_memory))


STEP_MEMORY_KB = 3 * 1024 * 1024     # the largest steps peak near 3 GB (run-all-profile.md)


def memory_for_one_more():
    """Whether another step fits in the memory free right now (checked before each start, since other work on the
    machine can take memory during the run). With no reading, assume it fits."""
    try:
        with open("/proc/meminfo") as f:
            return next(int(l.split()[1]) for l in f if l.startswith("MemAvailable:")) >= STEP_MEMORY_KB
    except (OSError, StopIteration, ValueError):
        return True


def critical_path(steps, seconds):
    """Each step's longest remaining chain of work: its own seconds (the last run's, else its ~hint, else 1) plus
    its slowest dependant's chain. The runner starts the longest chains first."""
    chain, children = {}, {s["name"]: [] for s in steps}
    for s in steps:
        for d in s["after"]:
            children[d].append(s["name"])
    for s in reversed(steps):
        n = s["name"]
        own = seconds.get(n, s["hint"] if s["hint"] is not None else 1.0)
        chain[n] = own + max((chain[c] for c in children[n]), default=0.0)
    return chain


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--cache-dir", default=os.environ.get("RUN_ALL_CACHE"))
    ap.add_argument("--times", default=None)
    a = ap.parse_args()
    steps = parse(sys.stdin.read())
    if a.jobs is not None and a.jobs < 1:
        ap.error("--jobs must be 1 or more")
    jobs = a.jobs or default_jobs()
    cache = None if (a.no_cache or not a.cache_dir) else step_cache.Cache(a.cache_dir)
    order = {s["name"]: i for i, s in enumerate(steps)}
    prio = critical_path(steps, cache.last_seconds() if cache else {})
    pending = list(steps)
    running = {}            # pid -> (name, start, logfile, record, Popen)
    done = {}               # name -> {status, out, seconds, rss_mb, source}
    printed = 0
    failed = None
    t0 = time.time()
    tmp = tempfile.mkdtemp(prefix="run-all-")

    def flush_output():
        nonlocal printed
        while printed < len(steps) and steps[printed]["name"] in done:
            sys.stdout.write(done[steps[printed]["name"]]["out"])
            printed += 1
        sys.stdout.flush()

    def start(s):
        hit = cache.lookup(s) if cache else None
        if hit is not None:
            done[s["name"]] = {"status": 0, "out": hit["out"], "seconds": 0.0, "rss_mb": 0, "source": "cache"}
            return
        log = open(os.path.join(tmp, s["name"] + ".log"), "w+b")
        env = dict(os.environ)
        record = cache.recorder(s, env) if (cache and s["cache"]) else None
        p = subprocess.Popen(["bash", "-c", "set +e\n" + s["script"] + "\ntrue\n"], stdout=log,
                             stderr=subprocess.STDOUT, env=env, start_new_session=True)
        running[p.pid] = (s["name"], time.time(), log, record, p)   # keep p: a dropped Popen is reaped by subprocess

    def stop(signum, _frame):             # Ctrl-C or a closed pipe: stop the steps too, not only the runner
        for p2 in list(running):
            try:
                os.killpg(p2, signal.SIGTERM)
            except ProcessLookupError:
                pass
        print(f"run-all: stopped by signal {signum}; the running steps were stopped.", file=sys.stderr, flush=True)
        os._exit(128 + signum)

    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGPIPE):
        signal.signal(sig, stop)

    while True:
        if failed is None:
            ready = [s for s in pending if all(done.get(d, {}).get("status") == 0 for d in s["after"])]
            # one at a time: exactly the list's order (as the old script ran); else the longest chain first
            ready.sort(key=(lambda s: order[s["name"]]) if jobs == 1 else (lambda s: (-prio[s["name"]], order[s["name"]])))
            served = False
            for s in ready:
                if len(running) >= jobs or (running and not memory_for_one_more()):
                    break
                pending.remove(s)
                start(s)
                served |= s["name"] in done
            flush_output()
            if served:
                continue                     # a cached step may have made others ready
        if not running:
            if pending and failed is None:
                failed = ("(order)", 1)
                print("run-all: steps that can never start: " + ", ".join(s["name"] for s in pending), flush=True)
            break
        pid, status, ru = os.wait4(-1, 0)
        if pid not in running:
            continue
        name, st, log, record, proc = running.pop(pid)
        code = os.waitstatus_to_exitcode(status)
        proc.returncode = code
        log.seek(0)
        text = log.read().decode("utf-8", "replace")
        log.close()
        sec = time.time() - st
        done[name] = {"status": code, "out": text, "seconds": sec, "rss_mb": ru.ru_maxrss // 1024, "source": "ran"}
        if code == 0 and record is not None:
            cache.store(record, text, sec)
        elif record is not None:
            shutil.rmtree(record["trace"], ignore_errors=True)
        if code != 0 and failed is None:
            failed = (name, code)
            for p2 in running:
                try:
                    os.killpg(p2, signal.SIGTERM)
                except ProcessLookupError:
                    pass

    if failed:
        flush_output()
        for s in steps[printed:]:            # every other finished step's output, in order; the rest never ran
            if s["name"] in done:
                sys.stdout.write(done[s["name"]]["out"])
        name, code = failed
        print(f"run-all: step {name} failed (exit {code}); no later step was started and the running ones were stopped.",
              flush=True)
    shutil.rmtree(tmp, ignore_errors=True)
    wall = time.time() - t0
    if a.times:
        with open(a.times, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["step", "after", "source", "seconds", "peak_rss_mb"])
            for s in steps:
                d = done.get(s["name"])
                if d:
                    w.writerow([s["name"], " ".join(s["after"]), d["source"], f"{d['seconds']:.2f}", d["rss_mb"]])
    if cache:
        cache.save_seconds({n: d["seconds"] for n, d in done.items() if d["source"] == "ran"})
    ran = sum(1 for d in done.values() if d["source"] == "ran")
    hits = len(done) - ran
    print(f"run-all: {len(done)} of {len(steps)} steps in {wall:.0f}s, {jobs} at once"
          + (f"; {ran} ran, {hits} from the cache" if cache else "; no cache"), file=sys.stderr, flush=True)
    sys.exit(failed[1] if failed else 0)


if __name__ == "__main__":
    main()
