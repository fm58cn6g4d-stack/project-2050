# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.03 trillion (3.75% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.87 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 112.3% of GDP in FY2040 and 100.9% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 118.3% and 117.2%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,560.7 | 6,882.6 |
| Primary spending | 10,806.3 | 16,222.1 | 5,415.8 |
| Primary balance (+ surplus) | -1,128.2 | 338.6 | 1,466.8 |
| Net interest | 2,772.2 | 2,367.9 | -404.4 |
| Total spending | 13,578.6 | 18,590.0 | 5,011.4 |
| Deficit (+ borrowing) | 3,900.5 | 2,029.3 | -1,871.2 |
| Public debt | 71,902.5 | 60,841.9 | -11,060.5 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,367.9B net interest − ($338.6B primary balance) = $2,029.3B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -527.0 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -404.4 |
| Equals the plan’s overall deficit | 2,029.3 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.5 | 0.0 | 1.5 | 2,178.5 |
| 2030 | 2,284.8 | 124.9 | -181.3 | 2.0 | 2,230.4 |
| 2031 | 2,375.4 | 33.4 | -772.6 | -13.3 | 1,622.9 |
| 2032 | 2,535.1 | 61.3 | -721.5 | -41.0 | 1,833.8 |
| 2033 | 2,882.7 | -41.8 | -690.3 | -69.6 | 2,080.9 |
| 2034 | 2,927.2 | -145.1 | -773.2 | -105.0 | 1,903.9 |
| 2035 | 2,894.9 | -150.0 | -679.1 | -143.7 | 1,922.1 |
| 2036 | 3,238.9 | 140.8 | -768.6 | -178.8 | 2,432.2 |
| 2037 | 3,380.2 | -220.2 | -801.6 | -224.3 | 2,134.1 |
| 2038 | 3,558.3 | -255.7 | -838.1 | -277.0 | 2,187.6 |
| 2039 | 3,729.9 | -318.3 | -886.0 | -335.4 | 2,190.2 |
| 2040 | 3,900.5 | -527.0 | -939.9 | -404.4 | 2,029.3 |
| 2041 | 4,102.4 | -586.9 | -987.6 | -484.3 | 2,043.5 |
| 2042 | 4,353.0 | -650.6 | -1,036.5 | -573.9 | 2,091.9 |
| 2043 | 4,580.3 | -718.1 | -1,150.5 | -673.0 | 2,038.7 |
| 2044 | 4,834.5 | -777.5 | -1,201.5 | -781.4 | 2,074.2 |
| 2045 | 5,090.3 | -841.7 | -1,273.0 | -899.6 | 2,076.0 |
| 2046 | 5,357.8 | -909.8 | -1,334.8 | -1,029.7 | 2,083.4 |
| 2047 | 5,651.7 | -977.9 | -1,458.7 | -1,171.0 | 2,044.1 |
| 2048 | 5,950.8 | -1,041.1 | -1,504.4 | -1,323.7 | 2,081.5 |
| 2049 | 6,278.2 | -1,105.9 | -1,561.9 | -1,487.1 | 2,123.3 |
| 2050 | 6,602.8 | -1,155.1 | -1,604.8 | -1,662.5 | 2,180.4 |
| 2051 | 6,967.2 | -1,195.7 | -1,649.8 | -1,849.9 | 2,271.8 |
| 2052 | 7,359.8 | -1,239.4 | -1,695.0 | -2,049.7 | 2,375.8 |
| 2053 | 7,719.2 | -1,286.2 | -1,739.6 | -2,259.8 | 2,433.6 |
| 2054 | 8,135.4 | -1,337.4 | -1,789.1 | -2,482.8 | 2,526.2 |
| 2055 | 8,573.0 | -1,385.5 | -1,842.1 | -2,720.0 | 2,625.5 |
| 2056 | 9,015.5 | -1,442.9 | -1,955.4 | -2,975.2 | 2,641.9 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 112.3% of GDP in FY2040 and 100.9% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 118.3% of GDP in FY2040 and 117.2% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.8% of GDP in FY2040 and 116.3% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.5 | -354.2 | 116.4 | 116.4 | 116.4 | 109.8 | 6.28 | 109.8 |
| 2031 | 109.6 | 176.5 | 107.4 | 400.3 | 404.7 | 110.6 | 4.92 | 110.6 |
| 2035 | 111.2 | 252.5 | -82.8 | 1,288.9 | 1,418.7 | 114.3 | 4.75 | 114.0 |
| 2040 | 112.3 | 311.8 | -0.0 | 2,692.1 | 3,242.6 | 118.3 | 4.53 | 117.8 |
| 2045 | 109.3 | 432.8 | -0.6 | 4,589.3 | 6,002.0 | 118.6 | 4.19 | 118.0 |
| 2050 | 105.1 | 463.7 | 40.1 | 7,101.0 | 10,053.5 | 118.0 | 3.94 | 117.2 |
| 2056 | 100.9 | 367.3 | 44.9 | 9,633.7 | 15,614.6 | 117.2 | 3.82 | 116.3 |

A positive balance is a surplus. Every year is in `models/data/whole-federal-debt-two-ways.csv`.

## Scope and reading the signs

- The first two cases are the **entire federal budget**, including existing programs, trust-fund cash flows and net interest. Internal transfers are not new external resources.
- **Deficit:** spending including interest minus revenue. Positive means borrowing; negative means an overall surplus. A negative change means a smaller deficit, not necessarily a surplus.
- **Primary balance:** revenue minus non-interest spending. Positive means a primary surplus. This can coexist with an overall deficit.
- **Debt:** debt held by the public, not gross federal debt. Trust-fund reserves are separate accounts; do not add selected reserves to public debt to invent a gross-debt total.
- Dollar figures are nominal, not constant purchasing power. GDP shares use the same denominator for both cases; the change rows are percentage-point changes.
- These are conventional model paths, not official CBO/JCT/SSA scores. They retain the recovery model’s gross-flow approximations, current-law adjustments and fund-economic translations.

## Every year, nominal $B

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 6,260.9 | 7,015.0 | -754.1 | 1,344.3 | 8,359.3 | 2,098.5 | 38,663.9 |
| 2029 | Booked plan | 6,461.8 | 7,294.4 | -832.6 | 1,345.8 | 8,640.2 | 2,178.5 | 38,743.9 |
| 2029 | Change | 200.9 | 279.4 | -78.5 | 1.5 | 280.9 | 80.0 | 80.0 |
| 2030 | Current law | 6,533.8 | 7,363.8 | -830.0 | 1,454.8 | 8,818.6 | 2,284.8 | 40,924.9 |
| 2030 | Booked plan | 7,345.1 | 8,118.7 | -773.6 | 1,456.8 | 9,575.5 | 2,230.4 | 40,950.5 |
| 2030 | Change | 811.3 | 754.9 | 56.4 | 2.0 | 756.9 | -54.4 | 25.6 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,741.0 | 8,802.6 | -61.6 | 1,561.3 | 10,363.9 | 1,622.9 | 42,536.4 |
| 2031 | Change | 1,935.0 | 1,195.8 | 739.2 | -13.3 | 1,182.4 | -752.6 | -726.9 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,282.3 | 9,456.9 | -174.6 | 1,659.2 | 11,116.1 | 1,833.8 | 44,325.0 |
| 2032 | Change | 2,218.5 | 1,558.2 | 660.3 | -41.0 | 1,517.3 | -701.2 | -1,428.2 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,190.3 | 10,522.9 | -332.6 | 1,748.3 | 12,271.2 | 2,080.9 | 46,346.8 |
| 2033 | Change | 2,867.2 | 2,135.0 | 732.1 | -69.6 | 2,065.4 | -801.8 | -2,229.9 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,312.1 | 11,379.5 | -67.4 | 1,836.6 | 13,216.0 | 1,903.9 | 48,181.9 |
| 2034 | Change | 3,714.1 | 2,795.8 | 918.3 | -105.0 | 2,690.8 | -1,023.3 | -3,253.2 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,720.0 | 12,724.5 | -4.5 | 1,917.6 | 14,642.1 | 1,922.1 | 50,034.4 |
| 2035 | Change | 4,821.8 | 3,992.7 | 829.1 | -143.7 | 3,848.9 | -972.8 | -4,226.1 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,533.2 | 13,952.8 | -419.6 | 2,012.6 | 15,965.4 | 2,432.2 | 52,400.3 |
| 2036 | Change | 5,308.9 | 4,681.0 | 627.9 | -178.8 | 4,502.2 | -806.7 | -5,032.7 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,507.5 | 14,540.6 | -33.2 | 2,101.0 | 16,641.6 | 2,134.1 | 54,485.2 |
| 2037 | Change | 5,941.5 | 4,919.7 | 1,021.8 | -224.3 | 4,695.4 | -1,246.1 | -6,278.9 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,141.8 | 15,139.2 | 2.6 | 2,190.2 | 17,329.4 | 2,187.6 | 56,640.2 |
| 2038 | Change | 6,221.3 | 5,127.6 | 1,093.7 | -277.0 | 4,850.6 | -1,370.7 | -7,649.6 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,812.6 | 15,723.2 | 89.4 | 2,279.5 | 18,002.7 | 2,190.2 | 58,812.9 |
| 2039 | Change | 6,518.6 | 5,314.3 | 1,204.3 | -335.4 | 4,978.8 | -1,539.8 | -9,189.3 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,560.7 | 16,222.1 | 338.6 | 2,367.9 | 18,590.0 | 2,029.3 | 60,841.9 |
| 2040 | Change | 6,882.6 | 5,415.8 | 1,466.8 | -404.4 | 5,011.4 | -1,871.2 | -11,060.5 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,275.8 | 16,862.6 | 413.2 | 2,456.8 | 19,319.4 | 2,043.5 | 62,887.1 |
| 2041 | Change | 7,191.6 | 5,617.1 | 1,574.5 | -484.3 | 5,132.8 | -2,058.8 | -13,119.4 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,013.3 | 17,554.1 | 459.1 | 2,551.0 | 20,105.2 | 2,091.9 | 64,978.8 |
| 2042 | Change | 7,511.5 | 5,824.4 | 1,687.2 | -573.9 | 5,250.5 | -2,261.0 | -15,380.4 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,836.7 | 18,232.4 | 604.3 | 2,643.1 | 20,875.4 | 2,038.7 | 67,018.2 |
| 2043 | Change | 7,898.7 | 6,030.1 | 1,868.6 | -673.0 | 5,357.1 | -2,541.5 | -17,921.9 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,612.9 | 18,957.2 | 655.7 | 2,729.9 | 21,687.1 | 2,074.2 | 69,091.9 |
| 2044 | Change | 8,237.1 | 6,258.2 | 1,978.9 | -781.4 | 5,476.8 | -2,760.3 | -20,682.3 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,417.3 | 19,676.5 | 740.8 | 2,816.7 | 22,493.3 | 2,076.0 | 71,167.5 |
| 2045 | Change | 8,586.6 | 6,471.9 | 2,114.7 | -899.6 | 5,572.3 | -3,014.3 | -23,696.6 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,248.6 | 20,424.5 | 824.1 | 2,907.5 | 23,332.0 | 2,083.4 | 73,251.3 |
| 2046 | Change | 8,939.9 | 6,695.2 | 2,244.6 | -1,029.7 | 5,665.5 | -3,274.4 | -26,971.0 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,138.9 | 21,189.7 | 949.2 | 2,993.3 | 24,183.0 | 2,044.1 | 75,296.9 |
| 2047 | Change | 9,350.7 | 6,914.0 | 2,436.6 | -1,171.0 | 5,743.1 | -3,607.6 | -30,578.6 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,990.8 | 21,995.1 | 995.7 | 3,077.2 | 25,072.3 | 2,081.5 | 77,379.2 |
| 2048 | Change | 9,703.4 | 7,157.8 | 2,545.6 | -1,323.7 | 5,834.1 | -3,869.3 | -34,447.9 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,855.4 | 22,817.1 | 1,038.2 | 3,161.5 | 25,978.6 | 2,123.3 | 79,503.0 |
| 2049 | Change | 10,069.4 | 7,401.6 | 2,667.8 | -1,487.1 | 5,914.5 | -4,154.9 | -38,602.8 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,748.6 | 23,679.5 | 1,069.1 | 3,249.5 | 26,929.0 | 2,180.4 | 81,683.5 |
| 2050 | Change | 10,443.4 | 7,683.4 | 2,760.0 | -1,662.5 | 6,021.0 | -4,422.5 | -43,025.2 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,684.2 | 24,614.5 | 1,069.7 | 3,341.4 | 27,956.0 | 2,271.8 | 83,954.5 |
| 2051 | Change | 10,828.7 | 7,983.2 | 2,845.5 | -1,849.9 | 6,133.3 | -4,695.4 | -47,720.6 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,650.2 | 25,587.7 | 1,062.5 | 3,438.3 | 29,026.0 | 2,375.8 | 86,329.9 |
| 2052 | Change | 11,221.1 | 8,286.8 | 2,934.4 | -2,049.7 | 6,237.1 | -4,984.0 | -52,704.7 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,639.1 | 26,535.7 | 1,103.4 | 3,537.0 | 30,072.7 | 2,433.6 | 88,765.6 |
| 2053 | Change | 11,625.9 | 8,600.0 | 3,025.8 | -2,259.8 | 6,340.2 | -5,285.6 | -57,990.3 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,677.1 | 27,565.8 | 1,111.3 | 3,637.5 | 31,203.3 | 2,526.2 | 91,293.1 |
| 2054 | Change | 12,047.2 | 8,920.7 | 3,126.4 | -2,482.8 | 6,437.9 | -5,609.2 | -63,599.5 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,727.7 | 28,611.2 | 1,116.5 | 3,742.0 | 32,353.2 | 2,625.5 | 93,917.8 |
| 2055 | Change | 12,480.1 | 9,252.6 | 3,227.5 | -2,720.0 | 6,532.5 | -5,947.6 | -69,547.1 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,909.2 | 29,698.2 | 1,211.0 | 3,853.0 | 33,551.1 | 2,641.9 | 96,560.2 |
| 2056 | Change | 12,999.6 | 9,601.4 | 3,398.3 | -2,975.2 | 6,626.1 | -6,373.5 | -75,920.6 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.78 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.64 | 21.71 | -2.07 | 3.90 | 25.61 | 5.97 | 109.52 |
| 2030 | Change | 2.17 | 2.02 | 0.15 | 0.01 | 2.02 | -0.15 | 0.07 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.68 | -0.16 | 4.02 | 26.70 | 4.18 | 109.59 |
| 2031 | Change | 4.99 | 3.08 | 1.90 | -0.03 | 3.05 | -1.94 | -1.87 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.05 | 23.48 | -0.43 | 4.12 | 27.60 | 4.55 | 110.05 |
| 2032 | Change | 5.51 | 3.87 | 1.64 | -0.10 | 3.77 | -1.74 | -3.55 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.38 | 25.18 | -0.80 | 4.18 | 29.36 | 4.98 | 110.89 |
| 2033 | Change | 6.86 | 5.11 | 1.75 | -0.17 | 4.94 | -1.92 | -5.34 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.08 | 26.24 | -0.16 | 4.23 | 30.47 | 4.39 | 111.09 |
| 2034 | Change | 8.56 | 6.45 | 2.12 | -0.24 | 6.20 | -2.36 | -7.50 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.26 | 28.27 | -0.01 | 4.26 | 32.53 | 4.27 | 111.16 |
| 2035 | Change | 10.71 | 8.87 | 1.84 | -0.32 | 8.55 | -2.16 | -9.39 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.97 | 29.87 | -0.90 | 4.31 | 34.18 | 5.21 | 112.18 |
| 2036 | Change | 11.37 | 10.02 | 1.34 | -0.38 | 9.64 | -1.73 | -10.77 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.93 | 30.00 | -0.07 | 4.33 | 34.33 | 4.40 | 112.40 |
| 2037 | Change | 12.26 | 10.15 | 2.11 | -0.46 | 9.69 | -2.57 | -12.95 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.10 | 30.10 | 0.01 | 4.35 | 34.45 | 4.35 | 112.60 |
| 2038 | Change | 12.37 | 10.19 | 2.17 | -0.55 | 9.64 | -2.73 | -15.21 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.29 | 30.12 | 0.17 | 4.37 | 34.49 | 4.20 | 112.68 |
| 2039 | Change | 12.49 | 10.18 | 2.31 | -0.64 | 9.54 | -2.95 | -17.61 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.57 | 29.95 | 0.63 | 4.37 | 34.32 | 3.75 | 112.32 |
| 2040 | Change | 12.71 | 10.00 | 2.71 | -0.75 | 9.25 | -3.45 | -20.42 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.73 | 30.00 | 0.74 | 4.37 | 34.37 | 3.64 | 111.87 |
| 2041 | Change | 12.79 | 9.99 | 2.80 | -0.86 | 9.13 | -3.66 | -23.34 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.88 | 30.10 | 0.79 | 4.37 | 34.47 | 3.59 | 111.41 |
| 2042 | Change | 12.88 | 9.99 | 2.89 | -0.98 | 9.00 | -3.88 | -26.37 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.13 | 30.13 | 1.00 | 4.37 | 34.50 | 3.37 | 110.76 |
| 2043 | Change | 13.05 | 9.97 | 3.09 | -1.11 | 8.85 | -4.20 | -29.62 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.20 | 1.04 | 4.35 | 34.55 | 3.30 | 110.08 |
| 2044 | Change | 13.12 | 9.97 | 3.15 | -1.24 | 8.73 | -4.40 | -32.95 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.37 | 30.23 | 1.14 | 4.33 | 34.56 | 3.19 | 109.34 |
| 2045 | Change | 13.19 | 9.94 | 3.25 | -1.38 | 8.56 | -4.63 | -36.41 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.28 | 1.22 | 4.31 | 34.59 | 3.09 | 108.59 |
| 2046 | Change | 13.25 | 9.92 | 3.33 | -1.53 | 8.40 | -4.85 | -39.98 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.67 | 30.31 | 1.36 | 4.28 | 34.59 | 2.92 | 107.71 |
| 2047 | Change | 13.38 | 9.89 | 3.49 | -1.68 | 8.22 | -5.16 | -43.74 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.74 | 30.37 | 1.37 | 4.25 | 34.62 | 2.87 | 106.83 |
| 2048 | Change | 13.40 | 9.88 | 3.51 | -1.83 | 8.05 | -5.34 | -47.56 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.79 | 30.41 | 1.38 | 4.21 | 34.62 | 2.83 | 105.96 |
| 2049 | Change | 13.42 | 9.86 | 3.56 | -1.98 | 7.88 | -5.54 | -51.45 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.85 | 30.47 | 1.38 | 4.18 | 34.65 | 2.81 | 105.11 |
| 2050 | Change | 13.44 | 9.89 | 3.55 | -2.14 | 7.75 | -5.69 | -55.37 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.92 | 30.59 | 1.33 | 4.15 | 34.74 | 2.82 | 104.33 |
| 2051 | Change | 13.46 | 9.92 | 3.54 | -2.30 | 7.62 | -5.84 | -59.30 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.99 | 30.71 | 1.28 | 4.13 | 34.84 | 2.85 | 103.62 |
| 2052 | Change | 13.47 | 9.95 | 3.52 | -2.46 | 7.49 | -5.98 | -63.26 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.04 | 30.76 | 1.28 | 4.10 | 34.87 | 2.82 | 102.91 |
| 2053 | Change | 13.48 | 9.97 | 3.51 | -2.62 | 7.35 | -6.13 | -67.23 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.12 | 30.87 | 1.24 | 4.07 | 34.95 | 2.83 | 102.24 |
| 2054 | Change | 13.49 | 9.99 | 3.50 | -2.78 | 7.21 | -6.28 | -71.23 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.16 | 30.95 | 1.21 | 4.05 | 35.00 | 2.84 | 101.60 |
| 2055 | Change | 13.50 | 10.01 | 3.49 | -2.94 | 7.07 | -6.43 | -75.24 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.30 | 31.04 | 1.27 | 4.03 | 35.06 | 2.76 | 100.91 |
| 2056 | Change | 13.59 | 10.03 | 3.55 | -3.11 | 6.92 | -6.66 | -79.34 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$527.0B** (positive here means a margin). The whole federal budget has the **$2,029.3B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `e7c0c7ab6a7195a5c07e455d13c59c8b5f56ddb6c91cf5b35cd199cb27854cd3`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
