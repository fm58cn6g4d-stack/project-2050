# Grid simulator: changelog

Role: the version history of `MOD-grid`, newest first. Status: current.

## 0.5.1 (2026-12-25)

No run and no result of the main cases changed. Fixes from the review of #783: in the page's design mode, an old result clears when the design changes, gas plants already built can be removed (oldest first), and removing an existing plant saves its upkeep instead of its whole building cost (a plant the design itself added still comes off in full). A run that isn't fully solved can no longer be saved, a change to any committed input marks old runs as out of date, and the national demand files rebuild from named commits. A new check covers data centers that are waiting to connect. The comparison figures now come from `MOD-energy` 0.4.0, and the finding on the clean standard's payments compares them with the new booking (`DEC-2026-12-24-05`). The Bills tab has the regional check's new figures (#786).

## 0.5.0 (2026-12-25)

All runs redone, because the clean standard and state standards were charged on all the power the grid carries instead of on sales, which are 7.9% lower. That had made the standard's payments more than twice too high, and the plan too clean after 2040. Also added: a page on every power source and tool, ten runs of sources the plan holds low or leaves out, what a new clean source would have to cost, and the regional check's electric bills. The plan's payments over 2031-39 fell from $204 billion to about $95 billion, and its 2050 clean share from 95% to 93%.

## 0.4.0 (2026-12-24)

All 223 runs redone. Changes: wind on land grows from each zone's own record; no new reactors where state law blocks them, and a yearly limit elsewhere; pairs run to 2050; sets of three policies in the quick estimate; two tests of faster connections together with data center turn-down. National clean shares moved by half a point at most.

## 0.3.1 (2026-12-24)

The runs are the same as 0.3.0. Changes: a shortage in a storm week is now shared over hours and zones, so its worst hour is well defined (energy short is unchanged; worst hours fell, for example from 26 to 24 GW in the Mid-Atlantic's 2040 storm); a finding that put a 2050 shortage in Texas was wrong, it is in New York and New England; the 70% and 90% clean standard test, dropped by mistake from 0.3.0, is back; a page that compares any two runs; a test of every region without its neighbors (`gridsim/alone.py`).

## 0.3.0 (2026-12-24)

Changes from 0.2.0: PJM's own test of whether it has enough plants, with its ratings, requirement and prices; the December 23 decisions moved from tests into the plan; data center turn-down only for sites connecting after the act; tests with PJM's demand forecast and with no new gas; a page on the Mid-Atlantic shortage.

## 0.2.0 (2026-12-23)

Changes from 0.1.0: connection growth from the 2005-2025 record (6.4% a year, was an assumed 5%); the permitting law's connection rules only where its signed text applies them; long storage starts storm weeks full; tests of the December 23 choices and of faster connections; a region-by-region comparison with the regional design. Built from public data and the project's files; the regional design is main `6fe58e7` or later.
