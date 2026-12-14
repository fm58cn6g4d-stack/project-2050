# The site builder (stage H step H10)

Role: builds `public/site/` from H8's content (`../day/`) and H9's design (`../design/`, direction C, the working direction, `DEC-2026-11-25-34`). Status: **research preview** (step H11, `DEC-2026-12-12-02`): published from main to GitHub Pages by `.github/workflows/pages.yml` once Espen approves the H11 PR, with a "Research preview" label at the top of every page. A full public release still waits on Espen's own review (`DEC-2026-11-25-19`).

## Files

| File | Role |
| --- | --- |
| `build_site.py` | Writes `index.html`, `plan.html` (the state of the plan, from `../brief/`), `toolkit.html`, `claims.html`, `claims.json`, `site.css`, `site.js`, `art/`, `fonts/` and `manifest.json` into `public/site/`; `--check` fails if they are not what it would write, `--report` only warns |
| `site.css` | Direction C's layout and type; the build puts `tokens.json`'s light and dark colors in front of it as CSS variables |
| `site.js` | The one enhancement: choose whose day to follow, and mark the hour in view. Without it every family's day shows, one after another |
| `art/build_art.js` | Draws the 24 illustrations, one per family moment, to `design/briefs.md`, with the people from `design/people/people.js`. Original flat SVG: no words, flags, emblems, real places or likenesses; walls swap for dark mode inside the SVG |
| `art/*.svg` | The pictures it writes (committed, so the build needs no Node) |
| `fonts/` | Space Grotesk and Atkinson Hyperlegible, Latin subsets as WOFF2, from the Fontsource packages, with their SIL Open Font License texts |
| `browser_check.cjs` | Playwright: every page (the brief included) at 320, 390, 768, 1024 and 1440 px (no horizontal scroll, body text at least 18 px, one `h1`, alt text, 44 px touch targets, every link and anchor resolves); the keyboard path (skip link first, visible focus, Enter and Space choose a family, Enter opens a scene, a deep link picks its family); JavaScript off (all three days show, scenes open, links jump); reduced motion (no smooth scroll, no animation); dark mode; and no request leaves the local server. `--shots` writes the review screenshots and `review-sha256.txt` |
| `test_site.py` | The builder's tests: the committed site is current, the money figures are the model outputs and move with them, every figure is in the register, every moment has its picture, the toolkit lists every model with its stage and the never-official-scores line, nothing outside the repository is loaded |

## How the figures stay current

- **Dossier figures** carry `{c:id}` and trace to a passage in a dossier's sections 1-8, pinned in `../day/anchors.lock.json` (now `b8daf57`, main after #660). `build_day.py --report` lists the claims to reread when a cited file changes.
- **The money scene's headline figures** carry `{o:id}` (`../day/outputs.py`, the `outputs` block in `day.json`): the debt path (FY2040, FY2050, FY2056, and FY2056 under current law) and the deficit (FY2030, FY2040, FY2056, and FY2056 under current law) from `models/data/whole-federal-budget.csv`; A2, B3, F2 and the 75-year Social Security balance from `models/data/goals.csv`; B3's highest year from the stage 2 close memo's passage. The build reads them each time it runs, so a booking that moves them makes `build_site.py --check` fail until the site is rebuilt.
- **The state of the plan** (`plan.html`, `../brief/README.md`) reads its figures the same way, from more outputs (the whole budget against current law, the household note's and the risk register's generated tables, the agenda's levels), and shares the evidence register: its entries follow the day page's.
- **The toolkit page** reads `models/toolkit.csv`, `models/release-criteria.csv` and each model card ("What it answers", "What it cannot answer", the lead of each "Limits" and "Known issues" bullet). A model is a **research preview** when every one of the eleven criteria passes, and **released** only once its status says so after Espen's review; anything short of that is **in development**, with how many criteria it meets.

## In the project's checks (step H11)

`.github/scripts/run-checks.sh` runs `build_day.py --check`, `build_brief.py --check`, `build_site.py --check`, `test_day.py`, `test_brief.py` and `test_site.py` on both paths, full and fast (under two seconds together), so a page cannot drift from the model outputs and passages it reads. **A PR that moves a figure the pages show fails until the site is rebuilt:** run `python3 models/tools/public-product/site/build_site.py`, read the diff and commit `public/site/` in the same PR. A cited passage that changes only warns (`REVIEW ...`); one that disappears fails. The browser check needs Playwright and stays a manual step before each release.

## The research-preview label and publishing

- Every page carries the label under the top bar, written in `build_site.py` (`PREVIEW`): what the site is, that the plan is still being built, and that the figures are the project's estimates, never official scores (PLAN 3.4). `test_site.py` checks it is on every page, before the content, and that no page still calls itself an unpublished draft. Pages keep `noindex` until a full public release.
- `.github/workflows/pages.yml` publishes `public/site/` (tracked files only, without the `review-*` screenshots) to https://fm58cn6g4d-stack.github.io/project-2050/. `main-checks.yml` calls it after the full checks pass on main; it publishes only main's newest commit, runs `build_site.py --check` again first, and publishes nothing, without failing, while the repository's Pages source is not "GitHub Actions". Every link is relative, so the subpath works (`test_site.py` checks it).

## Validation record (December 9, 2026)

- `build_site.py --check` passes; `test_site.py` 14 tests pass (15 since the brief, December 9); `build_day.py --check` passes (96 claims, 208 passages in 37 files, pinned to `b8daf57`); `test_day.py` 25 tests pass.
- `browser_check.cjs` passes in Chromium on all three pages at all five widths, with the keyboard, no-JavaScript, reduced-motion and dark-mode checks; no outside request.
- Not claimed: a screen-reader session, Safari or Firefox, a human comprehension test, or WCAG certification. Text over pictures is avoided by design; `design/check_tokens.py` covers the color pairs.
