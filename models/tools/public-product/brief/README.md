# The state of the plan: the plain public brief

Role: the content, checks and tests of "The state of the plan" (`public/site/plan.html`), the plain public brief on where Project 2050 stands (`DEC-2026-12-04-27`, item 24; review-findings ledger RF-048; design note `dossiers/foundations/notes/fable-open-review.md`, section 6). Status: **draft for Espen's review, December 9, 2026. Not published or deployed**; any public release needs Espen's own review (`DEC-2026-11-25-19`, step H11).

A newcomer reads it in about ten minutes. It opens with the plan's aims and outcomes (Espen, December 9, lead session: lead with positive aims and suggested outcomes, not internal benchmark technicalities): the promises kept, households below the top ahead on average, the debt falling to under the goal by 2056 against current law's rise, and the deficit shrinking, while still borrowing every year. Then what each flagship and foundation commits to, what households gain and pay, the whole federal budget against current law, and a box on what is still being worked out, in plain words (the plan's own tighter debt target not yet reached, the sized risks with no automatic backup and the return-plan trims named for them, long-term care's start date, what is at L1, L2 and L3, and the smaller open items).

## Files

| File | Role |
| --- | --- |
| `plan.json` | The page's text, with `{c:id}` and `{o:id}` marks; the brief's own claims (each traced to an exact passage) and model outputs |
| `figures.py` | Reads the brief's outputs: H10's `cell` and `passage` (`../day/outputs.py`), plus `table` (a cell of a generated Markdown table), `count` (rows of a CSV), `levels` (the agenda register by home and level), `series` (a chart's years) and `derived` (a difference of two figures) |
| `build_brief.py` | The content checks and the page body; `--check`, `--report`, `--pin`. The site builder (`../site/build_site.py`) writes the page with the rest of the site, in its design and with one evidence register |
| `anchors.lock.json` | The brief's passages pinned to a commit on main (lines and file hashes), as the front door's lock does |
| `test_brief.py` | The tests: every figure traces; a typed figure, an unworded estimate, a source outside the dossiers and a banned phrase fail; a moved debt path, household table or risk size moves the page; a stale page fails the check; the honest box lists every sized risk without a backup; the page links both ways |

## How the figures stay current

The brief types no figure. Every number in its reading text comes from a mark in the same block (a table or a tile group counts as one block):

- **Model outputs** (`{o:id}`), read when the page is built: the front door's (`../day/day.json`: the debt path, the FY2040 deficit, A2, B3, F2, the 75-year balance, the goal and the aim) and the brief's own: the whole federal budget against current law (`models/data/whole-federal-budget.csv`), debt counted without the funds' surpluses (`whole-federal-debt-two-ways.csv`), each fifth's gain and the middle fifth's channels (the household note's generated table), the risk sizes (the risk register's generated table) and counts (`risks.csv`), and the agenda's levels (`agenda/agenda.csv`). The gap to the aim and the room under the goal are worked from them.
- **Claims** (`{c:id}`): the front door's (dossier sections 1-8), cited by their IDs, and the brief's own, which may also cite a dossier's notes and memos, the risk register and the charter's decision log, plan and standards.

A booking that moves any of these moves the page at its next build; until `public/site/` is rebuilt, `build_brief.py --check` and `build_site.py --check` fail. When a cited passage changes, `--report` names the claims to reread; re-pin with `build_brief.py --pin origin/main` after rereading. **Rebuild the page at each stage boundary** (`python3 models/tools/public-product/site/build_site.py`), reread the "not settled" box, and commit.

## Commands

```bash
python3 models/tools/public-product/brief/build_brief.py --check   # the brief traces and plan.html is current
python3 models/tools/public-product/brief/test_brief.py             # the tests
python3 models/tools/public-product/site/build_site.py              # rebuild the whole site, the brief included
node models/tools/public-product/site/browser_check.cjs --shots     # the browser checks and review screenshots
```

## Not wired into the checks yet

As with the site (`../site/README.md`), these are not in `.github/scripts/run-checks.sh` or `models/tools/run-all.sh`; wiring them in is H11's tier-3 PR. The right home is `run-all.sh` with `--report`, so a booking that moves a figure is reported rather than failing someone else's PR.

## Validation record (December 9, 2026)

- `build_brief.py --check` passes: the page cites 118 evidence entries, 56 shared with the day page and 62 its own (its 13 claims, with 30 passages in 7 files pinned to `10954d2`, main after #662, and its model outputs); `test_brief.py` 16 tests pass, including checks that each sentence resting on a comparison still holds (each named risk exceeds the room under the goal, the peak sits above the end point, every fifth below the top is ahead); `build_site.py --check` passes; `test_site.py` 15 tests pass; `build_day.py --check` and `test_day.py` pass.
- `browser_check.cjs` passes in Chromium on all four pages at 320, 390, 768, 1024 and 1440 px, with the keyboard, no-JavaScript, reduced-motion and dark-mode checks, and the brief's own: its contents links, the chart's table view and its colors in dark mode.
- The chart's two lines pass the color-blind separation and contrast checks of the dataviz validator; the navy line fails its lightness and chroma band (it is the design's ink color), so the current-law line is also dashed, both lines are labeled at their ends, and a table view carries every figure.
- An independent read of the page against its sources (a separate agent, given the page and the register, not this README) checked each sentence for claims running ahead of their passages. It found 17 points (dates stated without their conditions, the debt "falling" when it first rises, the losers understated, the backup's cost to households left out, the surtax's third point missing, jargon); each was fixed within its sources, and the PR lists them.
- Not claimed: a screen-reader session, Safari or Firefox, or a human comprehension test.
