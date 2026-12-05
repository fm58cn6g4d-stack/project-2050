# Delivery capacity: evidence and research notes

Role: the home Espen approved on December 3, 2026 for the evidence behind the delivery-capacity model (`MOD-delivery`, `models/tools/delivery/`; design: `dossiers/foundations/notes/fable-2a-workforce-design.md`, decision 5). Status: holds the findings note and the research notes behind the model. No evidence register yet: the entries (each marked data or analysis, with its source saved under `library/`) are written as each stage of the model adopts a figure.

| Path | What it is |
| --- | --- |
| `findings.md` | **Start here.** The answer for Espen: each initiative on time, tight or late, why, and the recommended plan change; the real-resource calendar |
| `irs-2030-launches.md` | The follow-up to `DEC-2026-12-04-19`: which of the IRS's eleven 2030 launches move (the per-mile charges), and how the voter-registration feed is ready well before the 2030 midterms |
| `research/01-dossier-workforce-inventory.md` | What the dossiers already say about workers, agency staff and physical limits, with file and line |
| `research/02-model-toolkit-inventory.md` | What the existing models can supply to this one, and the toolkit rules a new model follows |
| `research/03-care-workforce-history.md` | Job history, training time and pay response for care occupations (behind stage 1's growth ceilings) |
| `research/04-plan-build-and-spending-by-year.md` | The plan's build and spending by year for housing, clean power, transportation and heat pumps, read from the existing models |
| `research/05-building-trades-and-energy-evidence.md` | Job history, workers per unit built, training pipelines and physical bottlenecks for the building trades and energy |
| `research/06-state-and-federal-change-history.md` | How long big changes took in state and federal offices and how often they slipped (behind stage 3's change-load thresholds) |
| `research/07-federal-agency-hiring-history.md` | How fast federal agencies have grown their staff, from OPM's records 2005-2026 (behind stage 3's hiring calendar) |
| `research/08-physical-limits-evidence.md` | Yearly series and records for wind, solar and battery additions, high-voltage lines, transformers and heat pumps (behind stage 3's physical limits) |
| `research/09-change-events-extraction.md` | Every dated change the dossiers' delivery sections put on an office: counts, undated items and dates that disagree between dossiers |
| `research/10-macro-and-price-evidence.md` | CBO's multiplier ranges, inflation and interest-rate rules of thumb, the 1950-53, 1965-69, 2009-11 and 2021-22 episodes, and sector price episodes (behind stage 4) |
| `research/data/` | The year-by-year tables those notes describe, as CSV |

**How to read the research notes.** They are working papers written by read-only helper agents for Fable session 2a (`session_01UQzgBtFBXucSNWCQkUDcNF`) on December 3, 2026 (notes 01 to 05) and for its successor (`session_01UQzgBwTK82ZdaxQWFzMRvU`) on December 3-4 (notes 06 to 10), kept as written so a later session can pick the work up. They are not evidence entries and nothing in them is adopted until the model's parameter file cites it.
- In notes 03, 05 to 08 and 10 every figure carries a marker: **[P]** read from the primary file or page, **[Pt]** a primary page read through a fetch tool's extraction, **[S]** a secondary source, **[M]** from memory and unverified. Use [M] figures for nothing. Re-check [Pt] and [S] figures before a parameter rests on them.
- Paths under `/tmp/` in the notes were the helpers' scratch folders and no longer exist; the tables they name are in `research/data/`.
- Note 04's energy tables come from re-running the energy model's engine, which does not store capacity by technology; the commands are in the note.

## Where the model stands (all five stages built, December 4, 2026)

`MOD-delivery` 0.9.0 holds every stage of the approved design. The findings and recommended plan changes are in `findings.md`; they are options for Espen and change nothing by themselves. The BAAJA re-run under two capacity paths (0.9.0) is in `dossiers/foundations/notes/baaja-paths.md`. Run the model with `python3 models/tools/delivery/delivery_run.py --print`; its card and changelog are in `models/tools/delivery/`.

**What would come next, if Espen wants it:** rerunning the budget model on any date Espen changes; the evidence register below; the dossier fixes listed in `findings.md`, section 6.

**Known weak points.**
- **Evidence register.** No `evidence.json` exists here yet. The growth ceilings, workers-per-unit figures, agency hiring records and physical series cite public sources by address through the research notes. Each one the model keeps should become an entry with its source saved under `library/`.
- **Thin coefficients.** On-site job-years per megawatt for solar, wind and storage, and installer-years per heat pump, rest on little (their rows in `parameters.csv` say so).
- **Occupation history was read through a fetch tool's extraction, not parsed** (note 05, section A2).
- **The energy model does not store capacity by technology,** and its starting battery stock looks too high (note 04, gaps 7 and 9). `build_paths.csv` rests on a re-run recorded in note 04.
- **Dossier dates disagree in places** (note 09): the child benefit's start (2029 or July 2030), the carbon price's start (January or July 2030).
- **Not counted:** nursing assistants for the nursing-home standard, nurse practitioners and physician assistants, off-site manufacturing, state and local staff, transformers, and where in the country shortages fall.
