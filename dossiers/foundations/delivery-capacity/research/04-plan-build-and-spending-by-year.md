All five collections are done and written as CSVs. The repo is untouched (`git status` clean); everything is in `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/`.

## Files written

- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/energy_capacity_gw.csv` — GW by technology, 2025-2050, nine engine cases, plus tx, heat-pump and EV columns
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/energy_additions_gw.csv` — year-over-year gross additions, coal retired, grid-limit columns
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/energy_adoption_tx.csv` — heat pumps, EVs, tx growth, grid connection limit (extra)
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/housing_lines_bn.csv`
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/transportation_program_bn.csv` — FY2027-2046
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/audit_lines_bn.csv` — FY2029-2045, with kind and category joined
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/agency_staff.csv`
- `/tmp/claude-0/s/221610950100/scratchpad/stage2-inputs/provisions_categories.csv` (extra)
- Reproduction helpers: `energy_config.json`, `energy_driver.js`, `energy_rows.json` in the same folder

## 1. Clean power (MOD-energy)

**How it runs.** `models/tools/energy/model.py` `config()` builds the cases and `run_engine(cfg)` calls `node models/tools/energy/engine.js <config.json>`. That calls `M.simulate(policy, world, pricePath)` in `engine/cfd-model.js`. `engine.js` already passes `cap` and `gen` through; `run.py` just doesn't store them. `run.py` takes `--out DIR`, but still won't write `cap`.

**Scenario names.** `decided` is the plan as decided ("the decided set"). `cl` is "2029 current law (no new policy)". `builder`, `homes` and `mov` are intermediate layers; `cl_permit` and `decided_permit` add the permitting package.

**Commands used** (from repo root; `S` is the scratch folder):
```
PYTHONDONTWRITEBYTECODE=1 python3 -c "import sys,json; sys.path.insert(0,'models/tools/energy'); import model as m; cfg=m.config(); [c.pop('mc',None) or c.pop('households',None) for c in cfg['cases']]; cfg['cases']=[c for c in cfg['cases'] if c['id'] in ('cl','mov','decided','builder','homes','cl_permit','decided_permit','bld_lo','bld_hi')]; json.dump(cfg,open('$S/energy_config.json','w'))"
node $S/energy_driver.js $S/energy_config.json > $S/energy_rows.json
```
`energy_driver.js` copies `engine.js`'s policy and world handling but also keeps `build`, `evStock`, `elecLoad` and `trkE`. The stock route, `node models/tools/energy/engine.js $S/energy_config.json > out.json`, gives the same `cap` under `cases.<id>[i].cap`.

**Check.** My run reproduces `results.json` (decided clean share 0.5652 / 0.7316 / 0.8733 in 2030 / 2035 / 2040; hp and evShare match) and the fleet table in `results.md`.

**Units and timing.** GW nameplate; `stor` is GW, `storE` is GWh. The row for year y is the fleet operating in y, so additions listed for y were decided in y-1. `ccs` is new gas-with-capture plant; `coalR` and `gasR` (retrofits) are zero in both cases. `ldes` is zero through 2042 in the plan and always zero under current law.

**Capacity, plan as decided (`decided`), GW**

| Year | coal | cc | ct | nuc | wind | solar | stor | ccs |
|---|---|---|---|---|---|---|---|---|
| 2029 | 51.8 | 315.6 | 259.4 | 99.0 | 213.9 | 337.0 | 229.5 | 0 |
| 2030 | 32.3 | 322.1 | 269.2 | 99.0 | 234.9 | 384.1 | 246.3 | 0 |
| 2031 | 18.6 | 326.7 | 279.5 | 99.0 | 260.1 | 429.7 | 263.3 | 0 |
| 2032 | 9.0 | 327.9 | 292.0 | 99.0 | 290.3 | 474.6 | 281.7 | 2.0 |
| 2033 | 1.2 | 328.0 | 305.6 | 99.3 | 326.6 | 515.8 | 301.4 | 4.5 |
| 2034 | 0 | 328.1 | 313.4 | 99.4 | 370.1 | 549.4 | 319.2 | 7.6 |
| 2035 | 0 | 328.2 | 315.8 | 99.4 | 407.4 | 591.4 | 338.8 | 11.5 |
| 2036 | 0 | 328.3 | 317.5 | 99.4 | 442.6 | 637.5 | 361.9 | 16.4 |
| 2037 | 0 | 328.4 | 318.1 | 99.4 | 475.2 | 687.7 | 385.8 | 22.5 |
| 2038 | 0 | 328.5 | 318.1 | 99.5 | 495.1 | 749.8 | 413.0 | 30.1 |
| 2039 | 0 | 328.5 | 318.1 | 99.5 | 513.2 | 813.1 | 441.6 | 39.7 |
| 2040 | 0 | 328.6 | 318.1 | 99.5 | 529.5 | 877.8 | 471.9 | 51.6 |
| 2045 | 0 | 328.7 | 318.1 | 99.5 | 588.4 | 1219.9 | 632.7 | 94.2 |
| 2050 | 0 | 328.8 | 318.1 | 99.5 | 630.9 | 1576.2 | 800.8 | 116.8 |

ldes: 4.0 GW in 2045, 23.9 GW in 2050.

**Capacity, current law (`cl`), GW**

| Year | coal | cc | ct | nuc | wind | solar | stor | ccs |
|---|---|---|---|---|---|---|---|---|
| 2029 | 135.8 | 321.8 | 232.9 | 99.0 | 191.0 | 277.8 | 162.2 | 0 |
| 2030 | 127.7 | 329.3 | 237.5 | 99.0 | 199.5 | 297.8 | 169.2 | 0 |
| 2031 | 119.8 | 336.8 | 242.1 | 99.0 | 208.0 | 317.8 | 176.4 | 0 |
| 2032 | 112.1 | 344.4 | 244.7 | 99.0 | 216.5 | 337.8 | 183.8 | 2.0 |
| 2033 | 104.6 | 351.9 | 246.9 | 99.0 | 225.0 | 357.8 | 191.3 | 4.5 |
| 2034 | 97.3 | 359.4 | 248.3 | 99.0 | 233.5 | 377.8 | 199.1 | 7.6 |
| 2035 | 90.2 | 366.9 | 249.8 | 99.0 | 242.0 | 397.8 | 207.0 | 10.6 |
| 2036 | 83.2 | 375.8 | 252.4 | 99.0 | 250.5 | 417.8 | 215.3 | 10.8 |
| 2037 | 76.4 | 384.6 | 254.4 | 99.0 | 259.0 | 438.6 | 224.1 | 10.9 |
| 2038 | 69.9 | 393.2 | 255.4 | 99.0 | 267.5 | 461.8 | 234.2 | 11.0 |
| 2039 | 63.5 | 401.4 | 255.6 | 99.0 | 276.0 | 487.7 | 246.0 | 11.1 |
| 2040 | 57.3 | 409.3 | 255.6 | 99.0 | 284.5 | 516.5 | 259.4 | 11.2 |
| 2045 | 28.4 | 446.2 | 257.9 | 99.0 | 327.0 | 689.2 | 340.6 | 12.1 |
| 2050 | 2.8 | 479.3 | 257.9 | 99.0 | 369.5 | 901.8 | 441.0 | 13.0 |

**Gross additions coming online in the year, GW.** The engine retires only coal, so additions equal the year-over-year change in capacity. `stor repl` is like-for-like battery replacement (stock / 18), which is on top of the net figure.

Plan (`decided`):

| Year | solar | wind | cc | ct | nuc | ccs | stor net | stor repl | coal retired |
|---|---|---|---|---|---|---|---|---|---|
| 2029 | 48.4 | 18.2 | 4.8 | 16.8 | 0 | 0 | 17.1 | 11.8 | 27.9 |
| 2030 | 47.1 | 21.0 | 6.5 | 9.8 | 0 | 0 | 16.8 | 12.8 | 19.5 |
| 2031 | 45.7 | 25.2 | 4.6 | 10.3 | 0 | 0 | 17.0 | 13.7 | 13.7 |
| 2032 | 44.8 | 30.2 | 1.2 | 12.5 | 0 | 2.0 | 18.4 | 14.6 | 9.6 |
| 2033 | 41.2 | 36.3 | 0.1 | 13.6 | 0.3 | 2.5 | 19.8 | 15.7 | 7.8 |
| 2034 | 33.6 | 43.5 | 0.1 | 7.8 | 0.1 | 3.1 | 17.8 | 16.8 | 1.2 |
| 2035 | 42.0 | 37.3 | 0.1 | 2.4 | 0.1 | 3.9 | 19.6 | 17.7 | 0 |
| 2036 | 46.1 | 35.2 | 0.1 | 1.7 | 0 | 4.9 | 23.0 | 18.8 | 0 |
| 2037 | 50.2 | 32.6 | 0.1 | 0.6 | 0 | 6.1 | 23.9 | 20.1 | 0 |
| 2038 | 62.1 | 19.9 | 0.1 | 0 | 0 | 7.6 | 27.2 | 21.4 | 0 |
| 2039 | 63.4 | 18.1 | 0.1 | 0 | 0 | 9.5 | 28.7 | 22.9 | 0 |
| 2040 | 64.7 | 16.3 | 0.1 | 0 | 0 | 11.9 | 30.3 | 24.5 | 0 |

After 2040 the plan adds about 66-71 solar, 15 falling to 8.5 wind, 11 falling to 3 ccs and 31-34 storage a year; ldes starts in 2043 (1.0 rising to 6.3 a year).

Current law (`cl`):

| Year | solar | wind | cc | ct | ccs | stor net | stor repl | coal retired |
|---|---|---|---|---|---|---|---|---|
| 2029 | 20.0 | 8.5 | 7.5 | 4.5 | 0 | 7.0 | 8.6 | 8.3 |
| 2030 | 20.0 | 8.5 | 7.5 | 4.6 | 0 | 7.0 | 9.0 | 8.1 |
| 2031 | 20.0 | 8.5 | 7.5 | 4.6 | 0 | 7.2 | 9.4 | 7.9 |
| 2032 | 20.0 | 8.5 | 7.5 | 2.6 | 2.0 | 7.3 | 9.8 | 7.7 |
| 2033 | 20.0 | 8.5 | 7.5 | 2.1 | 2.5 | 7.5 | 10.2 | 7.5 |
| 2034 | 20.0 | 8.5 | 7.5 | 1.5 | 3.1 | 7.8 | 10.6 | 7.3 |
| 2035 | 20.0 | 8.5 | 7.4 | 1.5 | 3.0 | 8.0 | 11.1 | 7.1 |
| 2036 | 20.0 | 8.5 | 9.0 | 2.5 | 0.1 | 8.2 | 11.5 | 7.0 |
| 2037 | 20.8 | 8.5 | 8.8 | 2.1 | 0.1 | 8.8 | 12.0 | 6.8 |
| 2038 | 23.2 | 8.5 | 8.5 | 0.9 | 0.1 | 10.2 | 12.4 | 6.6 |
| 2039 | 25.9 | 8.5 | 8.2 | 0.2 | 0.1 | 11.7 | 13.0 | 6.4 |
| 2040 | 28.7 | 8.5 | 7.9 | 0 | 0.1 | 13.5 | 13.7 | 6.2 |

**Transmission.** The engine has no GW or miles of transmission. It carries only `build.tx`, the percent growth of the transmission system per year (26 GW a year of wind and solar connectable per point), and `build.grid`, the GW a year of wind and solar the grid can connect.

| Year | Plan tx %/yr | Plan grid limit GW/yr | Current-law tx %/yr | Current-law grid limit GW/yr |
|---|---|---|---|---|
| 2029 | 1.10 | 66.6 | 1.00 | 54.2 |
| 2030 | 1.22 | 68.1 | 1.00 | 54.0 |
| 2031 | 1.35 | 70.8 | 1.00 | 53.9 |
| 2032 | 1.49 | 75.1 | 1.00 | 53.8 |
| 2033 | 1.62 | 77.5 | 1.00 | 53.7 |
| 2034 | 1.73 | 77.1 | 1.00 | 53.7 |
| 2035 | 1.84 | 79.3 | 1.00 | 53.6 |
| 2036 | 1.92 | 81.3 | 1.00 | 53.5 |
| 2037 | 1.97 | 82.8 | 1.00 | 53.4 |
| 2038 | 1.94 | 82.0 | 1.00 | 53.3 |
| 2039 | 1.92 | 81.4 | 1.00 | 53.2 |
| 2040 | 1.90 | 81.0 | 1.00 | 53.1 |

- In the plan, wind and solar built equals the grid limit every year 2029-2040, so the grid binds.
- The only physical interregional quantity in the repo is in `dossiers/clean-power/4-specification.md:88` (CLI-6A.01): minimums "starting from NERC's 2024 study's 35 GW of added capability", with no yearly schedule.
- Grid instruments (`4-specification.md:91-92`): first tranche $25B grants, $100B loans, $20B capacity contracts over 2030-39; second tranche $40B / $200B / $40B, none before FY2033.

**Heat pumps and EVs.** `hp` is the share of fossil-heated stock converted since 2025; the engine's base is 84 million fossil-heated homes. `evShare` is the share of new light-duty sales, on 16 million sales a year. The homes and vehicle counts below are my arithmetic (change in hp × 84m; share × 16m), not engine outputs.

| Year | Plan hp | Plan homes/yr (m) | Plan EV share | Plan EV sales (m) | Current-law hp | Current-law homes/yr (m) | Current-law EV share |
|---|---|---|---|---|---|---|---|
| 2029 | 0.017 | 0.34 | 0.113 | 1.8 | 0.017 | 0.35 | 0.112 |
| 2030 | 0.026 | 0.79 | 0.195 | 3.1 | 0.021 | 0.34 | 0.127 |
| 2031 | 0.040 | 1.11 | 0.250 | 4.0 | 0.025 | 0.33 | 0.143 |
| 2032 | 0.074 | 2.93 | 0.328 | 5.2 | 0.029 | 0.33 | 0.161 |
| 2033 | 0.111 | 3.04 | 0.366 | 5.9 | 0.033 | 0.32 | 0.179 |
| 2034 | 0.148 | 3.13 | 0.399 | 6.4 | 0.037 | 0.32 | 0.198 |
| 2035 | 0.186 | 3.20 | 0.423 | 6.8 | 0.040 | 0.31 | 0.217 |
| 2036 | 0.224 | 3.24 | 0.466 | 7.5 | 0.044 | 0.31 | 0.236 |
| 2037 | 0.263 | 3.27 | 0.508 | 8.1 | 0.048 | 0.30 | 0.253 |
| 2038 | 0.302 | 3.28 | 0.561 | 9.0 | 0.051 | 0.30 | 0.267 |
| 2039 | 0.341 | 3.27 | 0.616 | 9.9 | 0.055 | 0.29 | 0.280 |
| 2040 | 0.380 | 3.21 | 0.671 | 10.7 | 0.058 | 0.29 | 0.292 |

EV stock share and electric-truck share are in the CSV. The Weatherization piece is `wxHomes` = 0.25 million low-income homes a year from 2031.

**Fiscal dollars for grid lines.** `results.json` `provisions` holds only CLI-1A-model, CLI-2A.04 (dividend and transition), CLI-3A.02, CLI-4R.01 (and -hi), CX, and REV-C1A / C1P.01 / C2.01 / C3.01. It has no CLI-6A or CLI-10G. CLI-6 and CLI-6A are a statute with no money (`kind` none). The booked grid dollars are in the audit (section 4): CLI-10G and CLI-10. For reference, CLI-1A-model (the engine's credit cost, nominal $B) runs 86.4, 99.0, 126.6, 130.1, 128.1, 97.9, 103.1, 98.0, 81.7, 86.8 over 2030-39 and 62.8 in 2040.

## 2. Housing (MOD-housing)

Read from `models/tools/housing/results.json` at `cost.central.lines.<id>.path`; nominal $B outlays by fiscal year. Rebuild in memory with `housing_model.lines('central')`; capital lines come from `other(P)`.

**Capital, repair and preservation lines with a yearly path**

| Line | 2030 | 2031 | 2032 | 2033-37 (each) | 2038 | 2039 | 2040 | 2041-45 |
|---|---|---|---|---|---|---|---|---|
| hou-3c-01 revolving fund grants | 1.35 | 4.5 | 7.2 | 9.0 | 7.65 | 4.5 | 1.8 | 0 |
| hou-3c-02 loan subsidy (5%) | 0.67 | 1.33 | 1.67 | 1.67 | 1.67 | 1.0 | 0.33 | 0 |
| hou-5-01 public housing repair | 1.1 | 3.6 | 5.8 | 7.25 | 6.2 | 3.6 | 1.45 | 0 |
| hou-12-01 home repair fund | 1.4 | 3.4 | 4.0 | 4.0 | 4.0 | 3.8 | 1.1 | 0 |
| hou-14-02 Section 502 subsidy | 0.1 | 0.2 | 0.3 | 0.4 | 0.4 | 0.4 | 0.1 | 0 |
| hou-14-03 rural rental fund and vouchers | 0.3 | 0.5 | 0.6 | 0.6 | 0.6 | 0.6 | 0.4 | 0.2 then 0.06 |
| Sum of these six | 4.8 | 13.5 | 19.6 | 22.9 | 20.4 | 13.9 | 5.2 | about 0.1 |

**Lines with no yearly path** (`method: published`, `path` is null; only the FY2030-39 window and FY2040 exist):

| Line | FY2030-39 | FY2040 |
|---|---|---|
| hou-6-01 zoning reward | 25 | 3 (2 in FY2041) |
| hou-8-01 social housing pilot | 9 | 1 |
| hou-9a-01 federal builder | 5 | 0 |
| hou-11-01 manufactured-home grants | 3.5 | 0.3 |
| hou-14-04 self-help and farmworker | 2.3 | 0.2 |
| hou-2d-01 low-income credit (revenue loss) | 101.3 | 15.2 |
| hou-2d-02-03 trial credits (revenue loss) | 22 | 1 |

**Loan volumes and budget authority (`plan.csv`).**
- `loan_commitments`: $300B over FY2030-38. The model spreads it evenly, $33.3B a year, disbursed 40/40/20%: 13.3, 26.7, then 33.3 a year FY2032-38, 20.0 in FY2039, 6.7 in FY2040.
- `revolving_grants_ba`: $72B, evenly FY2030-37 ($9B a year), spent 15/35/30/20%.
- `public_housing_ba`: $58B, evenly FY2030-37 ($7.25B a year above the FY2026 base of $3.2B).
- `repair_fund_ba`: 2.0 in FY2030, 4.0 a year FY2031-38, 3.7 in FY2039; 70% spent in the award year, 30% the next.
- `section502_added_lending`: 0.5, 1.5, 2.5, then 3.0 a year FY2033-39.

**Homes.**
- About 1.3 million built or preserved over 2030-39 (range 0.8-1.9M); `4-specification.md:462`, `market.csv:10` (`direct_homes_m`).
  - Construction money (HOU-3C, HOU-8, HOU-9A): 900,000 (600k-1.3M), of which about 500k are loan-only homes; `4-specification.md:466`, `market.csv:11`.
  - Bigger low-income credit: 300,000. Middle-income trial: 60,000. Neighborhood homes: 150,000. Less double count: 100,000 (`4-specification.md:467-470`).
  - At least 120,000 for extremely low-income renters.
- Net new homes: 0.33-0.5 per subsidized home, so about 0.2-0.5M over the decade (`7-validation.md:91`).
- Social housing pilot: about 60,000 homes, awarded 2030-35 (`4-specification.md:521`).
- Current-law credit production of about 95,000 homes a year is the baseline and not counted.
- Repair: "about 220,000-330,000 homes a year at $12,000-18,000" (`6-cost.md:264`). The model's `reach` gives 133,333 in 2030, 266,667 in 2031-38 and 246,667 in 2039, at $15,000.
- Section 502: about 15,000 loans a year at full scale, about $270,000 a loan (`4-specification.md:874`).
- There is no homes-per-year path for construction anywhere; only decade totals.

**Per-unit costs.**
- Gap subsidy per home, revolving grants: $150,000-300,000; $200,000-300,000 for deep grants (`7-validation.md:86-87`). About $86B with the 20% state match finances 290,000-580,000 homes.
- Loan per home: $250,000-350,000 (`7-validation.md:88`).
- Total development cost per tax-credit home: $321,967 (Washington State median), $406,303 latest year, about $708,000 in California (`7-validation.md:90`).
- Social housing equity: $100,000-250,000 a home (`6-cost.md:351`).
- Middle-income credit: about $156,000 a home; neighborhood homes credit: $60,000-130,000 (`4-specification.md:468-469`).
- Repair: $15,000 a home, range $12,000-18,000 (`market.csv:25`, `6-cost.md:264`); caps of $25,000 plus $15,000 for lead or accessibility (`4-specification.md:728`).

## 3. Transportation (`moving_america.py`)

**How to get it.** `import moving_america as ma; m = ma.Model()`; the default design is scenario "B: conditional tier". The functions are:
- `ma.highway_program(t)`, `ma.safety_program(t)`, `ma.ibr(t)`, and `ma.highway_need(t)` (their sum)
- `ma.transit_program(t, sc)`, with `kind="R"` for renewal and `kind="X"` for expansion
- `ma.rail_program(t)` and `ma.RAIL_EXPANSION[t]` (FY2032-36 only)
- `m.allocate(t)`, which returns `prog`, `ded` (trust-fund receipts by mode), `gf` (general-fund draw) and `fund`
- `m.topups()` and `ma.ledger_rows(m)`

Reproduce the printout with `python3 models/tools/transportation/report.py [--json out.json]`.

**Program by fiscal year, $B nominal**

| FY | Hwy total | of which IBR | Transit total | Transit renewal | of which operating | Transit expansion | Rail total | Rail expansion | All modes | GF draw | Baseline proxy | Increment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2029 | 77.2 | 0 | 23.9 | 20.9 | 1.1 | 3.0 | 17.9 | n/s | 119.0 | 69.0 | 109.0 | 10.0 |
| 2030 | 78.5 | 0 | 33.2 | 28.8 | 3.7 | 4.4 | 29.9 | n/s | 141.6 | 83.1 | 111.6 | 30.0 |
| 2031 | 79.9 | 0 | 35.7 | 31.0 | 4.2 | 4.7 | 38.8 | n/s | 154.4 | 82.8 | 113.9 | 40.5 |
| 2032 | 83.9 | 2.0 | 40.3 | 35.2 | 6.0 | 5.1 | 40.0 | 11.6 | 164.2 | 79.9 | 116.7 | 47.4 |
| 2033 | 88.0 | 4.1 | 42.3 | 36.7 | 6.5 | 5.6 | 47.3 | 16.1 | 177.6 | 81.6 | 119.7 | 57.9 |
| 2034 | 92.2 | 6.2 | 44.3 | 38.2 | 7.0 | 6.1 | 52.1 | 19.1 | 188.5 | 80.1 | 122.6 | 65.9 |
| 2035 | 96.4 | 8.2 | 46.2 | 39.6 | 7.5 | 6.6 | 56.1 | 22.25 | 198.7 | 77.2 | 125.7 | 73.0 |
| 2036 | 100.6 | 10.3 | 48.3 | 41.2 | 8.0 | 7.1 | 58.6 | 24.15 | 207.5 | 71.9 | 128.9 | 78.7 |
| 2037 | 103.1 | 10.5 | 50.1 | 42.6 | 8.3 | 7.4 | 42.9 | 15.7* | 196.1 | 49.1 | 132.1 | 64.0 |
| 2038 | 105.7 | 10.8 | 51.9 | 44.1 | 8.7 | 7.8 | 42.9 | 15.7* | 200.5 | 41.6 | 135.4 | 65.1 |
| 2039 | 108.4 | 11.1 | 53.8 | 45.6 | 9.0 | 8.2 | 42.9 | 15.7* | 205.0 | 33.8 | 138.8 | 66.2 |
| 2040 | 111.1 | 11.3 | 55.7 | 47.2 | 9.4 | 8.6 | 42.9 | 15.7* | 209.7 | 29.0 | 142.2 | 67.4 |
| 2041 | 113.9 | 11.6 | 57.8 | 48.8 | 9.7 | 9.0 | 42.9 | 15.7* | 214.5 | 24.2 | 145.8 | 68.7 |
| 2042 | 116.7 | 11.9 | 59.7 | 50.5 | 10.1 | 9.2 | 48.5 | 17.8* | 224.9 | 24.7 | 149.4 | 75.4 |
| 2043 | 119.6 | 12.2 | 61.6 | 52.2 | 10.5 | 9.4 | 48.5 | 17.8* | 229.7 | 19.4 | 153.2 | 76.6 |
| 2044 | 122.6 | 12.5 | 63.7 | 54.0 | 10.9 | 9.7 | 48.5 | 17.8* | 234.8 | 14.0 | 157.0 | 77.8 |
| 2045 | 125.7 | 12.8 | 65.8 | 55.9 | 11.4 | 9.9 | 48.5 | 17.8* | 239.9 | 14.0 | 160.9 | 79.0 |
| 2046 | 128.8 | 13.1 | 68.0 | 57.8 | 11.8 | 10.2 | 48.5 | 17.8* | 245.3 | 13.6 | 164.9 | 80.3 |

- `*` Rail expansion after FY2036 is my split, `rail_program(t) × RAIL_EXPANSION_SHARE` (0.367); the model types expansion only for FY2032-36.
- "n/s": rail in FY2029-31 is the baseline plus reconciliation packages, with no renewal/expansion split in the model.
- Transit renewal includes operating assistance (sec. 201 and the operating transition grants), which is not capital.
- The highway total is all renewal; the model has no highway expansion category.
- Reconciliation packages inside FY2029-31: rail 6.0 / 17.0 / 25.5; transit 4.0 / 13.0 / 15.0.
- Outside these totals: sec. 1112 general-fund grants (about 3.3-3.6 a year in FY2032-36) and a readiness reserve (0 / 0 / 5 / 8 / 12 in FY2032-36), in the CSV.

**Baseline versus plan.** The model has no explicit current-law path after FY2031. To FY2031 the baseline is H.R. 8870: `HR8870_HWY`, `HR8870_CA` plus delivered CIG of 2.4, and `RAIL_250PLUS`. The "baseline proxy" column is mine: those FY2031 levels grown 2.5% a year, which is what `highway_program` itself does. Treat the increment as a construct. The dossier notes sec. 1112 may partly be in the baseline already (`6-cost.md:61`).

**Budget authority or outlays.** The model's figures are program levels: authorizations, contract authority and budget authority as obligated. `ledger_rows()` says "Spending is budget authority." They are not outlays, and the model has no spend-out curve. The dossier's only spend-out statements are in `5-delivery.md:32`: FY2032-36 "top-ups obligated by 2036-37 and spent by 2038-39", packages obligated over FY2029-31, and (line 59) CIG obligated in full at signing. The booked MOV lines are "timed as obligated" (`6-cost.md:72`).

## 4. Booked budget (audit, case `mixed`)

Source: `legacy/sources/recovery-budget-audit.csv`, filtered to `case == mixed`. Values are `primary_outlay_change_bn`, nominal $B, except MR6, which is `revenue_change_bn`. Kind is from `models/data/budget/provisions.csv`.

| Line | Kind | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HOU-1 | mandatory | 36.5 | 52.3 | 60.7 | 63.6 | 72.1 | 74.2 | 75.6 | 78.2 | 82.6 | 92.1 | 80.0 |
| housing_extra | — | 0 | 0 | 0 | 0 | 0 | 6.9 | 14.4 | 22.4 | 31.0 | 40.2 | 39.5 |
| Settlement S11 (HOU-4D.01 cap) | — | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.4 | -13.3 | -20.9 | -18.6 |
| CLI-1 credits | mandatory | 84.5 | 90.0 | 96.1 | 95.6 | 93.0 | 53.6 | 50.8 | 48.6 | 71.5 | 72.8 | 45.8 |
| Settlement S17 (CLI-1 held) | — | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -22.9 | -24.2 | 0 |
| CLI-3 | discretionary | 0.9 | 1.8 | 1.9 | 2.0 | 2.0 | 2.1 | 2.2 | 2.3 | 2.4 | 2.5 | 2.5 |
| CLI-5 add-ons (incl. transmission ITC) | mandatory | 20.8 | 19.3 | 27.4 | 30.1 | 32.2 | 25.2 | 26.9 | 28.9 | 35.1 | 35.9 | -0.2 |
| CLI-5W heat-pump retrofits | mandatory | 0 | 8.5 | 8.7 | 8.9 | 9.1 | 9.3 | 9.5 | 9.7 | 10.0 | 10.2 | 0 |
| CLI-5L bill protection | mandatory | 0 | 0 | 0 | 0.3 | 0.5 | 0.6 | 0.9 | 1.3 | 1.8 | 1.8 | 1.9 |
| CLI-5H bill credit | mandatory | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9.9 |
| CLI-10G grid tranche 1 | mandatory | 3.6 | 3.6 | 3.7 | 3.8 | 3.9 | 4.0 | 4.1 | 4.2 | 4.2 | 4.3 | 0 |
| CLI-10 grid tranche 2 and builder | mandatory | 0 | 0 | 0 | 3.0 | 6.0 | 8.0 | 9.0 | 10.0 | 11.0 | 13.0 | 0 |
| CLI-9 clean-industry contracts | mandatory | 2.7 | 4.5 | 6.4 | 8.2 | 10.1 | 11.9 | 13.7 | 15.4 | 17.2 | 18.8 | 20.4 |
| CLI-7 disaster, permanent | mandatory | 3.8 | 5.8 | 7.9 | 8.1 | 8.3 | 8.5 | 8.6 | 8.8 | 9.0 | 9.2 | 9.4 |
| CLI-7K disaster capital | mandatory | 5.5 | 8.4 | 11.4 | 11.7 | 11.9 | 12.2 | 12.4 | 12.7 | 13.0 | 13.3 | 0 |
| CLI-7N NFIP debt | mandatory | 2.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CLI-7C reinsurance | mandatory | 0 | 0.3 | 0.3 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| CLI-11 transition guarantee | mandatory | 0.8 | 1.5 | 1.8 | 2.0 | 2.2 | 1.7 | 1.2 | 1.1 | 1.0 | 0.9 | 0.7 |
| CLI-13A agricultural payments | mandatory | 2.8 | 2.8 | 2.9 | 3.0 | 3.0 | 3.1 | 3.2 | 3.2 | 3.3 | 3.4 | 3.5 |
| CLI-13F forests | mandatory | 2.2 | 2.3 | 2.3 | 2.4 | 2.4 | 2.5 | 2.5 | 2.6 | 2.7 | 2.7 | 0 |
| CLI-4R retrofit credit | mandatory | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 1.0 | 1.5 | 1.6 |
| CLI-2O financing bridge | mandatory | 0 | -10.3 | -12.8 | -17.4 | -21.5 | -2.8 | -2.6 | -2.2 | -8.1 | -6.0 | 0.3 |
| MOV-29 | discretionary | 23.4 | 23.7 | 63.2 | 60.0 | 55.0 | 31.7 | 0 | 0 | 0 | 0 | 0 |
| MOV-30 | discretionary | 16.7 | 16.9 | 0 | 0 | 0 | 16.7 | 40.8 | 0 | 0 | 0 | 0 |
| MOV-31 | discretionary | 0 | 0 | 23.1 | 24.0 | 24.9 | 25.8 | 26.8 | 49.0 | 41.6 | 33.8 | 29.0 |
| MR6 (revenue change) | revenue | -1.9 | -4.7 | -6.7 | -8.8 | -11.0 | -13.4 | -15.9 | -18.4 | -21.0 | -23.6 | -24.5 |
| LAB-8 apprenticeships | discretionary | 0.9 | 1.8 | 2.2 | 3.1 | 3.7 | 4.1 | 4.3 | 4.5 | 4.7 | 4.8 | 4.9 |
| participation (LAB-10, paid on-ramps) | — | 2.4 | 5.0 | 7.8 | 10.8 | 11.2 | 11.6 | 12.1 | 12.5 | 13.0 | 13.5 | 14.0 |

- 2029 is zero for every one of these lines; the audit's 2029 rows are only the FY2029 lines (HLT-1E, FAM-1E, G31P, APP-29) and a $5B delivery advance.
- MOV-29, MOV-30 and MOV-31 sum to $597B over FY2030-39, matching `dossiers/agenda/transportation/6-cost.md:72`.
- MR1-MR5 are not audit lines: they are `in_model = no` revenue options, and trust-fund receipts sit inside "Matched dedicated uses (gross presentation proxy)" (54 rising to 258 a year, equal on both sides).

**`provisions.csv` fields.** The column is `category`; there is no `mod_category`. It does not separate capital from transfers:
- Every HOU and CLI money row is `out_other_mandatory`; MOV-29/30/31, LAB-8 and CLI-3 are `out_disc_nondefense`.
- `kind` is mandatory, discretionary, transfer (CLI-2 only), revenue (HOU-2D credits, MR6) or none (CLI-6, CLI-3E, CLI-4E, CLI-4H, HOU-7: statutes with no money).
- The more useful fields are `budget_authority` and `spendout_group`. `on_enactment` marks the housing capital components (HOU-3C.01, 3C.02, 5.01, 6.01, 8.01, 9A.01, 10.01, 11.01, 12.01, 14.02-.04); `outlays` marks vouchers and services; MOV and LAB-8 are `spendout` / `nondefense`.
- HOU-1 has 34 component rows (`table = component`, `parent = HOU-1`). CLI and MOV have no component rows.
- LAB-10 is not in `provisions.csv`.

## 5. Agency staffing (collected only)

All of it is in `agency_staff.csv` with source file and line.

**`legacy/sources/capacity-recovery-components.csv`.** Twenty rows carry FTE, staff or attorney units, and all are `evidence` rows (current or past levels):

| Agency | What | Number | Year |
|---|---|---|---|
| IRS | FTE on all resources | 94,095 / 70,829 / 69,031 | 2025 / 2026 / 2027 request |
| IRS | Exam and collection staff | 27,217 / 17,517 | 2024 / 2026 |
| CMS | Program Management FTE | 4,689 | 2026 |
| HUD | Workforce | 8,800 / 6,300 | 2024 / 2025 |
| ED | Workforce | 4,133 | 2025 |
| SSA | Federal workforce | 57,000 | 2025 |
| CDC | Lost since Feb 2025 | 3,000-4,300 | 2026 |
| FEMA | Workforce | 20,968 | 2026 |
| NOAA | NWS positions lost | 560-600 | 2025 |
| FTA | Staff | 552 | 2026 |
| DOE | LPO staff taking buyouts | 123 | 2025 |
| DOL | WHD investigators / OSHA officers | 611 / 629 | 2025 |
| NLRB | Field staff | 510 | 2026 |
| DOJ | Civil Rights attorneys leaving | 250 | 2025 |

The staff the plan adds are embedded in the names of `proposal` rows whose unit is $B a year. I added these, flagged as parsed from text:

| Agency | Staff added (range) | Row |
|---|---|---|
| IRS enforcement | +24,000 FTE (18,000-28,000), ramp 0.3/0.6/0.9 | 63 |
| IRS service | +6,000 FTE (4,000-8,000) | 64 |
| CMS | +2,500 FTE (1,500-3,500) | 71 |
| HUD | +2,500 (2,000-3,000) | 78 |
| ED | +1,800 (1,200-2,000) | 84 |
| SSA | +8,000 restored; +4,000 pre-2025 shortfall | 101, 102 |
| USCIS | +1,500 asylum; about 12,000 legalization hires (fee-funded) | 107, 183 |
| State | +3,000 | 113 |
| CDC | +3,000 | 115 |
| FEMA | +5,000 | 117 |
| NOAA | +2,500 | 120 |
| FTA | +230, FY2029-30 | 122 |
| EPA | +700 | 123 |
| DOE loan office and grid deployment | +400 (300-600) | 125 |
| DOL WHD / OSHA | +1,300 / +700 | 127, 128 |
| IRS FY2029 | 3,000-8,000 hires | 92 |
| Development agency | rehiring about 10,000 | 112 |

These rows carry `fiscal_year` 2026 as a price basis, not a by-when date.

**`dossiers/foundations/democratic-renewal/3-design.md`, part G "By agency" (lines 109-126).** Dollar figures are surge / sustained FY2030-39 / FY2040, $B.

| Agency | Staff added | By when | Money |
|---|---|---|---|
| IRS | about 24,000 enforcement and 6,000 service FTE | July 2030 first need | 8.8 / 94.2 / 12.5 |
| SSA (gross) | about 8,000 restored and 4,000 for the shortfall | mid-2030 | 3.9 / 31.0 / 4.0 |
| CMS | about 2,500 FTE | Jan 1, 2031 | 8.0 / 17.4 / 2.3 |
| HUD base staff | about 2,500 restored | first awards 2030 | 3.0 / 9.9 / 1.3 |
| FEMA | about 5,000 | not dated | 10.0 / 13.0 / 1.7 |
| Labor (WHD, OSHA) | about 1,300 and 700 | WHD at least 1,200 by FY2034 | 0.2 / 4.6 / 0.6 |
| HHS ACF | "several hundred" | 2030-31 school year | 1.0 / 1.9 / 0.2 |
| DOE | not sized | second loan tranche 2033 | 0.2 / 1.9 / 0.2 |
| HRSA, USDA FNS, Fiscal Service | not sized | 2030 | 0.3 / 1.6 / 0.2 |
| USCIS | about 12,000 hires | about Oct 1, 2030 | booked in IMM-1 |
| USDA Rural Development | about 2,000 more, to about 5,000 | 1,000 by FY2031, 2,000 by FY2032 | booked in HOU-14.01 |
| EPA | — | — | booked as CLI-3 |

- Total: "about 54,000 added staff across the six agencies sized" (line 148).
- Pace: about a quarter of each target a year from FY2030 (range a fifth to a third), so most hiring lands by FY2033-34.
- Sustained money: $10.4B in FY2030, $26.8B in FY2034, $31.9B in FY2039.

**`5-delivery.md`.** It has no heading called "part G"; its section 3 ("Capacity delivered to the flagships", lines 130-166) is the delivery side of 3-design's part G. Extra staffing items there:
- OMB delivery unit: 30-50 staff, by January 20, 2029.
- Immigration judges: about 1,670 at peak from 753 on board; EOIR hiring about 250 a year; transfer October 1, 2031.
- NLRB field staff back to the FY2014 level by FY2032.
- WHD investigators at least 1,200 by FY2034.
- IRS: about 8,000 hires a year.
- The surge ends FY2035.

**Also added: `dossiers/home/5-delivery.md` section 2.10 (lines 158-168).** HUD staff for the plan's programs peak at about 1,250 around 2037-40:
- Rental system: 400 by 2031, 700 by 2037.
- Lending office: 50 in 2029, 150 by mid-2030, 200 by 2031.
- Capital programs 150; emergency fund 100; repair and owner programs 100; inspector general 200.
- Non-federal: housing-agency caseworkers 7,500 by 2034, 20,000 by 2039, 30,000 by about 2041; about 1,000 state fund staff.

## Gaps and inconsistencies

1. **Housing award schedule: the model and the dossier differ.** `plan.csv` and the model spread revolving grants evenly ($9B a year, FY2030-37) and loan commitments evenly ($33.3B a year, FY2030-38). The dossier ramps them: grants 3 / 5 / 10 / 10 / 11 / 11 / 11 / 11, loans 10 / 20 / 30 then 40 a year in 2033-38 (`4-specification.md:428, 442`; `5-delivery.md:207-209`). Totals match ($72B, $300B); timing does not. Both are in the CSV, plus two rows I derived by applying the model's spend-out to the dossier ramp (labelled as derived).
2. **Public housing figure.** `4-specification.md:498` says "about $10.5 billion a year for eight years"; the model and `6-cost.md:61` use $7.25B a year above FY2026. They reconcile only if $10.5B includes the $3.2B base.
3. **Section 502 lending.** `4-specification.md:874` gives total loan levels of 1.5 / 2.5 / 3.5 / 4.0; `plan.csv` gives added lending of 0.5 / 1.5 / 2.5 / 3.0.
4. **Repair homes.** The dossier says 220,000-330,000 a year; the model's central is 266,667 a year (133,333 in 2030).
5. **Seven housing lines have no yearly path** (about $168B of FY2030-39, including $123B of tax credits). Any yearly profile for them would have to be assumed.
6. **`7-validation.md:299` says the construction workforce is "not checked here"**; the capital arithmetic assumes no shortage.
7. **The energy plan diverges from current law before 2029.** In the engine, investors look ten years ahead on the price path, so `decided` already has 52 GW of coal in 2029 against 136 under `cl`, and 337 against 278 GW of solar. Additions in 2026-28 are higher too. Differencing plan minus current law from 2029 will miss that.
8. **`ccs` capacity is identical in both energy cases for 2032-34** (2.0 / 4.5 / 7.6 GW); the firm-option start-up ramp binds in both.
9. **Storage looks high from the start.** `stor` jumps from 43.6 GW in 2025 to 133-154 GW in 2026 in both cases; I did not investigate.
10. **Small rounding gaps in the clean-power dossier.** `6-cost.md:75` quotes 31 GW of coal in 2030 and 699 GW of gas in 2040; the model gives 32.3 and 698 (gas there is cc + ct + ccs).
11. **No physical transmission quantity by year exists**, and no fiscal row for CLI-6A (see section 1). The transmission investment credit is inside CLI-5, not separable; the engine hard-codes it as about $9B a year ("30% of about $30bn a year (ASSUMED)").
12. **The engine's credit cost and the booking differ.** CLI-1A-model is $1,038B over FY2030-39 against booked CLI-1 of about $757B. `results.md` calls it a cross-check, not a score.
13. **Transportation is authority, not outlays** (see section 3). `provisions.csv` tags the MOV rows `spendout` / `nondefense`, while `6-cost.md` says they are booked "timed as obligated"; I did not trace which the audit column reflects.
14. **Rail falls from 58.6 in FY2036 to 42.9 a year in FY2037-41** (the model types `214.3/5`), so total program dips in FY2037.
15. **Audit line names are older and coarser than the dossier IDs.** There is no CLI-1A, CLI-6A or per-component HOU line; HOU-1 is one line mixing vouchers with capital. Capital has to come from the housing model's lines, and those are before settlement S11 and `housing_extra`.
16. **The staff-unit rows in the capacity CSV are all evidence of current levels.** The planned additions exist only as text inside dollar rows, with no year-by-year hiring path beyond the IRS ramp and the "quarter a year" assumption.
