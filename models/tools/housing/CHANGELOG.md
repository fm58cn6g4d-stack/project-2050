# MOD-housing: changelog

Role: the version history of the housing model (`models/schema/README.md`, "Versions"). Status: current. Newest first.

## 0.2.0 (2026-12-17)

OUT-04-T1's pool and share (ledger WS-139, `DEC-2026-12-11-11`): `pool_share()` adds `pool_share` to the results: the very low-income renter pool by year from 2023's 19.14 million (EV-HOU-020), grown at `vli_pool_growth` (central 0.37% a year, halfway between the pool held flat at its 2021-23 pace and CBO's household growth; low −0.52% a year, the 2021-23 pace; high 0.74% a year, household growth; the flat pool printed too, as the optimistic reading), and the share assisted, today's programs at their 2023 count (28%, EV-HOU-022) plus the plan's households leased, at the run's leased share and at 0.75. Stage 2's three counts are capped at the financing settlement's 810,000 (`DEC-2026-11-24-09`) in this output; `reach` still prints the uncapped counts (a note for the model's owner, `outcomes-refresh-2026-12.md` part 1.4). Five rows join `market.csv` (group `pool`). A `--leased` override keeps the run's own case under `central` (Codex on #716).
- **Results:** a new output only; no existing figure moves. Central pool: 34.5% in 2036 and 39.3% in 2040 (goals 35% and 40%: both missed, narrowly). Pool flat: 36.2% and 41.8% (met). Pool growing with households: 32.9% and 36.9%. At 0.75 leased, central 33.2% and 37.8%. A results change, so a minor version.

## 0.1.0 (2026-11-25)

First version (stage H step H7; memo H5 A, `DEC-2026-11-25-22`). Rebuilds `dossiers/home/6-cost.md` section 1.2 from its inputs (26 lines built, 9 taken as published), section 1.4's lease-up table, households reached by stage and income band, and the rent readings and supply range from the register. Inputs in `parameters.csv`, `plan.csv`, `published.csv` and `market.csv` on the toolkit's schema; results on the results schema; reproduction and benchmark tables written by the test code.

Results: first results. Housing $807.2 billion over FY2030-39 (6-cost.md: $806 billion, the sum of its rounded lines) and $120.8 billion in FY2040 (6-cost.md: $120 billion; booked $120.5 billion). No booked figure or adopted input changes.
