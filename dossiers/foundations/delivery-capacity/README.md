# Delivery capacity: evidence and research notes

Role: the home Espen approved on December 3, 2026 for the evidence behind the delivery-capacity model (`MOD-delivery`, `models/tools/delivery/`; design: `dossiers/foundations/notes/fable-2a-workforce-design.md`, decision 5). Status: started with stage 2; it holds research notes only. No evidence register yet: the entries (each marked data or analysis, with its source saved under `library/`) are written as each stage of the model adopts a figure.

| Path | What it is |
| --- | --- |
| `research/01-dossier-workforce-inventory.md` | What the dossiers already say about workers, agency staff and physical limits, with file and line |
| `research/02-model-toolkit-inventory.md` | What the existing models can supply to this one, and the toolkit rules a new model follows |
| `research/03-care-workforce-history.md` | Job history, training time and pay response for care occupations (behind stage 1's growth ceilings) |
| `research/04-plan-build-and-spending-by-year.md` | The plan's build and spending by year for housing, clean power, transportation and heat pumps, read from the existing models |
| `research/05-building-trades-and-energy-evidence.md` | Job history, workers per unit built, training pipelines and physical bottlenecks for the building trades and energy |
| `research/data/` | The year-by-year tables those notes describe, as CSV |

**How to read the research notes.** They are working papers written by read-only helper agents for Fable session 2a (`session_01UQzgBtFBXucSNWCQkUDcNF`) on December 3, 2026, kept as written so a later session can pick the work up. They are not evidence entries and nothing in them is adopted until the model's parameter file cites it.
- In notes 03 and 05 every figure carries a marker: **[P]** read from the primary file or page, **[Pt]** a primary page read through a fetch tool's extraction, **[S]** a secondary source, **[M]** from memory and unverified. Use [M] figures for nothing. Re-check [Pt] and [S] figures before a parameter rests on them.
- Paths under `/tmp/` in the notes were the helpers' scratch folders and no longer exist; the tables they name are in `research/data/`.
- Note 04's energy tables come from re-running the energy model's engine, which does not store capacity by technology; the commands are in the note.

## Pickup note for stages 3 to 5 (written December 3, 2026 by Fable session 2a)

Start here if you are the session taking the delivery-capacity model on. Read `charter/STANDARDS.md` and `charter/PROGRESS.md` first, then the design (`dossiers/foundations/notes/fable-2a-workforce-design.md`) and the model's card and changelog (`models/tools/delivery/MODEL-CARD.md`, `CHANGELOG.md`).

**Where it stands.** `MOD-delivery` 0.2.0, exploratory, holds stages 1 and 2 of the design's five: supply and the balance for eight worker groups, with demand for care, child care and health (stage 1) and for building, power, grid, housing, transportation and heat pumps (stage 2), the shared care pool, the schedule sensitivity and the price-pressure flag. Run it with `python3 models/tools/delivery/delivery_run.py --print`. Espen approved the design and its five decisions on December 3 (yes to all; on the sharing rule, light tuning of the weights is allowed where data backs it). The 75-year test for Social Security stays; none of that work touches this model.

**What is left, in the design's order.**
1. **Stage 3, institutions.** Two calendars, not a simulation: staff to hire by agency and year against the fastest each agency has hired, and the count of major system or rule changes landing on the same kind of office in the same year. Inputs are collected in `research/data/agency_staff.csv` and research notes 01 and 04 (section 5). The planned additions exist only as totals with "about a quarter a year"; a year-by-year path has to be assumed and labeled.
2. **Named physical limits** (the design's layer E; deferred from stage 2). Research note 05, section D, has the figures: grid connection queue and completion rate, high-voltage miles built a year against the need, transformer lead times, housing completions, heat-pump shipments. Treat each like a worker group: needed a year, most ever delivered, how fast that can grow.
3. **Stage 4, room in the whole economy and the rest of the price layer.** Sort every booked line (`legacy/sources/recovery-budget-audit.csv`, case `mixed`, about 160 lines) into payments to people, purchases, public pay, building, and spending that replaces private spending; then the two indicators against CBO's output gap. Espen asked on December 3 that inflation risk be shown (`DEC-2026-12-03-12`): sector by year, who bears it, and a rough size from past episodes. Note 05, section A3, has the wage and cost history for construction (2003-06 and 2021-24).
4. **Stage 5, validation and findings.** Run the model on past surges it was not set from (health jobs after the 2014 coverage expansion, home care in the 2010s, construction in 2021-24; the series are in notes 03 and 05) and add them as independent benchmarks. Then one findings note with an entry per initiative and the recommended plan changes, which is also R03's real-resource calendar. Recommendations go to the lead for a decision sheet; they change nothing by themselves.

**Known weak points to fix on the way.**
- **Evidence register.** No `evidence.json` exists here yet. The growth ceilings and workers-per-unit figures cite public series by address. Each one the model keeps should become an entry (data or analysis, source saved under `library/` with `library/fetch_public.py`, a reserved `SRC-` block added to `library/reserved-blocks.csv`).
- **Thin coefficients.** On-site job-years per megawatt for solar, wind and storage, and installer-years per heat pump, rest on little (their rows in `parameters.csv` say so). `www.nrel.gov` was not reachable from the session that gathered them; NREL's JEDI defaults would replace them.
- **Occupation history was read through a fetch tool's extraction, not parsed** (note 05, section A2). Re-read the OEWS files before a decision rests on a ceiling.
- **The first-year step.** The plan's build is above current law from 2030, partly because the energy model's investors act ahead of the law, so every building group faces a jump in its first year. Decide whether to measure the build from 2029 or to phase the first year.
- **The energy model does not store capacity by technology.** `build_paths.csv` rests on a re-run recorded in note 04. Having `MOD-energy` write `cap` to its results would make the input reproducible in the checks.
- **Housing's timing.** The housing model spreads awards evenly; the dossier ramps them. Stage 2 uses the dossier's ramp with the model's spend-out. Note 04 lists this and other mismatches between the housing model and its dossier.
- **Not counted:** nursing assistants for the nursing-home standard (the care dossier has no number), nurse practitioners and physician assistants, off-site manufacturing, and where in the country shortages fall.

**Rules that bit this session.** A note that cites a `DEC-` row not yet on main fails the registry check. A PR that carries a `RUN-` row needs a merge commit, and two sessions appending to `models/runs.csv` will conflict: keep both rows. The lead runs one merge queue; push to an open PR only in its slot.
