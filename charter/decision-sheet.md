# The decision sheet: one sheet, three shelves

Role: the form in which a round of decisions reaches Espen (they/them). Status: current; adopted on Espen's answer of December 3 to the design in `dossiers/foundations/notes/fable-2b-design.md`, 4.4 ("go with fable's recommendations on all six"; question 4). The rule is in `charter/STANDARDS.md`, "Decision memos". The lead fills this in; a worker hands the lead its items under "For the board".

**The whole federal budget first.** Every sheet opens with the booked figures: the overall federal deficit in FY2040 ($B and % of GDP), debt held by the public in FY2040 and FY2056, the gap to under 100%, and the debt account's balance. `python3 models/tools/goal_cost.py` prints them.

## Shelf 1. Commitments: Espen decides each one

Anything that changes what the plan promises, who pays, or a goal. At most about five a sheet, largest first by its cost line.

For each item:
- **The question,** in one plain sentence.
- **Options,** two to four, with the recommendation marked.
- **Cost to the goals, per option:** the line from `goal_cost.py --estimate`, marked as an estimate.
- **What stays open** if this is not answered now.

An item belongs here, whatever its size seems, when any of these is true:
- it moves FY2056 debt by 0.05 point or more;
- it moves A2 by 1 point or more, B3 by 0.5 point or more, or the 75-year balance by 0.1% of taxable payroll or more, or crosses a goal's pass line (an F2 fifth falling behind, B3 past 10%) (`DEC-2026-12-04-36`);
- it adds or removes a program;
- it changes or replaces a recorded decision.

## Shelf 2. Consent items: adopted as recommended unless Espen strikes one

Accounting conventions, labels, presentation and tool behavior. One line each:

| # | Item | Recommendation | Cost to the goals |
| --- | --- | --- | --- |
| 1 | … | … | none (confirmed by the tool) |

Espen answers "OK to all", or names the ones to pull up to shelf 1. Nothing on this shelf is adopted before Espen has answered the sheet. Each item still gets its own entry in the decision log, marked "consent item".

## Shelf 3. For information: nothing asked

Decisions agents took under the standards ("Agents decide: project elements in service of those goals"), listed so Espen can object. One line each, with the PR.

## After the answer

- The lead waits for the whole sheet, records it in one PR that changes the decision records only, and asks for the label once.
- A decision that replaces or changes an earlier one adds a row to `charter/decision-status.csv`. If a rule in force changes, the same PR edits `charter/rules-in-force.csv`.
- A decision that mentions revenue but books nothing gets its row in `models/bookings/decided-revenue-not-a-source.csv`.
