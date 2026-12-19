# Receipts by source and the tax expenditure layer (R24.6)

Role: the federal receipts below the budget model's five receipt categories, and beside them the revenue the tax code forgoes, so the scenario app and the item 7 work can name a tax line instead of a category. Status: current, R24.6, December 9, 2026. **Reporting only:** it changes no adopted input, baseline or booked figure, and nothing here enters a total the budget model computes. Every file except this one and `jcx-45-25-table1.txt` is written by `models/tools/budget/receipts/build_receipts.py`; never edit them by hand. `test_receipts.py` beside it holds the checks (run-all.sh step 8h5).

## Files

| File | What it holds | Years |
| --- | --- | --- |
| `by-source.csv` | 17 receipt lines below the five categories: individual income taxes; payroll taxes by fund (Social Security, Medicare, unemployment insurance, railroad retirement, other retirement); corporate income taxes; customs duties; excise taxes by kind (highway, aviation, alcohol, tobacco, stock buybacks, other); Federal Reserve remittances; estate and gift taxes; fees and fines. $B, nominal. **The lines in each category add up exactly to the adopted baseline's category** as `models/data/fiscal-baseline.csv` stores it (to the $1 million, every year) | FY2026-2056 |
| `bridges.csv` | For each category and year, CBO's own lines, CBO's category, the adopted category and the difference, named: `fy2026_actuals` (the preliminary actuals, which `data.py` applies to the categories), `cbo_detail_rounding` (CBO's lines miss its category by its rounding, at most $1 million a line), `fy2036_mix_held` (after FY2036) | FY2026-2056 |
| `tax-expenditures.csv` | JCT's Table 1, all 181 items: revenue forgone by corporations and individuals, FY2025-2029, the budget function, the receipt category it reduces, JCT's footnotes and flags (`under_0.05` for JCT's "[2]", `negligible`, `in_other_provisions`, `negative_2025_29` for JCT's "*"). Column `never_in_totals` is "yes" on every row | FY2025-2029 |
| `item7-tax-candidates.csv` | The four tax candidates of `DEC-2026-12-01-21` (C6-C9 in the review-findings ledger), each priced against what the plan already books, with its status | FY2030-2040 |
| `manifest.json` | The sources and their sha256 | — |
| `cbo_budget_revenue_detail_annual_fy_2026-02.csv` | CBO's revenue file as CBO's repository publishes it, byte for byte (see Sources) | FY1982-2036 |
| `jcx-45-25-table1.txt` | Table 1 of JCX-45-25 as `pdftotext -layout` (poppler 24.02.0) wrote it from JCT's PDF; the source the parser reads. Kept as extracted | — |

## How the lines are built

- **FY2026-2036:** CBO's own lines (each line's share of CBO's category that year) applied to the adopted category. In FY2027-2036 the adopted categories are CBO's, so the lines are CBO's figures, give or take CBO's rounding. In FY2026 the adopted categories carry the preliminary actuals (customs replaced; the other four scaled to the reported total), which spreads over a category's lines in proportion.
- **FY2037-2056:** CBO projects the five categories as shares of GDP and nothing below them, so each line keeps its FY2036 share of its category. That is an assumption, labeled in the file's `basis` column, not a projection: by then Federal Reserve remittances, tobacco and customs could move very differently from their category.
- **Rounding.** Lines are stored in $1 million units, rounded by largest remainder inside each category and year, so the stored lines add up to the stored category exactly. Total receipts can differ from the sum of the five stored categories by the baseline's own rounding (at most $3 million).
- **The tariff adjustments.** ADJ-T1 and ADJ-T2 (`post-february.csv`) sit beside the baseline's categories, in its `adj_deficit` column, not in `rev_customs`, so the customs line here is before them, as the category is. The whole-budget report counts them as lower receipts; the scenario app takes them off its customs line, so its current law by source adds up to the report's (about $71B in FY2040).
- **Individual income taxes stay one line.** CBO's detail for that tax (its table 3) is calendar-year liability, not fiscal-year receipts, so it cannot be put below the line without a model. Corporate income taxes and customs are one line in CBO's file too.

## Tax expenditures: beside receipts, never in them

A tax expenditure is revenue forgone against JCT's benchmark (normal income tax law), estimated one provision at a time with behavior held fixed. So:
- it is **not a receipt** and is never added to receipts, the deficit or debt anywhere in the model or the app;
- items do not add up to a meaningful total (they interact);
- **a repeal raises less than its tax expenditure**, often much less where people can change what they do (capital gains above all). Pricing a repeal needs a revenue estimate, not this table.

The table covers the income taxes only (payroll and excise preferences are outside JCT's list). Each item's `category` says which receipt line it reduces: corporations' columns the corporate income tax, individuals' the individual income tax.

## Item 7's tax candidates

Espen asked for every item 7 candidate to be priced beside G11 (`DEC-2026-12-01-21`). The four on the tax side, FY2040, $B (the file has FY2030-39 and the basis of each):

| Candidate | JCT, FY2029 | Already booked | What is left, FY2040 | Status |
| --- | ---: | --- | ---: | --- |
| C6 Stepped-up basis at death, beyond row G6 | 84.2 | G6, $62.9B in FY2040 ($0.44T FY2030-39), on option D (`DEC-2026-12-18-01`) | at most 70.3 (the floor, the spouse's deferral and the home cap) | Close: booked in G6; the rest is D's design, decided, and an upper bound because a tax expenditure holds behavior fixed |
| C7 Carried interest as ordinary income | inside the 252.1 for gains and dividends | C38 (its REV-TS items include carried interest); HS3 above $1M | 0 | Close: already booked |
| C8 Like-kind exchanges beyond S10 | 10.8 | S10, $4.9B in FY2040; C38's $500K cap (REV-TS9) | at most 12.2 (the deferral kept under the cap) | Close: what is left is kept by design (G12.2) |
| C9 The pass-through deduction (199A) below $450K | 80.8 | G9 above $450K (the 2025 law made 199A permanent; G9 reverses it above $450K) | at most 49.6 (low 42.2); 0.09% of GDP | Priced, not recommended: it falls on small business, which Espen asked the plan to spare (`DEC-2026-11-15-03`) |

C9's share below $450K is JCT's own distribution of the deduction's benefit for 2024 (JCX-32-18, April 23, 2018, table 3: $23.4B of $60.3B below $500,000 of income, 38.8%), an upper bound since JCT's band reaches $500,000; JCT's count of 2022 claims (letter to Senator Warren, June 20, 2025) puts 55% of the benefit above $1 million, against 52% in the projection, so the low end uses 33%. Each tax expenditure is carried past FY2029 with individual income tax receipts, the way the booked revenue rows on the same base grow (`b3-corrections.md`, C3). These are sizes, not JCT scores.

## Sources

| Source | Address | Checksum | Rights |
| --- | --- | --- | --- |
| CBO, *Revenue Projections, by Category* (publication 51138, February 2026; reposted February 26, 2026 to correct tables 7a and 7b), as CBO's standardized CSV | `https://github.com/US-CBO/cbo-data`, file `data/budget/revenue_detail/annual_fy_2026-02.csv` at commit `284a956` (the commit the data layer is pinned to; byte-identical to the repository's current copy on December 9, 2026); cached beside the layer as `cbo_budget_revenue_detail_annual_fy_2026-02.csv` (not in `models/data/cbo/`, every file of which the budget model hashes as its own input; the engine does not read this one) | sha256 `86b5f5ec7142533875b2d69b69dfa5b259cb2b477c37c403a3414012fd04b241` | US government work, public domain |
| The same publication as Espen uploaded it (the cross-check) | `library/intake/2026-11-08/cbo/51138-2026-02-Revenue.xlsx` | sha256 `8f5bf6db…` (that folder's `SHA256SUMS`) | US government work, public domain |
| JCT, *Estimates of Federal Tax Expenditures for Fiscal Years 2025-2029* (JCX-45-25, December 3, 2025; SRC-1266, EV-FIN-001) | `https://www.jct.gov/getattachment/8c830c45-1680-4f7e-a649-2a0106f6b6e3/x-45-25.pdf`, retrieved December 9, 2026 | PDF sha256 `d1532ca4ee461292f206344f790a6869cf60b990d45c635e180a6a3c858c20ab` | US government work, public domain |
| JCT, *Tables Related to the Federal Tax System as in Effect 2017 through 2026* (JCX-32-18, April 23, 2018), table 3 | `https://www.jct.gov/getattachment/6748b9cc-c339-4770-b55f-f1c193bdf054/x-32-18-5091.pdf` | cited only | US government work |
| JCT, letter to Senator Warren on section 199A claims by AGI, June 20, 2025 | `https://www.warren.senate.gov/wp-content/uploads/media/doc/response_from_the_joint_committee_on_taxation_jct_on_millionaires_claiming_199a_deduction.pdf` | cited only | US government work |

JCT is Congress's nonpartisan tax scorekeeper (data and analysis: the tax expenditures are estimates, an analysis by the standards' definition). The 2018 distribution is a projection made with the 2017 law; the 2025 letter's counts of actual claims qualify it toward the top, which is why C9 carries a low end.
