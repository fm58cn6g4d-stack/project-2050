# What else I would fix about Project 2050

Role: an open-ended review by the Fable 2b session (`session_01UQzgBu7vFUnGrzBJe8RrXA`), written for Espen (they/them) at their request of December 4, 2026. Status: a note for Espen's review; its counts are as of December 4, before #578 and #581 merged; it decides nothing, changes no file but this one, and proposes no figure of its own.

**The whole federal budget first.** As booked, the overall federal deficit is $2,303.8B (4.25% of GDP) in FY2040. Debt held by the public is 116.05% of GDP in FY2040 and 113.50% in FY2056, 13.5 points above the goal of under 100% (`DEC-2026-12-03-01`). Nothing here moves those figures. The general fund's margin is a separate measure and not a surplus.

**How to read this.** Eight items, ranked by how much I think each matters, with my reason and a rough size. "Small" is one session, "medium" is two to four, "large" is a week or more. It leaves out what is already under way: the debt account and cost line (merged in #573), the gate's goal list (stage 2, waiting for its slot), the risk register, the decision sheet's shelves, the workforce model and the states' re-check. The last section says what I checked and what is only an impression.

## The short version

1. The plan does not yet meet its own debt goal, and it should stop taking new bookings until it does.
2. No one outside the project has checked anything. That is now the largest risk to the numbers.
3. Figures are quoted far more precisely than the models can support.
4. The records have grown too large for a session to read, and for you to use.
5. No table shows how much of the booked spending rests on finished designs.
6. The public case is far behind the arithmetic it is meant to rest on.
7. Every PR pays for the full nine-minute rebuild, even a one-file note.
8. The old tree is still load-bearing, six weeks after it was declared read-only.

## 1. Close the debt gap before booking anything else

**What I see.** The goal is under 100% of GDP in FY2056. The booked plan is at 113.5%. Closing the gap takes savings or revenue of about 0.54% of GDP a year, phased in over FY2032–36 (about $294B in FY2040). That is the arithmetic of `dossiers/foundations/notes/fable-2b-design.md`, part 2. Every figure the project publishes until then describes a plan that fails its own test. Meanwhile bookings kept arriving: five bookings and one re-estimate (#561) added 3.25 points between November 30 and December 3.

**What I would do.**
- Make the financing review (R07–R17) the next piece of work, ahead of new bookings. A booking that cannot wait carries its offset.
- Bring it to you as two or three complete packages, each of which reaches the goal, and not as a dozen separate items. Item-by-item decisions are how the gap opened: each one looked small.
- Decide the margin at the same time (item 3). A plan that lands at 99.9% has not met the goal in any useful sense.

**Why first.** Until this is settled, the take-home results, the fund balances and the public case all rest on a plan that will change by about $300B a year. Work done on top of it will be redone.

**Size:** large. It is the main work of the next stage, not a fix.

## 2. Get someone outside to check the load-bearing numbers

**What I see.** The models register (`models/toolkit.csv`) lists eight models. None is released; five are "working" and three "exploratory". The outside-review criterion reads "fail" for all eight. Every review so far has been one AI session reading another's work, nearly always from the same vendor, under the same instructions. The reviewer catches real errors. But sessions that share training and a brief tend to share blind spots, and a shared blind spot passes every check. The plan (`charter/PLAN.md`, section 5) says outside reviewers need you, because agents never contact other people. So far it has not happened.

**What I would do.**
- Pick the three numbers the plan leans on hardest. My candidates: the cost of the single health plan and its financing; the share of employers' health savings that reaches pay, which the take-home headline A2 depends on; and the states' payment. You may choose others.
- Have a session prepare a review packet for each: five pages, the claim, the method, the evidence, and the three ways it could be wrong. You decide who reads it.
- In the meantime, send every booking PR to a reviewer from a different vendor (Codex or Gemini) as well as the Claude reviewer. The gate already supports this. The Codex comments on #573 found fourteen real defects the Claude review had not.

**Why second.** The estimation-bias audit will test the numbers from inside. Only an outside reader can test whether the inside view is tilted.

**Size:** small for the sessions (one per packet). The real cost is your time and one reader's.

## 3. State figures with the precision they have

**What I see.** The plan's own starting diagnosis (section 2) was "precise arithmetic on vague designs produces churn". The project still does it:
- Debt is tracked to a thousandth of a point and deficits to $0.1B.
- The household model's own validation table has 23 benchmarks, and 14 miss (the register's note on `MOD-household`).
- The risks in the design note's draft table are worth 5 to 23 points of FY2056 debt each. The debt account I built polices changes of 0.05 point.

That last pair is not a contradiction: the account is bookkeeping, so that drift cannot pass unseen. But a reader could take the bookkeeping's precision for the forecast's.

**What I would do.**
- Give every headline a range beside its central figure, built from the risk register once stage 3 exists.
- State the debt goal with a margin: for example, "under 100% in the central case and under a stated ceiling if the two largest risks both go wrong". The margin is your decision. Without one, a plan at 99.9% counts as a pass.
- In text for readers, round debt to the nearest point and deficits to the nearest $10B. Keep the decimals in the data files.

**Size:** medium. It depends on the risk register (stage 3).

## 4. Shrink the records to what a session, and you, can read

**What I see.**
- The decision log holds 394 decisions made since October 28, an average of about ten a day. The file is 343,000 characters. A session cannot read it whole without spending a large part of its working memory, so sessions search it and risk missing a later decision that replaced the one they found.
- The board says it "holds no history". It is 46,000 characters, and most of the first screen lists former sessions.
- `models/toolkit.csv` carries each model's history in a notes column, which the plan's own rule ("canonical files carry no history") forbids.
- Leads hand over at about 600,000 to 750,000 tokens, which has happened about thirty times (the board lists 31 former lead and reviewer sessions). Each handover loses some context. Large records make that happen sooner.

**What I would do.** Beyond the "rules in force" page and the board trim already planned (stages 4 and 5):
- Split the decision log by month. Keep one short current file: only decisions still in force, one line each, grouped by subject.
- Move former sessions off the board entirely. Git has them.
- Move the register's notes into each model's changelog.
- Set a budget: the three files every session must read (standards, board, rules in force) fit in 15,000 words together, and a check fails when they do not.

**Why it matters.** The repository is the project's only memory. If the memory is too large to read, each session works from a partial copy, and partial copies disagree.

**Size:** medium. Mechanical, but the registry checker resolves decision IDs, so it has to learn the new layout.

## 5. Show how much of the booked spending rests on finished designs

**What I see.** The agenda lists 536 items: 65 at L3 (specified), 216 at L2 (design), 253 at L1 (direction) and 2 at L0. The plan says "a direction can be approved as a direction; its cost is not booked as if it were a specified program". I could not find a table that says what share of booked FY2040 spending and revenue sits at each level. If a large share is at L1 or L2, the headline deficit is firmer on paper than in fact, and the churn the plan warned about is still ahead.

**What I would do.** One generated table: booked FY2040 dollars by specification level, spending and revenue apart, with the ten largest lines below L3 named. It becomes the work list for specification, ordered by money.

**Size:** small, if the ledger's rows map cleanly to agenda items. I have not checked that they do.

## 6. Bring the public case up to date, honestly

**What I see.** The project's purpose (section 1) is to argue for a vision and give people the means to make it real. `public/` holds 20 files. Six weeks of work has gone almost entirely into arithmetic and process. Nothing in the repository lets a newcomer read, in ten minutes, what the plan does for a household, what it costs, and what is still unsettled.

**What I would do.** One plain "state of the plan" brief, rebuilt from the generated figures at each stage boundary: what each flagship commits to, what a typical household gains and pays, the whole budget, and an honest box saying the plan is 13.5 points from its own debt goal and how that will be closed. It doubles as the page you read to see whether the project still says what you mean it to say.

**Size:** medium. It should follow item 1's package decision, or say plainly that the financing is open.

## 7. Stop charging every PR for the full rebuild

**What I see.** `run-checks.sh` rebuilds every model and takes about nine minutes. It ran in full on #572, which added one note and touched no model, input or generated file. With merges strictly one at a time, and each PR updating at its slot, nine minutes per update is a real ceiling on a day's merges. It also spends usage, and usage limits have stopped work more than once.

**What I would do.** A fast path in the checks: when a PR changes no file under `models/`, `.github/` or a generated output, run the registry and document checks only (well under a minute). The gate already classifies changed paths, so the list of what counts exists.

**Size:** small. Tier 3, since it edits `.github/`. It needs care: a wrong skip list would let drift through, so the full rebuild still runs on main after each merge.

## 8. Finish leaving the old tree

**What I see.** `legacy/` was declared unchanged and read-only on October 28. Since then 94 commits have touched it. The common rebuild refers to it 16 times, generated outputs are still written into `legacy/index/`, and the gate's rules page lives in `legacy/governing/`. Until stage 2 the gate's debt headline came from the legacy fiscal model's 190.8%. Two generations of budget model run side by side on every check, which is part of why the rebuild takes nine minutes.

**What I would do.** List what the current plan still reads from `legacy/`, move those few files to their proper homes, and stop building the rest in the checks. Then the rule "anything not in the six current folders is not current" becomes true.

**Size:** large and mechanical, with a real risk of breaking a check. It ranks last because nothing is wrong in the figures because of it. It makes every other task slower and gives new sessions a false map.

## What I would leave alone

- **The merge gate, the tiers and your label.** They work. This week's friction came from pushes after approval and from side-by-side merges, and both now have rules.
- **The dossier structure and the evidence registers.** There are 3,471 evidence entries across nine registers, and the structure is sound. The weakness is outside checking (item 2), not the format.
- **The one-at-a-time merge queue.** It is slower per PR and faster overall, because nothing is redone.

## What I checked and what I did not

- **Counted from the files on December 4:** decisions (394), agenda levels (536 items), evidence entries (3,471), model statuses and the review criterion, file sizes, commits touching `legacy/` since October 28 (94), files under `public/` (20).
- **From my own work this week:** the rebuild's time, the gap arithmetic, the Codex findings on #573, the legacy headline.
- **Not checked:**
  - I did not read the public pages, only counted them.
  - I did not read the dossiers' content for this note, so item 5 is a question, not a finding.
  - I did not test whether the ledger maps to agenda items.
  - I read only the Claude sessions' side of the process.
- **Impressions, not measurements:** that sessions miss superseding decisions (item 4), and that outside review would find shared blind spots (item 2). Both are risks I would expect, and I have one example of each kind: the trust-fund cushion decision that stayed in the log after you withdrew it, and the fourteen defects a second vendor found in #573.
