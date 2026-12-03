All paths below are under /home/user/project-2050. I changed no files. I ran `workforce_demand.py`, `report.py --json /dev/stdout` and some read-only Python one-liners.

**Bottom line:**
- **Labour supply:** there is no labour-supply model anywhere. Nothing computes labour force participation or employment by age and sex. The best reusable supply inputs are:
  - CBO's Feb 2026 economic projections (labour force, potential labour force, participation rate, employment, output gap) for 2023–2036.
  - CBO's long-term levels file for 2037–2056.
  - CBO single-age and sex population from the demographics model.
  - The immigration model's `labor_force_added_m` by fiscal year.
- **Labour demand:** only the care dossier's arithmetic script gives worker counts, and only for one point at maturity (no year path). For energy, housing and transportation, the reusable pieces are physical quantities and dollars by year; none of them produces jobs.
- **Economic room:** the dynamic layer has a GDP level "gap" driven by debt crowd-out and supply-side channels. There is no demand-side term, no inflation term and no capacity term.

---

### 1. Demographics (`models/tools/demographics/`, version 0.1.0)

| Item | Detail |
|---|---|
| `population.csv` | Columns `year,universe,age,sex,people`. 11,312 rows. Years 2029–2056, annual. |
| Universes | `social_security_area` (January 1 stock; the four marital-status cells summed) and `civilian_noninstitutionalized` (calendar-year average, 50 states + DC). |
| Detail | Single years of age 0–99 plus `100+`, female/male. No nativity, no race, no labour status. |
| Sample row | `2029,social_security_area,0,female,1740750` |
| `flows.csv` | `year,universe,measure,people`. Measures are births, deaths and net_immigration. Social Security area only, 2029–2056. Example: `2029,...,net_immigration,967189`. |
| API (`baseline.py`) | `population(year, *, universe, min_age=0, max_age=None, sex=None)` and `flow(year, name, *, universe)`. It refuses years outside the file and does no interpolation. `census/flows.py: resident_births(year)` gives Census births. |
| Scenario | `metadata.json` says `"CBO extended baseline"`, vintage 2026-01 (SRC-1154). Its rule: "No Project 2050 policy response". One scenario only. |
| How immigration enters | Only as CBO's baseline net immigration. Policy immigration is not linked in. COVERAGE.md says: "Do not treat CBO's baseline migration as a Project policy gain." |
| Not yet imported | The source archive `library/intake/2026-11-08/cbo/57059-2026-01-Demographic-Projections.zip` also holds:<br>• `blsThrough2025+CBOProjection_byYearAgeSex.csv` (ages 16+, 2021–2099)<br>• `grossMigration_byYearAgeSexStatusFlow.csv` (gross in/out by age, sex and status: LPR+, INA nonimmigrant, other)<br>• fertility and mortality rates<br>• adjusted CPS weights. |
| `build.py` | Functions `stock_rows`, `flow_rows`, `build`, `main`. Supports `--check` and `--write`. |

No participation or employment rates exist in this folder. The only participation and employment series in the repo are in the CBO economic files described in section 8.

### 2. Immigration (`models/tools/immigration/`, MOD-immigration 0.2.0, status working)

- **Labour module:** `immigration_labor.py`, `paths(case)`, with parameters in `labor.csv` (`lm_*` rows). It is marked not booked.
- **Output location:** `results.json` → `labor_market.scenarios.{central,low,high}.fy.<key>.{2030..2040}`.
- **Keys:** `income_base`, `premium_gain`, `entrant_earnings`, `people_into_work_m`, `newly_taxed`, `tax_*`, `oasdi_off_budget`, `hi_on_budget`, `income_tax_on_budget`, `federal_total`, `labor_force_added_m`, `native_wage_pct_low`, `native_wage_pct_high`.
- **How `labor_force_added_m` is built:** `lawful_added(case)` × `lm_employed_share` (0.694) + `people_into_work_m`.
  - `lawful_added` (in `immigration_model.py`) covers memo 3's added lawful immigrants (`added_lawful_m_2039` = 0.45M by FY2039, linear from FY2031), refugees above baseline (37.5k a year) and returnees (0.05M).
  - The labour force denominator `lm_labor_force_m` is 171M (2023).

| FY | 2031 | 2033 | 2035 | 2037 | 2039 | 2040 |
|---|---|---|---|---|---|---|
| `labor_force_added_m` central (millions) | 0.108 | 0.319 | 0.534 | 0.720 | 0.864 | 0.896 |
| low | 0.069 | 0.167 | 0.255 | 0.342 | 0.430 | 0.451 |
| high | 0.157 | 0.473 | 0.756 | 1.051 | 1.339 | 1.408 |
| `people_into_work_m` central (millions) | 0.0095 | 0.076 | 0.170 | 0.234 | 0.256 | 0.263 |

- **No breakdown by visa route, occupation or sector.** The card says it cannot answer "Who gains or loses by occupation, place or group".
- `parameters.csv` holds stock tiers (tier B 8.0M, tier A outside B 2.25M, registered 3.0M) and take-up of 0.7. Legalisation changes status for people already resident; it does not add residents.
- `dossiers/immigration/tools/immigration_model.py` is a thin wrapper that runs the moved file.
- Run command: `immigration_run.py --out DIR [--scenario] [--print] [--record]`.

### 3. Energy, carbon and climate portfolio

- **MOD-energy** (`models/tools/energy/`, working):
  - `run.py` writes `results.json` and `results.md`.
  - `results.json` keys: `benchmarks, history_power, history_power_monthly, households_2035, model, provisions, run, scenarios, status, uncertainty, valuation, weather_2025`.
  - `scenarios.<case>.years` holds only 2030, 2035, 2040 and 2050, with emissions, clean share, EV share, heat pumps and retail price. There is no GW or investment field.
  - `provisions.<ID>.by_year` gives fiscal dollars for 2030–2050 (for example `CLI-1A-model` credits, $1,037.6B over FY2030–39).
- **Physical build by technology:** the engine (`engine/cfd-model.js` via `engine.js`) returns every year's row with `cap` (a GW dict: coal, cc, ct, nuc, wind, solar, stor, ccs, ldes, plus retrofit fields), `gen` and `G`. Its `KEEP` list includes `cap`, but `results.json` does not store it.
  - To get GW by technology by year, re-run `node engine.js config.json`. It is not persisted.
  - Capex in $/kW is in the engine's world settings (`capex: {solar:1350, wind:1900, cc:1400, ct:1000, ccs:3450, stor:1300, nuc:8500}`, with decline rates).
  - Transmission is only a growth-rate parameter (`pmTx`, `feeTx`, `crTx`). There are no line-mile or dollar outputs.
- **Only published GW table:** coal and gas fleet wind-down in `results.md` (#346 item 4). Example: coal under the decided set is 32 GW in 2030 and 0 in 2035; gas is 591 GW in 2030 and 698 GW in 2040.
- **Jobs:** none. The card says it cannot answer "macroeconomic, GDP or jobs effects". `survey.md:187` says "Memo 7's worker counts come from the dossier's evidence". The clean-power dossier uses about 0.18 jobs/MW for coal closures, about 140 GW closing by 2040, roughly 8,000 covered layoffs a year (`dossiers/clean-power/6-cost.md`).
- **`models/tools/carbon/`:** the legacy engine (Espen's v3.4 carbon model) plus `p2050-run.js`, driven by `carbon-model.py`. No jobs output.
- **`models/tools/climate-portfolio/`:**
  - `pricing.json` and `pricing.py` export `budget.items[].path_bn[case][year]` for 2030–50, in nominal $B, as increments over the decided package.
  - `assumptions.json` has a `grid_weak_delivery` case ("workforce, permitting or supply shortfalls; half the transmission … gain").
  - Workforce data lives only in `legacy/sources/climate-portfolio-components.csv`: BLS counts 818,700 electricians in 2024 with about 81,000 openings a year, and 888 miles of 345kV+ line were built in 2024 against about 5,000 a year needed.

### 4. Housing (`models/tools/housing/`, MOD-housing 0.1.0, exploratory)

- `results.json` keys: `cost, header, lease_up, leased_share, reach, rents, reproduction`.
- `cost.{central,low,high}.lines.<line>.path` gives $B by fiscal year 2030–2045 for 35 lines, for example `hou-3c-02-construction-loan-subsidy` and `hou-9a-01-federal-builder-capital`.
  - Totals: `housing_window` $807B, `spending_window` $684B, FY2040 $121B.
- Assisted households by year: `reach.leased_total`, for example 2031: 337,500; 2035 not shown in sample; 2040: 3,370,875; 2042: 3,559,050. There is also `reach.leased_by_stage`.
- **No annual path for units built.** `rents.supply_range` gives only totals:
  - `homes_paid_for_directly_m` [0.8, 1.3, 1.9]
  - `construction_money_homes_m` [0.6, 0.9, 1.3] over FY2030–39
  - `net_homes_added_m` [0, 0.65]
- Construction-finance input: `loan_commitments` $300B, spread evenly over FY2030–38 (`plan.csv`).
- No jobs output. The construction workforce appears only in `legacy/domains/domain-housing.md` (LAB-8 apprentices).

### 5. Transportation (`models/tools/transportation/`, MOD-transportation, exploratory)

- `moving_america.py` provides `Model(Design())` with `.allocate(t)`, `.topups()`, `highway_program(t)`, `transit_program(t, scenario, kind)`, `rail_program(t)`, `RAIL_EXPANSION` (dict by year) and `ledger_rows()`.
- Amounts are budget authority in $B by fiscal year (FY2027–46 periods).
- `report.py --json` gives aggregates: `program_fy32_36` 936.57, `expansion_fy32_36` 123.66, `topups_fy32_36` 267.07, plus `ledger{...}`.
- It has its own macro constants: `GDP_GROWTH=0.041`, `INFL=0.025`.
- Jobs: none. Workforce appears only as small program lines (sec. 501 at $0.5–0.6B a year; "Workforce and FTA capacity").

### 6. Health and care

- **`models/tools/health-coverage/`** (MOD-health-coverage 0.3.0, working):
  - Covers a single year, 2032, plus `fy2030_39` totals by scenario.
  - Utilisation inputs in `inputs.csv`: `sp_util_uplift` 0.06 (range 0.03–0.10, RAND, EV-CAR-228) and `sp_unmet_share` 0.5 (unmet demand due to supply limits).
  - Uninsured in 2032: 37.2M under current law, 23.6M under restore, 14.5M under the public option.
  - No workforce output.
- **`models/tools/health/decision_analysis.py`:** routing and arithmetic checks only.
- **`dossiers/care/tools/health_path.py`:** year-by-year health path, including move waves for 2030, 2031 and 2033–35 (`shares_moved(y)`) and `--json`.
- **`dossiers/care/tools/care_bcd_path.py`:** fiscal-year paths for parts B, C and D. Part B assumes 3.9M new home-care users in 2035.
- **`dossiers/care/tools/workforce_demand.py`** ran without arguments. Output (added paid care workers at maturity, low / central / high):

| Group | Low | Central | High |
|---|---|---|---|
| Home care, memo 6 B (workers) | 0.99M | 3.24M | 9.83M |
| of whom new recruits, memo 9 E | 0.60M | 2.27M | 7.86M |
| of whom new recruits, memo 9 A | 0.50M | 1.94M | 6.88M |
| Child care under 3, memo 10 B | 0.17M | 0.40M | 0.75M |
| Pre-K, memo 11 A | 0.11M | 0.17M | 0.23M |
| Child care and pre-K together | 0.28M | 0.57M | 0.98M |
| Registered nurses, HLT-7 | 0.10M | 0.17M | 0.28M |
| Physicians, HLT-7 | 0.03M | 0.05M | 0.08M |
| Care recruits, home care plus child care | 0.88M | 2.84M | 8.84M |

  - Nursing-home RNs, 2024 rule restored: 16,000.
  - Publicly paid home care, 2035: $539B. Memo 14 wage options at $18, $20 and $22.50.
  - These are maturity points around 2035, not a 2029–2040 path.
  - Constants: `RN_2025=3,465,400`, `NA_2025=1,505,900`, `PHYSICIANS=1e6`, `HEALTH_EXTRA_DEMAND=(0.03,0.05,0.08)`, `HOURS_PER_WORKER=(1700,1400,1200)`, `FAMILY_SHARE`.
  - Counts are headcount, not full-time equivalents.

### 7. Dynamic layer (`models/tools/fiscal_dynamic.py`)

- The file is a shim; the real code is `models/bookings/fiscal_dynamic.py`. Parameters are in `models/bookings/fiscal_dynamic_params.json`, with amendments in `fiscal_dynamic_amendments.json`.
- `run()` outputs per year: `debt`, `gdp`, `debt_gdp`, `rate_pts`, and `gap`. Here `gap` is the GDP level deviation in percent, from debt crowd-out plus channel effects; it is not a cyclical output gap.
- **Exogenous inputs:** GDP and debt from `fiscal_path.Booked()`, which uses the CBO baseline. Symmetric parameters:
  - `rate_bp_per_point` 1, 2 or 3 bp, adjusting over 5.9 years
  - `crowd_gdp_pct_per_point` 0.01, 0.02 or 0.035, adjusting 10% a year
  - `budget_share_of_gdp_change` 0.25
- **Channels** are budget effects as % of GDP at FY2040: P-CARE +0.08, P-HEALTHWORK +0.02, N-HEALTHCOV −0.04, N-CONTRIB −0.10, N-TOP −0.12, N-WEALTH −0.02, P-IMM +0.03, P-WORK +0.01, P-INVEST +0.02 (rising to 0.06 by 2056), plus N-CTC by amendment. Labour supply appears only implicitly inside these channels.
- **`growth_sensitivity`** in `budget/engine/fiscal-model.py` (`growth_path` / `growth_shares`, ASM-GROWTH-LINK) applies CBO's rules of thumb from `models/data/budget/cbo-rules-of-thumb.csv` for productivity or labour force growth ±0.3 points a year. Results are in section 4 of `dynamic-results.md`; for example, labour force −0.3 points gives 129.5% debt in FY2056.
- **No potential-GDP, employment, wage, inflation, demand or capacity term.**
- `dynamic-preregistration.md` has the hard rule ("Beside, never instead"): nothing enters the ledger, the gap, D3 or D4.
- `recovery-budget-paths.csv:macro_translation` is only a GDP-vintage ratio (baseline GDP / settlement GDP).

### 8. Macro data

- **`models/data/fiscal-baseline.csv`:** FY1962–2056, 95 rows. Columns `year, source (actual / cbo-10yr 2027–36 / cbo-lt 2037–56), gdp, rev_*, out_*, deficit, primary_deficit, debt_public, implied_rate, cbo_avg_rate, note10, bill3m, adj_deficit, cbo_feb_deficit`. GDP is the only macro column; there is no employment, labour, wage or CPI column. Example: 2029 GDP 36,010.0, 2040 GDP 54,167.0.
- **`models/tools/inputs.py`:** CSV helpers only (`path`, `read`, `num`, `offset_rate`, `money_sum`). No macro data.
- **`models/data/cbo/economic_economic_projections_fiscal_2026-02.csv`:** long format (`date, variable, value, estimate_type`), years 2023–2036, 146 variables, read by `household/params.py` and `budget/build_data.py`. Selected values:

| Variable | 2029 | 2032 | 2036 |
|---|---|---|---|
| `labor_force` (M) | 174.79 | 177.324 | 179.905 |
| `potential_lf` (M) | 174.866 | 177.304 | 180.176 |
| `empl_civ_16yo` (M) | 167.081 | 169.768 | 172.39 |
| `empl_payroll_nf` (M) | 162.006 | 163.59 | 165.756 |
| `lfpr_16yo` (%) | 62.22 | 62.04 | 61.89 |
| `potential_lfpr` (%) | 62.21 | 62.03 | 61.98 |
| `output_gap` (%) | 0.3 | −0.3 | −0.5 |
| `unemployment_rate` (%) | 4.41 | (not pulled) | 4.177 |
| `noncyclical_rate_of_unemployment` (%) | 4.335 | 4.26 | 4.176 |
| `gdp` / `potential_gdp` ($B) | 36010.0 / 35913.6 | (not pulled) | 46712.1 / 46946.7 |
| `wages_and_salaries` ($B) | 15159.9 | 16990.0 | 19649.6 |
| `eci_wages_salaries_pct_change` (%) | 3.046 | 2.949 | 2.94 |
| `cpiu_pct_change` (%) | 2.3 | 2.257 | 2.257 |
| `federal_government_c_gi` ($B) | 2163.3 | 2254.7 | 2438.5 |
| `government_c_gi` ($B) | 5937.8 | 6414.2 | 7153.9 |
| `population_civ_16yo` (M) | 280.931 | 285.835 | 290.705 |

  Other variables available: `hours_nfb`, `nfb_potential_hrs_worked`, `real_potential_gdp`, `labor_force_census`, plus treasury rates, fed funds and CPI levels.
- **`economic_long_term_economic_levels_2026-02.csv`:** years 1996–2056. Variables `civilian_empl_level(_census)`, `civilian_lf_level(_census)`, `potential_lf_level`, `nominal_gdp_level`, `real_gdp_level`, `real_potential_gdp_level`, `wage_salary_level`, `cpiu_index_level`, `gdp_price_index_level`, `pce_price_index_level`.
- Derived copies: `models/data/budget/cbo-economic.csv` (gdp, cpiu, deflator and rates only) and `cbo-long-term-economic.csv`.

### 9. Budget: plan spending by provision and year

- **`models/data/budget/accounts/ledger.csv`** (10,277 rows) is the current-law baseline by Treasury account. It has no policy rows (`policy_id` is empty in every row).
  - Columns: `line_id, kind (outlay/budget_authority/receipt), status, legal_status, source_id, ..., account_id, federal_account, bea_category (mandatory/discretionary/net_interest), cbo_category, mod_category, function, subfunction, agency, bureau, title, on_off_budget, policy_id, allocation_share, residual_flag, note, FY2010..FY2036`. Units: USD_million_nominal.
- **Easiest source for provision × fiscal year in case `mixed`: `legacy/sources/recovery-budget-audit.csv`.**
  - Columns: `case, year, line, revenue_change_bn, primary_outlay_change_bn, primary_deficit_change_bn`.
  - 3,481 `mixed` rows, years 2029–2056, 160 lines. `line` is the provision ID (HLT-1, HLT-7, FAM-1, FAM-2, CLI-1, HOU-1, LAB-8, IMM-1, CAP-7 and so on) plus FY2029 special lines.
  - Sample: `mixed,2035,HLT-7,0,2634.753,2634.753`; `mixed,2035,FAM-2,0,184.82,184.82`.
  - Other cases include `mixed_downside`, `larger_payroll` and others.
  - Written by `models/tools/recovery-budget/model.py` (line 593) and copied into place by run-all.sh.
- **`models/data/budget/accounts/policy-layer.csv`** (402 rows) is the same `mixed` audit allocated to Treasury accounts via `policy-accounts.csv` (`policy_id, kind, component, years, account_line, share, basis`) and `new-accounts.csv`. It has the ledger columns plus FY2026–FY2056, `source_id='recovery-budget-audit:mixed'`, and `kind` of `policy_outlay` or `policy_receipt`. It gives agency, function, subfunction and `bea_category` (mandatory 173, discretionary 112, receipts 71, unallocated 46).
- **`models/data/budget/provisions.csv`** (291 specs) has columns `id, table (bill/component/revenue_option/base_revenue/option/dynamic), parent, label, in_model, category (mod_category), kind (mandatory/discretionary/revenue/transfer/none), vehicle, appropriation, budget_authority, spendout_group, method, start, ramp, indexation, ..., continues_after_2039, fade, ...`. Component IDs look like `HOU-1/hou-3c-02-construction-loan-subsidy`, `FAM-2/educator-pay` and `HLT-4/training-and-supply`.
- **API** (`models/tools/budget/provisions.py`): `specs()`, `score(spec, amounts)` (returns a `Score` with `gf`, `unified`, `outlays`, `receipts`, `budget_authority`, `ba_mandatory`, `ba_discretionary` by year), `score_all(ledger_path)` and `by_category(scores)`. This is the DEC/fiscal-model path, not the `mixed` recovery case.
- **No economic classification.** Nothing splits spending into transfers, purchases, compensation and capital. Available splits are mandatory vs discretionary, `mod_category`, budget function/subfunction, agency/account and `kind`. `accounts/README.md:94` notes USASpending object class as "within-account detail only"; `usaspending-accounts.csv` holds account totals only.
- **Agency capacity:** `legacy/sources/capacity-recovery-components.csv` (203 rows) covers 46 agencies, by component and year, in $B plus some staff/FTE evidence rows (IRS FTE 94,095 in 2025 and 70,829 in 2026; SSA 57,000; FEMA 20,968; HUD 6,300). Read by `models/tools/capacity-review/review.py` (`GROWTH=0.035`). Surge validation: `models/bookings/capacity-funding.py`.

### 10. What a new model must have (governance)

- **Register:** one row in `models/toolkit.csv`. Columns: `model_id, name, path, status, owner, card, parameters, parameters_map, results, tests, assessed_version`, then one `rc_*` column per row of `models/release-criteria.csv`, then `notes`.
  - IDs are unique `MOD-`. Status is none/exploratory/working/preview/released; "released" and "preview" are not allowed until memo H1 is decided.
  - `assessed_version` must equal the results-header version, and status must match the header.
  - The script recomputes the automatic criteria; a recorded "pass" it cannot confirm is an error. Review criteria need a link in `notes`.
- **Release criteria** (`models/release-criteria.csv`):

| ID | Criterion | How checked |
|---|---|---|
| `rc_license` | A license covers the code and the writing | script: LICENSE at the root |
| `rc_versioned` | "A version number in the results header and a CHANGELOG.md whose newest entry is that version" | script |
| `rc_card` | "A model card on models/MODEL-CARD-TEMPLATE.md with all seven elements" | script checks the `##` headings: What it answers / What it cannot answer / Evidence map / Mechanisms and their research basis / Limits / Validation / Known issues / How to run / Run log; plus the regex `Status: **(exploratory\|working\|preview\|released)**` and `Owner:` in the first 3,000 characters |
| `rc_parameters` | "Every input in a parameter file on models/schema/parameters.py: value; unit; effective year; evidence ID or source URL; a range for each assumption" | script |
| `rc_validation` | Validation table written by the test code (`validation.Benchmark`) | review |
| `rc_one_command` | One command runs the model from a fresh clone | review |
| `rc_tests_in_checks` | "The model's tests run in the project's checks (run-all.sh or .github/scripts/run-checks.sh)" | script: each test path must appear literally, or as `"$TOOLS"/<short>`, in one of those scripts |
| `rc_run_log` | "at least one RUN- row in models/runs.csv for the model" | script requires a row for the current version |
| `rc_disclaimer` | Not-an-official-score line in the results header | script via `models/schema/results.py` |
| `rc_known_issues` | A "Known issues" heading on the card | script |
| `rc_review` | The reviewer has tried to break it | review link |

- **Parameter files** (`models/schema/README.md`): columns `id, value, unit, year, kind (evidence/policy/calibrated/assumption), source, low, high, note`; `(id, year)` is unique; assumptions need low and high. The card's evidence table is generated by `python3 models/schema/parameters.py FILE --card MODEL-CARD.md`.
- **Results:** a JSON `header` stamped by `models/runlog.py` (`runlog.header(...)`, `runlog.write_json`). It holds model ID, version, status, commit, sha256 of the code and inputs (every imported repo module must be listed), units, price basis, year type, baseline vintage, scoring convention, scenarios, uncertainty, and the disclaimer line. Committed reference outputs carry `commit: null`.
- **Run log:** `--record` appends `RUN-<model>-<date>-<letter>` to `models/runs.csv` (`run_id, date, model_id, model_version, commit, python, command, results_path, results_sha256, inputs_sha256, note`). The log is append-only and its commit must be an ancestor of main (merge commit, not squash).
- **Versions:** a `CHANGELOG.md` with `## X.Y.Z (date)` entries, newest first, each with a `Results:` line.
  - Before 1.0.0, a results or interface change takes a minor bump.
  - Any code edit changes the header hash, so it needs at least a patch bump.
  - A changed results file needs a higher version.
  - `toolkit_check.py` enforces this against the merge base with origin/main (`--require-base` in CI).
- **Wiring:** `models/tools/run-all.sh` runs each model's tests, then its run command into `$BUILD` (for example lines 73–78: `immigration/test_immigration.py`, `immigration_run.py --out "$BUILD/immigration"`).
  - Drift check: add `'<model>/results.json|models/tools/<model>/results.json'` to the `OUT=( ... )` array (around line 161). The script diffs each pair and prints CHANGED or NEW.
  - `.github/scripts/run-checks.sh` fails on any `^  (CHANGED|NEW) ` line ("Generated model outputs ... drift from their inputs").
  - Housing instead checks staleness inside its test (`test_housing.py:305`, "results.json is stale").
  - run-checks.sh also runs `test_toolkit_check.py`, `test_runlog.py` and `toolkit_check.py`, and fails if any check modifies tracked files.
- **Other rules:** `models/README.md` says core models are built "each with a model card, benchmarks, tests and a run log", and changing `models/data/inputs/` "is a decision for Espen". `models/tools/readme.md` says never to edit generated files by hand. `models/registry/check.py` resolves every cited `SRC-`/`EV-`/`DEC-` ID in `models/` text.

### 11. Legacy material on workforce and capacity

| File | What it says |
|---|---|
| `legacy/domains/domain-labor.md` | LAB-8 apprenticeships (construction/energy/care; 450,000 construction apprentices from Bill Book 12; $0.03T) and LAB-9 national service. |
| `legacy/domains/domain-housing.md:174,203` | A standing construction workforce drawn from LAB-8 and LAB-9 so it "does not bid against the transmission build-out". |
| `legacy/domains/domain-education.md:221,228` and `legacy/sources/education-transforming-education-act-analysis-and-trust-fund.md:137,214` | Child care plus pre-K adds 1–1.5M workers (0.6–0.9% of the labour force); pre-K seats and hires are the capacity constraint. |
| `legacy/domains/domain-health.md`, `legacy/sources/health-working-group-memo-analysis.md`, `health-go-big-bill-detail-and-financing.md`, `health-2029-restoration-and-2030-medicare-option.md`, `health-cms-capacity-review-2026-10-21.md` | Care-workforce mentions and CMS capacity. |
| `legacy/sources/capacity-recovery-components.csv`, `capacity-recovery-budget-review.md`, `capacity-recovery-other-agencies-review.md`, `capacity-round-two-integration.md` | Agency staffing and budget for 28 or more CAP-7 agencies (for example IRS enforcement +24,000 FTE, about 8,000 hires a year). |
| `legacy/sources/climate-portfolio-allocation.md:310`, `climate-portfolio-components.csv` | Electricians (818,700 in 2024, about 81,000 openings a year), lineworkers, transformers, high-voltage line miles. |
| `legacy/sources/fiscal-redesign-and-participation-2026-10-26.md:103`, `project-2050-strategic-alternatives-2026-10-25.md:99` | Training electricians needs instructors and placements; national service cannot supply experienced lineworkers. |
| `legacy/sources/project-2050-annotated-bibliography.md:233–237,675–683` | BLS Employment Projections 2025–2035 (LAB-01, LAB-02) links. |
| `legacy/sources/fiscal-recovery-inventory.csv:211`, `legacy/index/2029-trifecta-master-ledger.md:129` | DY2 (coverage reduces labour supply, CBO convention). The ledger's DY1–DY9 dynamic table is never added to claims. |
| `legacy/domains/domain-revenue.md:321` | Positive dynamic rows (care labour supply, immigration, investment). |
| `legacy/sources/scenario-talarico-2029-2037.md`, `legacy/frameworks/scenario-stress-test-talarico-2029-2037.md`, `legacy/sources/calendar-2030-delivery-paths.md` | Care-workforce delivery-risk mentions. |

### 12. BLS, Census and CBO labour data already in the repo

- **`library/text/bls-2026-occupational-projections-table.txt`** (SRC-3330): BLS Employment Projections 2025–2035 for about 831 occupations. It is a scraped page, one field per line: SOC code, employment 2025 and 2035 (thousands), change, % change, annual openings, median wage, education, experience, training.
  - Example: Electricians 47-2111, 821.0 → 896.9, +75.9 (9.2%), 72.7k openings a year, $63,190.
  - It needs parsing; nothing in `models/` reads it.
- **Other saved texts:**
  - `bls-2026-employment-matrix-524114-health-insurance-carriers.txt` (SRC-3210)
  - `wrk-r18-bls-qcew-2025-annual-all-industries.txt` (QCEW 2025 annual CSV by area and ownership)
  - `wrk-r18-bls-cpsaat18-employed-by-industry.txt` (CPS employed by industry)
  - `dr-bls-ces-state-government-employment.txt` and `dr-bls-ces-local-government-employment.txt` (SRC-5187/5188)
  - `wrk-e-bls-labor-share-nonfarm.txt` (SRC-5823)
  - `wrk-r18-usda-ers-farm-labor.txt`
  - `dr-opm-workforce-changes.txt`, `dr-gao-26-108442-hud-workforce.txt`, `dr-tigta-2026ier009-irs-workforce-jan2026.txt`
- **Citations only, nothing saved:** BLS OOH childcare workers and preschool teachers (SRC-3024/3025), the Employment Projections release (SRC-3978), OEWS May 2025 (SRC-5514) and PR OEWS (SRC-5552–5554). No JOLTS source exists.
- **Evidence register values:** care evidence holds RNs 3,465,400 (EV-CAR-610) and nursing assistants 1,505,900 (EV-CAR-609); immigration evidence holds 9.6M unauthorized workers, 5.6% of the workforce (EV-IMM-008/010).
- **CBO:** all CBO labour data is in `models/data/cbo/` (section 8) plus the demographics archive. No BLS data is loaded as structured data under `models/data/`.
