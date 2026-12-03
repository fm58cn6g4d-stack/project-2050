# Fable review: briefs for sessions 1 and 2 (draft 3)

Status: final, scoped with Espen on December 2, with advice from a Fable consult; committed at the pause on December 3. It runs at the pause after the queued bookings merge, before R24.4 starts. Session 1 runs first. Session 2 starts only after Espen has read session 1's report and set session 2's priorities from it.

## Shared rules (both sessions)

- **Recorded decisions stand.** A session may flag one as risky, with evidence, but not change it. Espen decides.
- **Reporting:** lead every figure with the whole federal budget, and never call a general-fund margin a surplus. Write in plain language for Espen, who is not a programmer and uses they/them.
- **Numbers:** don't quote them from this brief. Read them from `models/data/whole-federal-budget.csv` and the generated outputs, because the queued bookings move them.
- **Limits:**
  - no labels;
  - no edits to `charter/PROGRESS.md`, which the lead keeps;
  - no starting other sessions;
  - one PR per deliverable.
- **Report-back:** the lead, which turns questions for Espen into a decision sheet.

## Session 1: assessment

**Goal: find what would most change Espen's decisions.** A fresh, independent look at Project 2050: what is strong, what is weak, what is missing, and what should change before the next big builds (the R24.4 scenario app, R03, the R07–R17 strategy batch, stage H). Choose your own path.

**How to start:**
1. Read the lead's facts-only page (`dossiers/foundations/notes/fable-review-facts.md`), then `charter/STANDARDS.md`, `charter/PLAN.md`, `charter/outcomes.md` and `charter/decisions.md`, then whatever the work needs.
2. Form your own list of concerns **before** reading the "Known gaps" and "Questions for Espen" sections of `charter/PROGRESS.md`.
3. You may run the existing models, scripts and tests read-only to reproduce figures. Don't change code, models or inputs. An independent reproduction of the FY2040 whole-budget bridge is the most valuable single check.

**Optional starting hypotheses.** These are not a checklist; drop or replace any of them.
1. **Do the few load-bearing assumptions fail together?** Health's national budget holding, and the joint revenue-yield risk, which has no backstop. See `dossiers/foundations/fair-financing/2-settlement.md` part 5.
2. **Is the 110% debt goal (`DEC-2026-11-25-13`) still operative,** or is each booking quietly spending it? Compare the booked path with `notes/dynamic-results.md`.
3. **What is inside the "other primary residual"** in the FY2040 bridge (`notes/whole-federal-budget.md`)? Trace it to funds and rows, and check for money counted twice between the health fund, dedicated funds, state payments and the general fund.
4. **Do bookings overlap on the same base?** Three places to look:
   - the top-end base (health's first call, the wealth tax and stack cap, the surtax, deduction limits);
   - carbon-fee money (dividend, transition help, fuel taxes);
   - state money (health maintenance of effort, the long-term care share, housing and transportation conditions).
   Evidence: `models/data/inputs/ledger-revenue.csv`, `ledger-conflicts.csv`, `settlement.json`, `notes/states-2026-11-20.md`.
5. **Who loses or is missing?**
   - Working-age households without children against the B3 goal (`notes/household-learnings.md`).
   - Individual-market workers.
   - The "who must be reached" groups in `charter/outcomes.md`, checked against actual provisions.
6. **Goals without programs, and programs without goals.**
   - `charter/outcomes.md` has no numerical targets. What minimum targets would make "adds up to the outcomes" testable?
   - `notes/account-trajectory-insights.md` section 5 lists programs with no plan row.
7. **Can it all be delivered at once, in real resources?** Workers and state capacity in 2029–36, across care, housing, clean power and immigration.
8. **Do the timing and enactment assumptions agree?** Check `notes/fy2029-coverage-review.md`, `dossiers/scenario/4-2029-plan.md` and the reconciliation limits.
9. **Is the evidence under the biggest numbers thin, stale or single-source?** Look at fair financing's grade-C entries and the scores made before the 2025 tax law (`1-audit.md` item 22).

**The lead's views, sealed.** The lead's own views on what is going well and badly are in `dossiers/foundations/notes/fable-review-lead-views.md`. Open them only **after** your ranked findings are drafted, then add a short section, "Where I differ from the lead".

**Deliverable:** one analysis note in one PR.
1. **One page for Espen first:** at most seven findings. For each, say what it would change and how confident you are.
2. **The evidence:** each claim marked "verified (ran or read)" or "inferred", with file paths.
3. **The two or three recorded decisions you would reopen first,** and why.
4. **Questions for Espen,** and a ranked priority list for session 2.
5. **What you did not look at.**

**Review:** the standing reviewer checks file paths and arithmetic only, not conclusions, so the independent view isn't edited toward the house view.

## Session 2: process and tools (design, approval, then build)

**Goal:** make the way the project works, and its software tools, serve Espen better. Session 1's priority list and Espen's reading of it set the order.

Areas to cover:
- **Process.** The lead, reviewer and worker setup, the tiers and merge gate, and the usage each PR costs. What to keep, what is ceremony, and what keeps breaking (for example the frozen-PR stall on #558).
- **Tools.**
  - The budget engine, the account ledger and explorer (R24), the separate model scripts and the full rebuild.
  - A design for the scenario app (R24.4), from `DEC-2026-12-01-23`, `-24` and `DEC-2026-12-02-02`: edit by account and by program group from one shared state, with the views updating each other; the FY2036 share-of-GDP hold; scenarios stored in the app; a structured-text export that can scope PRs.
- **Ease of pickup.** How the board, the decisions file and the dossiers could be easier for Espen and for new sessions to read.

**Steps:**
1. Write a design document: the current state, the problems, the proposed design and a staged build plan. Then stop. The lead brings it to Espen.
2. Build after Espen approves, in staged PRs. Every model change keeps the toolkit's version, CHANGELOG and RUN rules, and leads with the whole budget.

## The lead's prep at the pause

1. **The facts-only page.**
   - A map: what each directory is, generated versus hand-written files, current versus superseded.
   - Headline numbers, each with its file and generating command, and no adjectives.
   - Decided versus open, by ID, with Espen's tests (D3, D4-B, F2, B3, the 110% goal) stated as rules.
   - What the reviewer and the Gemini review examined, as scope rather than conclusions.
   - Queued changes that will move numbers.
   - Espen's directions, verbatim.
   - No rankings, and no "going well" or "risky" language.
2. **The lead's sealed views,** written before session 1 starts.
3. **Board fixes first,** so session 1 doesn't read stale lines: the budget-model section's old $2.21T / 114.5%, and the settlement summary's "There is no VAT".
4. **Commit this brief, the facts-only page and the sealed views** in one PR, before session 1 starts.
