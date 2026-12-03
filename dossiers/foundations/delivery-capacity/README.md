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
