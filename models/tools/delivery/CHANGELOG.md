# Delivery-capacity model: changelog

Role: the version history of `MOD-delivery`, newest first, one entry per version under the rule in `models/schema/README.md` ("Versions"). Each entry says how far the headline results moved. Status: current.

## 0.2.0 (2026-12-03)

- **Stage 2:** four worker groups (construction trades, electricians, line workers, heating and cooling installers) and eight building lines for clean power, the grid, housing, transportation and heat pumps, from the plan's build above current law (`build_paths.csv`, `build_paths.py`); the shared care pool (`care_pool`); the schedule sensitivity (`sensitivity`).
- **Fixes from the review of #570:** the growth ceiling is added to baseline growth, not compounded on top of it (Codex); an initiative counts as staffed only from the year its demand stays met (Codex); physicians' demand and supply use one base, BLS's jobs (reviewer); the sharing rule's label says what the code does (reviewer).
- **Results:** stage 1's readings hold: the long-term care benefit two years late, child care and pre-K six years late, nurses and physicians tight but on time. Inside them: home care's shortfall in 2037 is 490,000, not 456,000; physicians needed are 43,000, not 50,000; in the stress case nursing-home nurses are staffed in 2037, not 2032. New: construction trades as a whole are tight but covered (2.0 points a year needed against a ceiling of 2.0); line workers are short in 2030-37; electricians are short in 2030 and heating and cooling installers in 2032. Taken as one pool, home care, child care and nursing homes need 3.6 points a year against a pooled ceiling of 3.0.

## 0.1.0 (2026-12-03)

- **First version** (stage 1 of the design in `dossiers/foundations/notes/fable-2a-workforce-design.md`, approved by Espen on December 3, 2026): the supply layer (BLS's 2025-35 projections by worker group, CBO's labor force, the immigration model's added workers), demand by year for care, child care and health (the care dossier's arithmetic, imported), the balance with years late, and the price-pressure flag.
- **Results:** first results, so nothing moved. Central case: the long-term care benefit (HLT-9) is staffed two years late (2039, not 2037); child care under 3 and pre-K (FAM-2) six years late (2040, not 2034); nurses and physicians for the single health plan are tight but on time. Care, child care and health need about 2.6 million more workers by 2036, against labor force growth of 5.1 million over 2029-36.
