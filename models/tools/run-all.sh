#!/usr/bin/env bash
# Rebuild the common ledger/fiscal/calendar suite; independent poverty products have their own runners.
# Usage (from the repo root):   bash models/tools/run-all.sh          # rebuild, show a diff, do not overwrite
#                               bash models/tools/run-all.sh --write  # rebuild and copy outputs into place
#                               bash models/tools/run-all.sh --fetch  # also re-download CBO's data first
# Speed options (models/tools/run-all-profile.md has the measurements):
#   --jobs N    run up to N steps at once (default: the cores, at most one per 3 GB of free memory, checked again
#               before each step starts; RUN_ALL_JOBS=N does the same). --jobs 1 runs the steps one at a time in the
#               order below, as the script did before; --fetch always does.
#   --no-cache  run every step. Without it, a step marked `cache` below is skipped when every file it read last
#               time is byte-for-byte the same (models/tools/step_cache.py; the cache is .run-all-cache/, gitignored).
#               CI never uses the cache (GITHUB_ACTIONS set), and RUN_ALL_NO_CACHE=1 does the same as the flag.
#   --times F   write each step's seconds, peak memory and whether it ran or came from the cache to F (CSV).
# The steps are listed in STEP_LIST below, each with the steps whose files it reads (`after`), a rough time from the
# profile (`~seconds`, used to start the longest chains first) and `cache` where it may be skipped. A new step that
# reads a file another step writes in $BUILD must name that step after `after`: otherwise it may start too early and
# fail on a missing file or, worse, read a half-written one. `--jobs 1` sidesteps that while you check. Outputs and the logs are the same
# at any --jobs: each step's output is printed whole, in this order.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
TOOLS="$ROOT/models/tools"; DATA="$ROOT/models/data"; BUILD="$ROOT/build"
ENGINE="$TOOLS/budget/engine"   # the budget model's engine (stage H step H4); shims stay at the old paths
BOOKINGS="$ROOT/models/bookings"   # the plan's bookings, their checks and the dossier tools (step H4)
WRITE=0; FETCH=0; RUNNER=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --write) WRITE=1 ;;
    --fetch) FETCH=1 ;;
    --no-cache) RUNNER+=(--no-cache) ;;
    --jobs) RUNNER+=(--jobs "$2"); shift ;;
    --jobs=*) RUNNER+=(--jobs "${1#--jobs=}") ;;
    --times) RUNNER+=(--times "$2"); shift ;;
    *) echo "usage: bash models/tools/run-all.sh [--write] [--fetch] [--jobs N] [--no-cache] [--times FILE]" >&2; exit 2 ;;
  esac
  shift
done
if [[ -n "${GITHUB_ACTIONS:-}" || -n "${RUN_ALL_NO_CACHE:-}" || $FETCH == 1 ]]; then RUNNER+=(--no-cache); fi
# --fetch rewrites models/data/cbo/ in place, which other steps read: run the list one step at a time, in order.
if [[ $FETCH == 1 ]]; then RUNNER+=(--jobs 1); fi
export ROOT TOOLS DATA BUILD ENGINE BOOKINGS FETCH
export RUN_ALL_CACHE="${RUN_ALL_CACHE:-$ROOT/.run-all-cache}"

rm -rf "$BUILD"; mkdir -p "$BUILD"
cp "$ENGINE"/ledger-build.py "$TOOLS"/ledger-paths.py "$TOOLS"/ledger-make-md.py \
   "$ENGINE"/climate-integration.py "$ENGINE"/fiscal-data.py "$ENGINE"/fiscal-profiles.py "$TOOLS"/inputs.py "$TOOLS"/scenarios.py "$ENGINE"/fiscal-model.py "$TOOLS"/fiscal-make-md.py "$BUILD"/

cd "$BUILD"
STEP_LIST="$(cat <<'STEPS'
@ transportation ~1
echo "== 0. transportation";    python3 "$TOOLS"/transportation/test_moving_america.py --quiet
                                python3 "$TOOLS"/transportation/report.py --json "$BUILD"/moving-america.json >/dev/null
@ ledger-precision ~1
echo "== 0a. ledger precision"; python3 "$ENGINE"/test_ledger_rounding.py
@ demographics ~1
echo "== demographic reference data and newborn timing"
python3 -m unittest discover -s "$TOOLS/demographics"
@ fiscal-components ~1
echo "== 0b. fiscal components"; python3 "$ENGINE"/test_fiscal_components.py
@ ledger after transportation ~1
echo "== 1. ledger";            python3 ledger-build.py >/dev/null
@ paths after ledger ~1
echo "== 2. floor paths";       python3 ledger-paths.py >/dev/null
@ calendar after ledger ~4
echo "== 2a. scenario calendar"; python3 "$TOOLS/calendar/test_model.py"; python3 "$TOOLS/calendar/build.py"
@ votes after ledger paths ~8
echo "== 2b. vote simulation"; cp "$TOOLS"/votes-model.py "$BUILD"/; python3 votes-model.py
@ calendar-checks after ledger ~1
echo "== 2c. calendar checks"; python3 "$TOOLS"/test_calendar.py
@ d3 after ledger ~1
echo "== 4. D3 household test (the household model's d3.py; incidence.json for the budget-model readers)"
python3 "$TOOLS"/household/d3.py ledger.json incidence.json
@ household-tests after ledger ~45 cache
echo "== 4a. household model (tests, then results: the D3 report is models/tools/household/results.md)"
BUILD="$BUILD" python3 -W ignore::ResourceWarning "$TOOLS"/household/test_household.py 2>&1 | tail -1
@ household-results after ledger ~25 cache
python3 "$TOOLS"/household/run.py --ledger "$BUILD/ledger.json" --out "$BUILD/household" >/dev/null
echo "== 4b. child poverty in 2035 on the booked plan (OUT-01-T1, ledger WS-137): the committed note against the model"
python3 "$TOOLS"/household/poverty_2035.py --check
@ fiscal-baseline ~1
if [[ $FETCH == 1 ]]; then
  echo "== 5a. fetch CBO data";  python3 fiscal-data.py --fetch --cache "$DATA/cbo" --ledger "$DATA/budget/accounts/ledger.csv" --out "$BUILD/fiscal-baseline.csv"
else
  echo "== 5. fiscal baseline (outlays FY2010-2036 from the account ledger, R24.5)"; python3 fiscal-data.py --cache "$DATA/cbo" --ledger "$DATA/budget/accounts/ledger.csv" --out "$BUILD/fiscal-baseline.csv"
fi
@ ledger-baseline after transportation ledger fiscal-baseline ~1
echo "== 5c. zero-difference gate (R24.5): the baseline from the account ledger against CBO's category files, and the engine on both"
P2050_BUILD="$BUILD" python3 -W ignore::ResourceWarning "$ENGINE"/test_ledger_baseline.py 2>&1 | tail -1
@ budget-data ~2
echo "== 5b. budget data layer"; python3 -W ignore::ResourceWarning "$TOOLS"/budget/test_data.py 2>&1 | tail -1
@ fiscal-model after ledger fiscal-baseline ~1
echo "== 6. fiscal model";      python3 fiscal-model.py --baseline "$BUILD/fiscal-baseline.csv" > fiscal-model.log; head -1 fiscal-model.log
@ climate-integration-test after fiscal-model ~1
python3 "$ENGINE"/test_climate_integration.py
@ booking-mr6 after ledger fiscal-model ~1
echo "== 6. MR6 booking check (transportation offset on the general fund)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_mr6.py 2>&1 | tail -1
@ booking-counting after ledger ~1
echo "== 6. counting inputs check (board 0q, DEC-2026-11-12-08: Moving America timing, C35, DEM-11, the offset rate)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_counting.py 2>&1 | tail -1
@ booking-health after ledger fiscal-model ~23 cache
echo "== 6. health booking check (care review F-4: the plan on the dossier's fiscal-year path)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_health.py 2>&1 | tail -1
@ booking-care after ledger ~1
echo "== 6. care booking check (care B-D review F-3: parts B-D on the dossier's fiscal-year path)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_care.py 2>&1 | tail -1
@ provisions after ledger fiscal-model ~1
echo "== 6a. provision specs (budget B3)"; python3 -W ignore::ResourceWarning "$TOOLS"/budget/test_provisions.py 2>&1 | tail -1
python3 "$TOOLS"/budget/provisions_report.py --ledger "$BUILD/ledger.json" --out "$BUILD/budget-provisions.md"
@ carbon after ledger ~2
echo "== 6b. carbon model";    (cd "$TOOLS"/carbon && node cfd-tests.js >/dev/null) || { echo "carbon model checks failed: run node models/tools/carbon/cfd-tests.js"; exit 1; }
                                cp "$TOOLS"/carbon-model.py "$BUILD"/; python3 carbon-model.py
@ energy ~5
echo "== 6b2. energy and climate model (MOD-energy: tests, then results)"
python3 "$TOOLS"/energy/test_energy.py | tail -1
python3 "$TOOLS"/energy/run.py --out "$BUILD/energy"
@ funds after transportation ledger fiscal-model ~1
echo "== 6c. dedicated funds";  cp "$ENGINE"/funds-model.py "$BUILD"/; python3 funds-model.py
BUILD="$BUILD" python3 -W ignore::ResourceWarning "$ENGINE"/test_funds_model.py 2>&1 | tail -1
@ markdown after transportation ledger paths fiscal-baseline fiscal-model funds ~1
# The ledger and long-term markdown quote the funds model's Social Security shares (funds.json), so they run after it
echo "== 6c2. ledger and long-term markdown"; python3 ledger-make-md.py >/dev/null
python3 fiscal-make-md.py --baseline "$BUILD/fiscal-baseline.csv" >/dev/null
@ surge after ledger ~1
echo "== 6d. surge funding";  python3 "$BOOKINGS"/test_capacity_funding.py
                               cp "$BOOKINGS"/capacity-funding.py "$BUILD"/; python3 capacity-funding.py
@ democratic-renewal-tools ~4
echo "== 6d2. democratic renewal cost and pace tools (sections 6 and 7; review C-6)"
python3 -B -W ignore::ResourceWarning "$BOOKINGS"/test_democratic_renewal.py 2>&1 | tail -1
@ benchmarks after ledger funds ~1
echo "== 6e. budget benchmarks and model card (budget B4)"
P2050_BUILD="$BUILD" python3 -W ignore::ResourceWarning "$TOOLS"/budget/test_benchmarks.py 2>&1 | tail -1
@ budget-run-tests ~1
echo "== 6e2. the budget model's one command (MOD-budget, stage H step H4: tests, then the three reference results)"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/test_run.py 2>&1 | tail -1
@ budget-runs after transportation ledger fiscal-baseline fiscal-model funds ~1
for r in current-law cbo-2024-mandatory-2 plan; do
  python3 -W ignore::ResourceWarning "$TOOLS"/budget/run.py --reform "$TOOLS/budget/reforms/$r.json" --from-build "$BUILD" --out "$BUILD/budget-run/$r" >/dev/null
done
@ health-coverage ~2
echo "== 6f. health coverage model (tests, then results and model card)"
python3 -W ignore::ResourceWarning "$TOOLS"/health-coverage/test_model.py 2>&1 | tail -1
python3 "$TOOLS"/health-coverage/model.py --out "$BUILD/health-coverage"
@ immigration ~1
echo "== 6g. immigration model (tests, then results; the dossier's tools/ are wrappers, step H6)"
python3 -W ignore::ResourceWarning "$TOOLS"/immigration/test_immigration.py 2>&1 | tail -1
python3 -W ignore::ResourceWarning "$TOOLS"/immigration/immigration_run.py --out "$BUILD/immigration"
@ housing ~1
echo "== 6h. housing model (tests, then results; step H7)"
python3 -W ignore::ResourceWarning "$TOOLS"/housing/test_housing.py 2>&1 | tail -1
python3 -W ignore::ResourceWarning "$TOOLS"/housing/housing_run.py --out "$BUILD/housing"
@ delivery ~9
echo "== 6i. delivery-capacity model (MOD-delivery, all five stages: tests, then results)"
python3 -W ignore::ResourceWarning "$TOOLS"/delivery/test_delivery.py 2>&1 | tail -1
python3 "$TOOLS"/delivery/build_paths.py --check || { echo "delivery: build_paths.csv is stale"; exit 1; }
python3 "$TOOLS"/delivery/findings_tables.py --check || { echo "delivery: the findings note's generated tables are stale"; exit 1; }
python3 -W ignore::ResourceWarning "$TOOLS"/delivery/delivery_run.py --out "$BUILD/delivery"
@ grid-files ~1
echo "== 6i1. grid simulator (MOD-grid, exploratory: checks of its inputs, labels and page code; it books nothing)"
python3 "$TOOLS"/grid/tests/test_files.py 2>&1 | tail -1
@ population-files ~1
echo "== 6i1b. county population model (MOD-population, exploratory: checks of its inputs; it books nothing)"
python3 "$TOOLS"/population/test_files.py 2>&1 | tail -1
@ baaja ~1
echo "== 6i2. BAAJA capacity paths (MOD-energy engine runs with MOD-delivery 0.9.0's staffing paths; a scenario, books nothing)"
python3 "$TOOLS"/energy/baaja_run.py --check || exit 1
@ dashboard after ledger paths calendar ~1
echo "== 7. dashboard data";   python3 "$TOOLS"/dashboard-data.py >/dev/null
@ consistency after ledger paths d3 fiscal-model surge ~1
echo "== 8. consistency check"; cp "$TOOLS"/check-project.py "$ENGINE"/window.py "$BUILD"/; python3 check-project.py
@ fiscal-recovery after transportation ledger fiscal-model ~3
echo "== 8b. education adoption and recovery bridge"
python3 "$TOOLS"/fiscal-recovery/model.py --output-dir "$BUILD"
python3 -W ignore::ResourceWarning "$TOOLS"/fiscal-recovery/test_model.py
@ recovery-budget after transportation ledger fiscal-model ~3
echo "== 8c. total-federal Recovery and Solvency budget (exploratory)"
python3 -W ignore::ResourceWarning "$TOOLS"/recovery-budget/model.py --output-dir "$BUILD" > "$BUILD/recovery-budget.log"
python3 -W ignore::ResourceWarning "$TOOLS"/recovery-budget/test_model.py
@ whole-federal after recovery-budget ~1
echo "== 8c. whole federal budget reporting (current law, booked plan and change; interest included)"
python3 "$TOOLS"/whole_federal_report.py --input "$BUILD/recovery-budget.json" --out-dir "$BUILD"
python3 "$TOOLS"/test_whole_federal_report.py
@ goal-cost after whole-federal ~1
echo "== 8c. debt account and the cost-to-the-goals line (DEC-2026-12-03-02: a PR that moves booked debt adds its row to models/data/debt-account.csv)"
P2050_BUDGET_CSV="$BUILD/whole-federal-budget.csv" python3 "$TOOLS"/test_goal_cost.py 2>&1 | tail -1
python3 "$TOOLS"/goal_cost.py --check --budget "$BUILD/whole-federal-budget.csv"
@ booking-secure-floor after ledger recovery-budget ~2
echo "== 8c. secure floor booking check (review step 7: FAM-1, INC-1 to 5, the leave step, Social Security as decided)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_secure_floor.py 2>&1 | tail -1
@ booking-b3-guard after ledger ~21 cache
echo "== 8c. B3 guard booking check (R07-R17 stage 2 batch 10, DEC-2026-12-08-05: INC-1U and INC1U equal the household rule)"; python3 -W ignore::ResourceWarning "$BOOKINGS"/b3_guard_booking.py --check 2>&1 | tail -1
@ booking-immigration after ledger ~1
echo "== 8c. immigration booking check (review step 5: IMM-1 as components, E-Verify revenue and the H-1B offset apart, USCIS shares out)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_immigration.py 2>&1 | tail -1
@ booking-clean-power after fiscal-model ~1
echo "== 8c. clean power booking check (memo 1 B, CLI-10, CLI-5H, CLI-11, the standard's payments, the transition share from FY2040)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_clean_power.py 2>&1 | tail -1

@ booking-work after transportation ledger fiscal-model ~1
echo "== 8c. work booking check (the floor, the credit, apprenticeship, service, UI, wage insurance, the measure; three revenue rows; Social Security's payroll offset)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_work.py 2>&1 | tail -1

@ booking-education after ledger recovery-budget ~1
echo "== 8c. education booking check (stage I step I-4: the fund's IDEA, Title I and staff paths; EDU-5.02, 5.04, 5.05, 5.06, EDU-6, EDU-8, EDU-10.03)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_education.py 2>&1 | tail -1

@ booking-democratic-renewal after ledger recovery-budget ~4
echo "== 8c. democratic renewal booking check (the library line, legal aid, D4 option B's two timing rows; CRT-P1, CAP-8, CAP-7 and CAP-7S labels)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_democratic_renewal.py 2>&1 | tail -1
@ booking-settlement after transportation ledger fiscal-model ~40 cache
echo "== 8c. financing settlement booking check (stage G steps 7 and 12: settlement.json, its paths and D3 rows; G24 B booked, the general fund closes FY2035 and FY2039-56)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_settlement_booking.py 2>&1 | tail -1
@ decided-revenue ~1
echo "== 8c1. decided revenue booked (DEC-2026-11-28-01: every stage G revenue decision in decided-revenue.csv or decided-revenue-not-a-source.csv, each booked one in the settlement)"; python3 -W ignore::ResourceWarning "$BOOKINGS"/test_decided_revenue.py 2>&1 | tail -1
@ booking-fiscal-path after transportation ledger fiscal-model ~77 cache
echo "== 8c2. fiscal path review checks (stage G step 8a: the debt goals and the dynamic layer)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_path.py 2>&1 | tail -1
@ rules-of-thumb after transportation ledger fiscal-model ~1
echo "== 8c2a. debt rules of thumb (what a cost adds to FY2056 debt, for decision sheets; from the booked path)"
python3 "$TOOLS"/goal_cost.py --rules-out "$BUILD/debt-rules-of-thumb.csv"
@ booking-cli1-tail after transportation ledger fiscal-model ~1
echo "== 8c3. CLI-1 tail check (stage G step 9: the clean-energy credits after FY2039 against the decided step-down)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_cli1_tail.py 2>&1 | tail -1
@ booking-revision after transportation ledger fiscal-model ~47 cache
echo "== 8c4. fiscal path revision checks (stage G step 9: G23's debt goals, G24's mixes, D3 in FY2040 and FY2050, take-home)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_revision.py 2>&1 | tail -1
@ booking-take-home after transportation ledger fiscal-model ~47 cache
echo "== 8c4a. take-home views (R05/R06: the Gemini review's VAT scaling, Q1-Q4, the employer side and FAM-1)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_take_home_views.py 2>&1 | tail -1

@ booking-health-trust-fund after transportation ledger fiscal-model ~35 cache
echo "== 8c5. health fund note check (stage G step 11: the account's note is what health_trust_fund.py builds from the booked case)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_health_trust_fund.py 2>&1 | tail -1
@ booking-household-reconciliation after transportation ledger fiscal-model ~23 cache
echo "== 8c5a. household reconciliation (R04: every booked line against D3, the omitted lines added)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_household_reconciliation.py 2>&1 | tail -1
@ booking-household-distribution after transportation ledger fiscal-model ~43 cache
echo "== 8c5b. household distribution (R05/R06: earnings, cash and resources by fifth; winners and losers by kind of household; years)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_household_distribution.py 2>&1 | tail -1
@ goals after recovery-budget whole-federal booking-household-reconciliation booking-household-distribution ~1
echo "== 8c5c. the goals in one table (the merge gate's headline list reads the committed copy; after the household notes' own checks, so it never reads a stale note)"
python3 "$TOOLS"/goal_cost.py --goals-out "$BUILD/goals.csv" --budget "$BUILD/whole-federal-budget.csv" --recovery "$BUILD/recovery-budget.json"
@ full-run after booking-household-distribution goals ~75
echo "== 8c5d. the scenario app's full run (round 3 step 7): full_run.py end to end; no edits gives the booked goals"
BUILD="$BUILD" python3 -W ignore::ResourceWarning "$TOOLS"/budget/scenario-app/test_full_run.py 2>&1 | tail -1

@ booking-health-financing after ledger recovery-budget ~15 cache
echo "== 8c. health financing booking check (package E, unified contribution: DEC-2026-11-15-05 to -29)"; BUILD="$BUILD" python3 -W ignore::ResourceWarning "$BOOKINGS"/test_fiscal_health_financing.py 2>&1 | tail -1

@ story ~2
echo "== 8d. public story page (claim register and generated page)"
# Fails if the story's own content changed without a rebuild; only reports a cited source passage that moved.
python3 "$TOOLS"/public-product/story/build_story.py --report
PUBLIC_STORY_REPORT_ONLY=1 python3 "$TOOLS"/public-product/story/test_story.py 2>&1 | tail -1

@ registry ~3
echo "== 8e. registry (agenda, library catalog, charter IDs, evidence and provisions, references)"
python3 "$ROOT"/models/registry/check.py
python3 "$ROOT"/models/registry/test_registry.py 2>&1 | tail -1
@ rules-in-force ~1
echo "== 8e1. rules in force (the decisions that govern now, on one page; a rule may not rest on a replaced decision)"
python3 "$ROOT"/models/registry/test_rules_in_force.py 2>&1 | tail -1
python3 "$ROOT"/models/registry/rules_in_force.py --out "$BUILD/rules-in-force.md"
@ restatement-and-library ~2
# Restatement check (charter/PLAN.md 4): a report, never a failure. Lists what each legacy file a dossier
# replaces says that the dossier no longer does (models/registry/restatement.py; maps in dossiers/**/restatement.json).
python3 "$ROOT"/models/registry/test_restatement.py 2>&1 | tail -1
python3 "$ROOT"/models/registry/restatement.py --all || true
python3 "$ROOT"/library/test_fetch_public.py 2>&1 | tail -1
python3 "$ROOT"/library/test_build_catalog.py 2>&1 | tail -1

@ climate-integration-report after d3 fiscal-model recovery-budget ~1
python3 "$TOOLS"/climate-integration-report.py

@ assumptions-page ~1
echo "== 8f. budget assumptions page (from models/data/budget/assumptions.csv)"
python3 "$TOOLS"/budget/assumptions_page.py --out "$BUILD/budget-assumptions.md" >/dev/null

@ viewer after fiscal-model ~2
echo "== 8g. fiscal viewer (B5): tests, then the page from this run's fiscal-model.json"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/viewer/test_viewer.py 2>&1 | tail -1
python3 "$TOOLS"/budget/viewer/build_viewer.py --model "$BUILD/fiscal-model.json" --out "$BUILD/fiscal-viewer.html" --snapshot-out "$BUILD/viewer-snapshot.json" >/dev/null

@ accounts after recovery-budget ~11
echo "== 8h. account ledger and explorer (R24.2): this run's plan audit, then the page from that ledger, then the tests"
python3 "$TOOLS"/budget/accounts/build_ledger.py --audit "$BUILD/recovery-budget-audit.csv" --out "$BUILD/accounts"
P2050_LEDGER_DIR="$BUILD/accounts" python3 "$TOOLS"/budget/accounts/build_explorer.py --out "$BUILD/account-explorer.html"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/accounts/test_ledger.py 2>&1 | tail -1
@ insights ~4
echo "== 8h2. account trajectory insights (R24): the note's generated blocks against the committed ledger"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/accounts/test_insights.py 2>&1 | tail -1
echo "== 8h2b. existing program stances (WS-044): program-stances.csv, priced from the committed ledger"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/accounts/test_stances.py 2>&1 | tail -1
@ scenario-app after recovery-budget whole-federal accounts ~3
echo "== 8h3. scenario app (R24.4a): the page from this run's ledger and whole budget, then its tests (the page's arithmetic under Node)"
P2050_LEDGER_DIR="$BUILD/accounts" python3 "$TOOLS"/budget/scenario-app/build_scenario_app.py --out "$BUILD/scenario-app.html" --budget "$BUILD/whole-federal-budget.csv" --audit "$BUILD/recovery-budget-audit.csv"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/scenario-app/test_scenario_app.py 2>&1 | tail -1
@ levers after accounts ~7
echo "== 8h3c. lever registry (scenario app round 3, step 1): levers.csv from this run's ledger and the booked sources, every rule checked, then its tests"
python3 -W ignore::ResourceWarning "$TOOLS"/budget/scenario-app/household_runs.py --check   # step 7: the household-model runs behind the per-unit figures
P2050_LEDGER_DIR="$BUILD/accounts" python3 "$TOOLS"/budget/scenario-app/levers.py --out "$BUILD/levers.csv"
P2050_LEDGER_DIR="$BUILD/accounts" python3 -W ignore::ResourceWarning "$TOOLS"/budget/scenario-app/test_levers.py 2>&1 | tail -1
echo "== 8h3d. top-income thresholds (round 3, step 8): top-income.csv from IRS Statistics of Income is current, the check against the booked lines, then its tests"
P2050_LEDGER_DIR="$BUILD/accounts" python3 "$TOOLS"/budget/scenario-app/top_income.py --check
P2050_LEDGER_DIR="$BUILD/accounts" python3 -W ignore::ResourceWarning "$TOOLS"/budget/scenario-app/test_top_income.py 2>&1 | tail -1
@ contract after transportation ledger fiscal-baseline fiscal-model funds recovery-budget whole-federal accounts scenario-app ~4
echo "== 8h3a. model-ledger contract (R24.3a, accounts/CONTRACT.md): manifest pins, the app-to-run.py round trip, decade sums"
P2050_BUILD="$BUILD" P2050_LEDGER_DIR="$BUILD/accounts" P2050_BUDGET_CSV="$BUILD/whole-federal-budget.csv" P2050_AUDIT_CSV="$BUILD/recovery-budget-audit.csv" python3 -W ignore::ResourceWarning "$TOOLS"/budget/accounts/test_contract.py 2>&1 | tail -1
@ receipts ~1
echo "== 8h5. receipts by source and the tax expenditure layer (R24.6): the committed files are current, then the checks"
python3 "$TOOLS"/budget/receipts/build_receipts.py --check
python3 -W ignore::ResourceWarning "$TOOLS"/budget/receipts/test_receipts.py 2>&1 | tail -1
@ indexation ~1
echo "== 8h3b. indexation list (every dollar amount in the provisions and whether its text ties it to prices; sizes RSK-11)"
python3 "$TOOLS"/test_indexation_list.py 2>&1 | tail -1
python3 "$TOOLS"/indexation_list.py --csv "$BUILD/indexation-list.csv" --page "$BUILD/indexation-list.md"
@ risk-register after recovery-budget whole-federal rules-of-thumb accounts ~2
echo "== 8h4. whole-plan risk register (Fable 2b stage 3): the register's checks, then the page, sized from the scenario app's cases and the debt rules of thumb"
python3 "$TOOLS"/test_risk_register.py 2>&1 | tail -1
P2050_LEDGER_DIR="$BUILD/accounts" python3 "$TOOLS"/risk_register.py --out "$BUILD/risk-register.md" --screen-out "$BUILD/state-of-the-plan.md" --rules "$BUILD/debt-rules-of-thumb.csv" --budget "$BUILD/whole-federal-budget.csv" --audit "$BUILD/recovery-budget-audit.csv" --recovery "$BUILD/recovery-budget.json"
STEPS
)"
# RUN_ALL_EXTRA_STEPS names a file of more steps in the same format, run in the same pool after this list's
# (.github/scripts/run-checks.sh passes its focused tests this way).
{
  printf '%s\n' "$STEP_LIST"
  if [[ -n "${RUN_ALL_EXTRA_STEPS:-}" ]]; then cat "$RUN_ALL_EXTRA_STEPS"; fi
} | python3 "$TOOLS"/run_steps.py ${RUNNER[@]+"${RUNNER[@]}"}

OUT=(
  'climate-ledger-integration.md|legacy/sources/climate-ledger-integration.md'
  'budget-assumptions.md|models/tools/budget/assumptions.md'
  'fiscal-viewer.html|models/tools/budget/viewer/fiscal-viewer.html'
  'viewer-snapshot.json|models/tools/budget/viewer/snapshot.json'
  'accounts/ledger.csv|models/data/budget/accounts/ledger.csv'
  'accounts/reconciliation.csv|models/data/budget/accounts/reconciliation.csv'
  'accounts/policy-layer.csv|models/data/budget/accounts/policy-layer.csv'
  'accounts/manifest.json|models/data/budget/accounts/manifest.json'
  'accounts/crosswalk-unmatched.csv|models/data/budget/accounts/crosswalk-unmatched.csv'
  'account-explorer.html|models/tools/budget/accounts/account-explorer.html'
  'scenario-app.html|models/tools/budget/scenario-app/scenario-app.html'
  'levers.csv|models/data/budget/scenario-app/levers.csv'
  'budget-provisions.md|models/tools/budget/provisions.md'
  'budget-benchmarks.md|models/tools/budget/benchmarks.md'
  'budget-benchmarks.json|models/tools/budget/benchmarks.json'
  'budget-model-card.md|models/tools/budget/MODEL-CARD.md'
  'budget-run/current-law/results.json|models/tools/budget/results/current-law.json'
  'budget-run/cbo-2024-mandatory-2/results.json|models/tools/budget/results/cbo-2024-mandatory-2.json'
  'budget-run/plan/results.json|models/tools/budget/results/plan.json'
  'energy/results.json|models/tools/energy/results.json'
  'energy/results.md|models/tools/energy/results.md'
  'household/results.json|models/tools/household/results.json'
  'household/results.md|models/tools/household/results.md'
  'health-coverage/results.json|models/tools/health-coverage/results.json'
  'health-coverage/results.md|models/tools/health-coverage/results.md'
  'health-coverage/MODEL-CARD.md|models/tools/health-coverage/MODEL-CARD.md'
  'immigration/results.json|models/tools/immigration/results.json'
  'delivery/results.json|models/tools/delivery/results.json'
  'recovery-budget.md|legacy/index/recovery-budget.md'
  'recovery-budget.json|models/data/recovery-budget.json'
  'whole-federal-budget.md|dossiers/foundations/fair-financing/notes/whole-federal-budget.md'
  'whole-federal-budget.csv|models/data/whole-federal-budget.csv'
  'whole-federal-borrowing-bridge.csv|models/data/whole-federal-borrowing-bridge.csv'
  'whole-federal-debt-two-ways.csv|models/data/whole-federal-debt-two-ways.csv'
  'debt-rules-of-thumb.csv|models/data/debt-rules-of-thumb.csv'
  'goals.csv|models/data/goals.csv'
  'risk-register.md|dossiers/foundations/risk/risk-register.md'
  'rules-in-force.md|charter/rules-in-force.md'
  'state-of-the-plan.md|dossiers/foundations/state-of-the-plan.md'
  'indexation-list.csv|dossiers/foundations/risk/indexation-list.csv'
  'indexation-list.md|dossiers/foundations/risk/indexation-list.md'
  'recovery-budget-paths.csv|models/data/recovery-budget-paths.csv'
  'recovery-budget-audit.csv|legacy/sources/recovery-budget-audit.csv'
  'education-component-reconciliation.csv|legacy/sources/education-component-reconciliation.csv'
  'fiscal-recovery-model.md|legacy/index/fiscal-recovery-model.md'
  'fiscal-recovery-model.json|models/data/fiscal-recovery-model.json'
  'fiscal-recovery-inventory.csv|legacy/sources/fiscal-recovery-inventory.csv'
  'calendar-scenarios.md|legacy/index/calendar-scenarios.md'
  'calendar-delivery-opportunities.md|legacy/index/calendar-delivery-opportunities.md'
  'calendar-scenario-explorer.html|legacy/index/calendar-scenario-explorer.html'
  'calendar-scenarios.json|models/data/calendar-scenarios.json'
  'calendar-delivery.json|models/data/calendar-delivery.json'
  'dashboard/calendar.json|models/data/dashboard/calendar.json'
  'capacity-funding-model.md|legacy/index/capacity-funding-model.md'
  '2029-trifecta-master-ledger-v2.md|legacy/index/2029-trifecta-master-ledger.md'
  'fiscal-long-term-model.md|legacy/index/fiscal-long-term-model.md'
  'fiscal-baseline.csv|models/data/fiscal-baseline.csv'
  'fiscal-paths.csv|models/data/fiscal-paths.csv'
  'check-report.md|legacy/index/check-report.md'
  'vote-simulation.md|legacy/index/vote-simulation.md'
  'dedicated-funds.md|legacy/index/dedicated-funds.md'
  'climate-carbon-model.md|legacy/index/climate-carbon-model.md'
  'dashboard/bills.json|models/data/dashboard/bills.json'
  'dashboard/revenue.json|models/data/dashboard/revenue.json'
  'dashboard/cuts.json|models/data/dashboard/cuts.json'
  'dashboard/conflicts.json|models/data/dashboard/conflicts.json'
  'dashboard/paths.json|models/data/dashboard/paths.json'
)
echo; echo "== changes against the committed files"
for pair in "${OUT[@]}"; do
  f="${pair%%|*}"; dest="${pair#*|}"
  if diff -q "$BUILD/$f" "$ROOT/$dest" >/dev/null 2>&1; then echo "  unchanged  $dest";
  elif [[ ! -f "$ROOT/$dest" ]]; then echo "  NEW        $dest";
  else echo "  CHANGED    $dest  ($(diff "$BUILD/$f" "$ROOT/$dest" | grep -c '^[<>]') lines differ)"; fi
done
if [[ $WRITE == 1 ]]; then
  for pair in "${OUT[@]}"; do cp "$BUILD/${pair%%|*}" "$ROOT/${pair#*|}"; done
  echo "Copied outputs into place."
else
  echo "Dry run: nothing copied. Rerun with --write to update them."
fi
