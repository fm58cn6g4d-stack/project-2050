#!/usr/bin/env bash
# PR checks for Project 2050: the common rebuild (dry run), a drift check and the focused test suites
# that run-all.sh does not already include. Standard-library Python 3.10+ and Node.js only.
# Usage (from the repo root): bash .github/scripts/run-checks.sh          # full: rebuild, drift check, every test
#                             bash .github/scripts/run-checks.sh --fast   # quick checks only, under a minute
# The full run passes --no-cache and --jobs N to models/tools/run-all.sh (see its header): its steps and the focused
# tests below share one pool of parallel steps, and outside CI a step whose inputs did not change since its last run
# comes from the cache (.run-all-cache/). CI never uses the cache. --no-cache runs everything.
# --fast first asks .github/scripts/check_path.py whether the change (against origin/main locally, against main
# in CI) may take the fast path, and stops when it may not: a change to model code or data, a generated output,
# .github/ or a document the full checks read needs the full run.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$ROOT"
LOG="${RUNNER_TEMP:-/tmp}/run-all.log"
FAST=0; ALL=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --fast) FAST=1 ;;
    --no-cache) ALL+=(--no-cache) ;;
    --jobs) ALL+=(--jobs "$2"); shift ;;
    --jobs=*) ALL+=(--jobs "${1#--jobs=}") ;;
    *) echo "usage: bash .github/scripts/run-checks.sh [--fast | --no-cache] [--jobs N]" >&2; exit 2 ;;
  esac
  shift
done

# The toolkit's frame (stage H step H2a, wired in by H2b): the card, parameter, results-header, run-log and
# versioning checks. In CI the checkout is the PR merged into main, so its first parent is main: the version
# comparison runs against it. Locally the check finds origin/main itself (fetch it first).
toolkit_checks() {
  echo "::group::toolkit checks (models/registry/toolkit_check.py and its tests)"
  python3 models/registry/test_toolkit_check.py
  python3 models/test_runlog.py
  if [ -n "${GITHUB_ACTIONS:-}" ] && git rev-parse -q --verify HEAD^2 >/dev/null; then
    python3 models/registry/toolkit_check.py --base "$(git rev-parse HEAD^1)" --require-base
  else
    python3 models/registry/toolkit_check.py
  fi
  echo "::endgroup::"
}

# The public site and the "state of the plan" brief (stage H steps H10 and H11): every page is what its builder
# writes from the committed model outputs and dossier passages, so a page cannot drift from the figures it reads.
# Under two seconds and no rebuild needed, so both paths run them (the fast path too: a dossier or decision-log
# edit that removes a cited passage fails here, not one merge later). A booking that moves a figure the pages
# show fails until the site is rebuilt: python3 models/tools/public-product/site/build_site.py, then commit.
# The browser check (site/browser_check.cjs) needs Playwright and stays a manual step before a release.
public_site_checks() {
  echo "::group::public site and brief (models/tools/public-product: build_site.py --check, build_brief.py --check and their tests)"
  local P=models/tools/public-product
  python3 $P/day/build_day.py --check
  python3 $P/brief/build_brief.py --check
  python3 $P/site/build_site.py --check || {
    echo "::error::public/site/ is not what its builder writes from the committed model outputs. Run: python3 models/tools/public-product/site/build_site.py, read the diff and commit public/site/."; exit 1; }
  python3 $P/day/test_day.py
  python3 $P/brief/test_brief.py
  python3 $P/site/test_site.py
  echo "::endgroup::"
}

no_tracked_changes() {
  if ! git diff --quiet; then
    echo "::error::A check modified tracked files:"; git diff --stat; exit 1
  fi
}

if [[ $FAST == 1 ]]; then
  START=$SECONDS
  echo "::group::path choice (.github/scripts/check_path.py)"
  if [ -n "${GITHUB_ACTIONS:-}" ] && git rev-parse -q --verify HEAD^2 >/dev/null; then
    CHOICE=(--base HEAD^1 --head HEAD)        # CI: the PR merged into main; its first parent is main
  else
    CHOICE=(--base "${FAST_BASE:-origin/main}")  # locally: the working tree against origin/main (fetch it first)
  fi
  if ! python3 .github/scripts/check_path.py "${CHOICE[@]}" --quiet; then
    echo "::error::This change needs the full checks (reasons above). Run: bash .github/scripts/run-checks.sh"
    exit 1
  fi
  echo "::endgroup::"

  echo "::group::registry, rules in force, library and document checks"
  python3 models/registry/check.py
  python3 models/registry/test_registry.py 2>&1 | tail -1
  python3 models/registry/test_restatement.py 2>&1 | tail -1
  if [ -f models/registry/rules_in_force.py ]; then
    python3 models/registry/test_rules_in_force.py 2>&1 | tail -1
    python3 models/registry/rules_in_force.py --check
    if [ -f charter/rules-in-force.md ]; then
      RIF="${RUNNER_TEMP:-/tmp}/rules-in-force.md"
      python3 models/registry/rules_in_force.py --out "$RIF"
      diff -q "$RIF" charter/rules-in-force.md >/dev/null || {
        echo "::error::charter/rules-in-force.md does not match charter/rules-in-force.csv and the decision log. Run the full checks with --write (bash models/tools/run-all.sh --write) or models/registry/rules_in_force.py --out charter/rules-in-force.md."; exit 1; }
      echo "rules-in-force.md matches its inputs."
    fi
  fi
  python3 library/test_fetch_public.py 2>&1 | tail -1
  python3 library/test_build_catalog.py 2>&1 | tail -1
  python3 models/tools/public-product/story/build_story.py --report
  echo "::endgroup::"

  # The checks that read the decision log, none of which needs the rebuild, so a decisions-only PR can go fast.
  # goal_cost.py --check reads the committed whole-federal budget: on the fast path no generated output changed.
  # The list is FAST_READERS in check_path.py; keep the two in step.
  echo "::group::decision log readers"
  python3 -W ignore::ResourceWarning models/bookings/test_decided_revenue.py 2>&1 | tail -1
  python3 -W ignore::ResourceWarning models/bookings/test_decisions_cited.py 2>&1 | tail -1
  python3 models/tools/goal_cost.py --check --budget models/data/whole-federal-budget.csv
  python3 -W ignore::ResourceWarning models/tools/housing/test_housing.py 2>&1 | tail -1
  echo "::endgroup::"

  echo "::group::merge gate and path choice tests"
  python3 .github/scripts/test_agent_gate.py
  python3 .github/scripts/test_check_path.py
  echo "::endgroup::"
  toolkit_checks
  public_site_checks
  no_tracked_changes
  echo "All fast checks passed in $((SECONDS - START))s. The full rebuild runs on main after the merge."
  exit 0
fi

# The focused tests run-all.sh does not include, as extra steps in its pool (models/tools/run-all.sh, STEP_LIST's
# format): each runs from the repository root, after the run-all steps whose files in build/ it reads.
FOCUSED="${RUNNER_TEMP:-/tmp}/run-checks-focused-$$.steps"
cat > "$FOCUSED" <<'STEPS'
@ focused-tests-header
echo "== focused tests not run by run-all.sh"
@ focused-fy2029-cash ~5
cd "$ROOT"; python3 -W ignore::ResourceWarning models/bookings/test_fy2029_cash.py
@ focused-family-financing after ledger fiscal-model ~1
cd "$ROOT"; python3 -W ignore::ResourceWarning models/tools/test_family_financing.py
@ focused-health-decision-analysis ~1
cd "$ROOT"; python3 -W ignore::ResourceWarning models/tools/health/test_decision_analysis.py
@ focused-strategic-analysis after ledger fiscal-model ~1
cd "$ROOT"; python3 -W ignore::ResourceWarning models/tools/strategic-review/test_analysis.py
@ focused-strategic-redesign after ledger fiscal-model carbon ~2
cd "$ROOT"; python3 -W ignore::ResourceWarning models/tools/strategic-review/test_redesign.py
@ focused-child-poverty ~1
cd "$ROOT"; python3 models/tools/child-poverty/run_validation.py --out "${RUNNER_TEMP:-/tmp}/child-poverty-validation"
@ focused-climate-portfolio after carbon ~70
cd "$ROOT"; python3 models/tools/climate-portfolio/test_packages.py
@ focused-immigration-dossier ~1
cd "$ROOT"; python3 dossiers/immigration/tools/test_immigration_model.py
@ focused-decisions-cited ~1
cd "$ROOT"; python3 -W ignore::ResourceWarning models/bookings/test_decisions_cited.py   # split from test_settlement_booking.py
@ focused-agent-gate ~7
cd "$ROOT"; python3 .github/scripts/test_agent_gate.py
@ focused-check-path ~3
cd "$ROOT"; python3 .github/scripts/test_check_path.py
@ focused-run-steps ~2
cd "$ROOT"; python3 -W ignore::ResourceWarning models/tools/test_run_steps.py 2>&1 | tail -1
STEPS

echo "::group::common rebuild (models/tools/run-all.sh, dry run) and the focused tests"
trap 'rm -f "$FOCUSED"' EXIT
RUN_ALL_EXTRA_STEPS="$FOCUSED" bash models/tools/run-all.sh ${ALL[@]+"${ALL[@]}"} | tee "$LOG"
echo "::endgroup::"

# run-all.sh compares every generated file with the committed copy. Any CHANGED or NEW line means the
# committed outputs no longer follow from the committed inputs and code.
if grep -E '^  (CHANGED|NEW) ' "$LOG"; then
  echo "::error::Generated model outputs (in models/data/, legacy/index/ and legacy/sources/) drift from their inputs. Run 'bash models/tools/run-all.sh --write', inspect the diff and commit it."
  exit 1
fi
echo "Drift check: every generated file matches its inputs."

toolkit_checks
public_site_checks
# Not run: models/tools/public-product/test_build.py stops by design when a pinned source changes
# ("review ... before advancing source_commit"); the public edition is deliberately not refreshed.

no_tracked_changes
echo "All checks passed."
