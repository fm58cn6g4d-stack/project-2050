#!/usr/bin/env python3
"""Which checks a change needs: the fast path (quick checks, under a minute) or the full path (the common
rebuild, the drift check and every test, 15 minutes or more). Item 25 of the lead's list (DEC-2026-12-04-29).

A change takes the fast path only when every path it adds, edits, removes or renames passes all of these:
  1. it is not under .github/ (the checks and the merge gate themselves);
  2. it is not a generated output: not in merge-policy.json's generated_outputs and not a destination in
     models/tools/run-all.sh's OUT list (the files the drift check compares);
  3. the merge gate's own rule for it (merge-policy.json "rules", first match by agent_gate.match_rule) is one
     of FAST_RULES below: the document folders. models/, legacy/, the agent entry files and every other rule
     take the full path. The catch-all rule ("*", unlisted paths) is fast only for a .md or .txt document;
  4. it is not code (.py, .js, .sh and the like), not inside a tools/ folder and not a machine-read data file
     (.json, .csv and the like): the gate's rules do not say whether a data file feeds a generated output, so
     dossiers/**/provisions.json, evidence.json, agenda/agenda.csv and library/catalog.csv all go full;
  5. no code the full path runs reads it: the file's name, or its folder (two levels or more), is not a string
     in any tracked code file outside the code the fast path itself runs (models/registry/, library/*.py,
     .github/scripts/ and FAST_READERS). That catches charter/outcomes.md (the account explorer), the dossier
     specifications and cost chapters the booking tools read, and the fair-financing notes the booking checks
     compare with the model. charter/decisions.md goes fast: every check that reads it is in FAST_READERS.
Anything else, or any error while deciding, takes the full path. The full rebuild also runs on main after each
merge (.github/workflows/main-checks.yml), so a file this list misses is caught there, one merge later.

  check_path.py [--base REV] [--head REV] [--root DIR] [--github-output FILE] [--quiet]

Without --head the working tree is compared (tracked changes and untracked files) with the merge base of REV
(default origin/main): the local `run-checks.sh --fast` uses this and stops when the answer is "full". Exit
status: 0 fast, 1 full. With --github-output the answer is written as `mode=fast|full` and the exit status is 0.
In CI the copy of this script and of merge-policy.json from main decides, not the PR's copy (pr-checks.yml).
"""
import argparse
import fnmatch
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import agent_gate  # noqa: E402  (the gate's own policy loader and rule matcher)

# merge-policy.json rule patterns whose paths may take the fast path (subject to tests 4 and 5).
FAST_RULES = {
    "charter/PROGRESS.md", "charter/*", "agenda/*", "dossiers/*", "library/*", "public/*", "README.md",
}
CATCH_ALL = "*"
DOC_EXT = (".md", ".txt")
DATA_EXT = (".json", ".jsonl", ".csv", ".tsv", ".yaml", ".yml", ".toml", ".xlsx", ".xls", ".parquet", ".sqlite", ".db")
CODE_EXT = (".py", ".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx", ".sh", ".bash", ".ipynb", ".r", ".R", ".jl")
# Code the fast path runs itself: what it reads is checked there, so it does not force the full path.
FAST_CODE = ("models/registry/", ".github/scripts/")
# Checks outside those folders that the fast path also runs (run-checks.sh, "decision log readers"): the full
# path's readers of charter/decisions.md, none of which needs the rebuild. Keep the two lists in step.
FAST_READERS = (
    "models/bookings/test_decided_revenue.py",
    "models/bookings/test_decisions_cited.py",
    "models/tools/goal_cost.py",
    "models/tools/housing/test_housing.py",
)
# Files outside the document rules that only FAST_READERS read, so they may go fast (the lead's exception, December 4).
# models/bookings/decided-revenue-not-a-source.csv records decisions that book nothing; no model reads it, only
# test_decided_revenue.py. test_check_path.py fails if any other code starts naming it.
FAST_DATA = ("models/bookings/decided-revenue-not-a-source.csv",)
FAST_CODE_TOP = ("library/",)        # only the .py files directly in library/ (the catalog and fetch tools)
NOT_RUN = ("library/intake/",)       # uploaded originals: never executed
LITERAL = re.compile(r'"([^"\\\n]*(?:\\.[^"\\\n]*)*)"|\'([^\'\\\n]*(?:\\.[^\'\\\n]*)*)\'')
OUT_PAIR = re.compile(r"^\s*'[^'|]+\|([^'|]+)'\s*$")


def git(root, *args):
    r = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def parse_name_status(out):
    """Paths from `git diff --name-status -z`: both sides of a rename or copy."""
    fields, paths, i = out.split("\0"), [], 0
    while i < len(fields) and fields[i]:
        if fields[i][0] in "RC":
            paths += [fields[i + 1], fields[i + 2]]
            i += 3
        else:
            paths.append(fields[i + 1])
            i += 2
    return paths


def changed_paths(root, base, head=None):
    """Paths changed between the merge base of base and head (or the working tree, untracked files included)."""
    mb = git(root, "merge-base", base, head or "HEAD").strip()
    if head:
        return sorted(set(parse_name_status(git(root, "diff", "--name-status", "-z", "-M", mb, head))))
    paths = parse_name_status(git(root, "diff", "--name-status", "-z", "-M", mb))
    paths += [p for p in git(root, "ls-files", "-o", "--exclude-standard", "-z").split("\0") if p]
    return sorted(set(paths))


def generated_outputs(root):
    """Destinations of models/tools/run-all.sh's OUT list: every file the drift check compares."""
    try:
        with open(os.path.join(root, "models/tools/run-all.sh"), encoding="utf-8") as f:
            return {m.group(1) for line in f if (m := OUT_PAIR.match(line))}
    except OSError:
        return set()


def is_fast_code(path):
    if path.startswith(FAST_CODE) or path in FAST_READERS:
        return True
    return any(path.startswith(t) and "/" not in path[len(t):] and path.endswith(".py") for t in FAST_CODE_TOP)


def is_code(path):
    return path.endswith(CODE_EXT) or "/tools/" in f"/{path}"


class CodeIndex:
    """String literals in the code the full path may run, split into path components per line."""

    def __init__(self, root):
        self.lines = []     # (where, set of literals, list of components in order, list of glob literals)
        files = [p for p in git(root, "ls-files", "-z").split("\0") if p and is_code(p)
                 and p.endswith(CODE_EXT) and not is_fast_code(p) and not p.startswith(NOT_RUN)]
        for p in files:
            try:
                with open(os.path.join(root, p), encoding="utf-8", errors="replace") as f:
                    text = f.read()
            except OSError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                lits = [a or b for a, b in LITERAL.findall(line)]
                lits = [s for s in lits if s.strip()]
                if not lits:
                    continue
                comps = [c for s in lits for c in s.split("/") if c not in ("", ".", "..")]
                globs = [s for s in lits if any(ch in s for ch in "*?[")]
                self.lines.append((f"{p}:{n}", set(lits), comps, globs))

    def reader(self, path, folders=True):
        """Where the full path's code names `path`, its file name or (with `folders`) a folder of it; None if nowhere."""
        parts = path.split("/")
        name = parts[-1]
        dirs = [parts[:k] for k in range(len(parts) - 1, 1, -1)]  # folders at least two levels deep
        for where, lits, comps, globs in self.lines:
            for i, c in enumerate(comps):
                if c == name and _same_folder(comps[:i], parts[:-1]):
                    return where, f"names the file '{name}'"
            for d in (dirs if folders else []):
                tail = d[1:]          # the folder below the top level, e.g. ['care', 'tools'] for dossiers/care/tools
                if _ends_with_folder(comps, tail if len(tail) > 1 else d):
                    return where, f"names the folder '{'/'.join(d)}'"
            for g in globs:
                # Only a pattern anchored at a named top folder (dossiers/*/provisions.json); a bare '**/*' is
                # relative to a folder named elsewhere, which the folder test covers.
                if "/" in g and not any(ch in g.split("/")[0] for ch in "*?[") and fnmatch.fnmatch(path, g):
                    return where, f"globs '{g}'"
        return None


def _same_folder(before, folders):
    """Whether the literals before a file name on a line fit the file's own folders: nothing before it (a bare
    name, as in `if 'evidence.json' in files`), or a run of folder names that ends the file's folder path.
    `os.path.join(ROOT, "dossiers", "work", "6-cost.md")` names dossiers/work/6-cost.md, not dossiers/care's."""
    if not before:
        return True
    k = 0
    while k < min(len(before), len(folders)) and before[-1 - k] == folders[-1 - k]:
        k += 1
    return k > 0


def _ends_with_folder(comps, folder):
    """True when the line names `folder` itself (only patterns may follow it), so it may read any file in it.
    A line that goes on to a named file or subfolder (dossiers/care/tools/x.py) does not name dossiers/care."""
    n = len(folder)
    for i in range(len(comps) - n + 1):
        if comps[i:i + n] == folder and all(any(ch in c for ch in "*?[") for c in comps[i + n:]):
            return True
    return False


def decide(paths, root, policy, index=None):
    """('fast' | 'full', [(path, 'fast' | 'full', why)])."""
    outputs = generated_outputs(root)
    if not outputs:
        return "full", [("models/tools/run-all.sh", "full", "could not read the generated-output list")]
    reasons = []
    for p in paths:
        if p.startswith(".github/"):
            reasons.append((p, "full", "the checks and merge gate themselves (.github/)"))
            continue
        if agent_gate.is_generated(p, policy) or p in outputs:
            reasons.append((p, "full", "generated output (the drift check compares it)"))
            continue
        rule = agent_gate.match_rule(p, policy)
        pat = rule.get("pattern")
        if p in FAST_DATA:
            if index is None:
                index = CodeIndex(root)
            hit = index.reader(p, folders=False)   # by name, path or pattern: models/bookings is named for imports
            reasons.append((p, "full", f"read by the full checks: {hit[0]} {hit[1]}") if hit else
                           (p, "fast", "read only by the fast checks (FAST_DATA)"))
            continue
        if not (pat in FAST_RULES or (pat == CATCH_ALL and p.endswith(DOC_EXT))):
            reasons.append((p, "full", f"merge rule '{pat or 'unlisted'}' ({rule.get('why')}) is not a document rule"))
            continue
        if is_code(p):
            reasons.append((p, "full", "code, or inside a tools/ folder"))
            continue
        if p.lower().endswith(DATA_EXT):
            reasons.append((p, "full", "a data file: the merge rules do not say whether it feeds a generated output"))
            continue
        if index is None:
            index = CodeIndex(root)
        hit = index.reader(p)
        if hit:
            reasons.append((p, "full", f"read by the full checks: {hit[0]} {hit[1]}"))
            continue
        reasons.append((p, "fast", f"document under merge rule '{pat}'; no full-path code reads it"))
    mode = "fast" if paths and all(r[1] == "fast" for r in reasons) else "full"
    if not paths:
        reasons.append(("(no changes)", "full", "nothing changed against the base; the full path is the safe default"))
    return mode, reasons


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--head", help="compare this revision; without it, the working tree")
    ap.add_argument("--root", default=os.path.abspath(os.path.join(HERE, "..", "..")))
    ap.add_argument("--github-output", help="write mode=fast|full to this file and always exit 0")
    ap.add_argument("--quiet", action="store_true", help="print only the answer and the full-path reasons")
    args = ap.parse_args(argv)
    try:
        paths = changed_paths(args.root, args.base, args.head)
        mode, reasons = decide(paths, args.root, agent_gate.load_policy())
    except Exception as e:  # any doubt: full
        mode, reasons = "full", [("(error)", "full", f"could not decide: {e}")]
    print(f"Check path: {mode} ({len(reasons)} path(s) against {args.base})")
    for p, m, why in sorted(reasons, key=lambda r: r[1] != "full"):
        if m == "full" or not args.quiet:
            print(f"  {m:4}  {p}: {why}")
    if args.github_output:
        with open(args.github_output, "a", encoding="utf-8") as f:
            f.write(f"mode={mode}\n")
        return 0
    return 0 if mode == "fast" else 1


if __name__ == "__main__":
    sys.exit(main())
