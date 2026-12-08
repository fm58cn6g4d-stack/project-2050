# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.53 trillion (4.67% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.37 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 117.7% of GDP in FY2040 and 120.2% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 122.7% and 132.7%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,435.6 | 6,757.5 |
| Primary spending | 10,806.3 | 16,492.2 | 5,685.9 |
| Primary balance (+ surplus) | -1,128.2 | -56.6 | 1,071.6 |
| Net interest | 2,772.2 | 2,473.6 | -298.6 |
| Total spending | 13,578.6 | 18,965.8 | 5,387.3 |
| Deficit (+ borrowing) | 3,900.5 | 2,530.2 | -1,370.2 |
| Public debt | 71,902.5 | 63,739.3 | -8,163.2 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,473.6B net interest − ($-56.6B primary balance) = $2,530.2B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -160.0 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -298.6 |
| Equals the plan’s overall deficit | 2,530.2 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 99.1 | -181.3 | 1.5 | 2,204.0 |
| 2031 | 2,375.4 | 53.2 | -765.6 | -13.9 | 1,649.2 |
| 2032 | 2,535.1 | 93.0 | -709.6 | -40.1 | 1,878.3 |
| 2033 | 2,882.7 | 4.3 | -665.1 | -66.5 | 2,155.4 |
| 2034 | 2,927.2 | -89.1 | -722.9 | -98.3 | 2,016.9 |
| 2035 | 2,894.9 | 76.4 | -743.8 | -131.5 | 2,096.0 |
| 2036 | 3,238.9 | 338.0 | -745.7 | -158.5 | 2,672.7 |
| 2037 | 3,380.2 | 254.5 | -776.5 | -188.1 | 2,670.2 |
| 2038 | 3,558.3 | 242.1 | -811.4 | -218.4 | 2,770.6 |
| 2039 | 3,729.9 | 202.8 | -858.6 | -252.5 | 2,821.6 |
| 2040 | 3,900.5 | -160.0 | -911.6 | -298.6 | 2,530.2 |
| 2041 | 4,102.4 | -202.4 | -957.9 | -357.4 | 2,584.6 |
| 2042 | 4,353.0 | -247.4 | -1,005.5 | -423.6 | 2,676.4 |
| 2043 | 4,580.3 | -296.1 | -1,117.9 | -497.7 | 2,668.5 |
| 2044 | 4,834.5 | -335.8 | -1,167.3 | -579.3 | 2,752.1 |
| 2045 | 5,090.3 | -377.7 | -1,236.8 | -668.7 | 2,807.1 |
| 2046 | 5,357.8 | -424.4 | -1,296.4 | -767.4 | 2,869.6 |
| 2047 | 5,651.7 | -470.3 | -1,417.9 | -875.1 | 2,888.3 |
| 2048 | 5,950.8 | -511.3 | -1,461.1 | -992.2 | 2,986.2 |
| 2049 | 6,278.2 | -553.0 | -1,516.0 | -1,117.4 | 3,091.8 |
| 2050 | 6,602.8 | -578.5 | -1,556.7 | -1,251.8 | 3,215.9 |
| 2051 | 6,967.2 | -594.6 | -1,599.6 | -1,395.2 | 3,377.8 |
| 2052 | 7,359.8 | -613.6 | -1,642.6 | -1,547.7 | 3,555.9 |
| 2053 | 7,719.2 | -635.1 | -1,684.9 | -1,708.0 | 3,691.3 |
| 2054 | 8,135.4 | -660.2 | -1,731.9 | -1,877.8 | 3,865.5 |
| 2055 | 8,573.0 | -680.9 | -1,782.4 | -2,058.3 | 4,051.4 |
| 2056 | 9,015.5 | -709.9 | -1,893.1 | -2,252.5 | 4,160.0 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 117.7% of GDP in FY2040 and 120.2% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 122.7% of GDP in FY2040 and 132.7% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 122.2% of GDP in FY2040 and 131.8% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.8 | 6.21 | 109.8 |
| 2031 | 109.6 | 176.5 | 100.4 | 393.3 | 397.7 | 110.6 | 4.97 | 110.6 |
| 2035 | 112.1 | 214.8 | 0.0 | 1,251.2 | 1,374.9 | 115.1 | 5.23 | 114.6 |
| 2040 | 117.7 | 221.3 | -0.0 | 2,233.4 | 2,736.0 | 122.7 | 5.26 | 122.2 |
| 2045 | 118.7 | 324.0 | -1.1 | 3,623.6 | 4,838.7 | 126.1 | 5.08 | 125.5 |
| 2050 | 118.8 | 333.7 | 36.8 | 5,517.7 | 7,971.0 | 129.0 | 5.00 | 128.2 |
| 2056 | 120.2 | 207.3 | 40.5 | 7,145.1 | 11,981.1 | 132.7 | 5.09 | 131.8 |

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
| 2029 | Booked plan | 6,461.8 | 7,293.9 | -832.1 | 1,345.8 | 8,639.8 | 2,178.0 | 38,743.4 |
| 2029 | Change | 200.9 | 278.9 | -78.0 | 1.5 | 280.4 | 79.5 | 79.5 |
| 2030 | Current law | 6,533.8 | 7,363.8 | -830.0 | 1,454.8 | 8,818.6 | 2,284.8 | 40,924.9 |
| 2030 | Booked plan | 7,380.9 | 8,128.6 | -747.7 | 1,456.3 | 9,584.9 | 2,204.0 | 40,923.6 |
| 2030 | Change | 847.1 | 764.8 | 82.3 | 1.5 | 766.3 | -80.8 | -1.2 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,741.4 | 8,829.9 | -88.4 | 1,560.8 | 10,390.6 | 1,649.2 | 42,535.9 |
| 2031 | Change | 1,935.4 | 1,223.1 | 712.4 | -13.9 | 1,209.2 | -726.2 | -727.5 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,278.9 | 9,497.1 | -218.3 | 1,660.1 | 11,157.2 | 1,878.3 | 44,368.9 |
| 2032 | Change | 2,215.1 | 1,598.5 | 616.6 | -40.1 | 1,558.3 | -656.7 | -1,384.2 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,184.7 | 10,588.7 | -404.0 | 1,751.4 | 12,340.1 | 2,155.4 | 46,465.3 |
| 2033 | Change | 2,861.6 | 2,200.9 | 660.7 | -66.5 | 2,134.3 | -727.3 | -2,111.5 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,304.4 | 11,478.0 | -173.6 | 1,843.3 | 13,321.3 | 2,016.9 | 48,413.3 |
| 2034 | Change | 3,706.4 | 2,894.3 | 812.1 | -98.3 | 2,796.0 | -910.4 | -3,021.8 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,710.4 | 12,876.6 | -166.2 | 1,929.8 | 14,806.4 | 2,096.0 | 50,439.7 |
| 2035 | Change | 4,812.2 | 4,144.8 | 667.4 | -131.5 | 4,013.3 | -798.9 | -3,820.8 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,522.5 | 14,162.3 | -639.8 | 2,032.9 | 16,195.2 | 2,672.7 | 53,046.2 |
| 2036 | Change | 5,298.1 | 4,890.5 | 407.6 | -158.5 | 4,732.0 | -566.1 | -4,386.9 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,241.0 | 14,774.0 | -532.9 | 2,137.2 | 16,911.2 | 2,670.2 | 55,667.1 |
| 2037 | Change | 5,675.1 | 5,153.1 | 522.0 | -188.1 | 4,965.0 | -710.1 | -5,097.0 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,864.5 | 15,386.4 | -521.9 | 2,248.8 | 17,635.1 | 2,770.6 | 58,405.2 |
| 2038 | Change | 5,944.1 | 5,374.8 | 569.3 | -218.4 | 5,156.4 | -787.7 | -5,884.7 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,523.9 | 15,983.0 | -459.1 | 2,362.4 | 18,345.5 | 2,821.6 | 61,209.2 |
| 2039 | Change | 6,229.9 | 5,574.1 | 655.8 | -252.5 | 5,321.5 | -908.3 | -6,793.0 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,435.6 | 16,492.2 | -56.6 | 2,473.6 | 18,965.8 | 2,530.2 | 63,739.3 |
| 2040 | Change | 6,757.5 | 5,685.9 | 1,071.6 | -298.6 | 5,387.3 | -1,370.2 | -8,163.2 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,145.1 | 17,146.0 | -0.9 | 2,583.7 | 19,729.7 | 2,584.6 | 66,325.4 |
| 2041 | Change | 7,060.9 | 5,900.5 | 1,160.4 | -357.4 | 5,543.1 | -1,517.8 | -9,681.0 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,876.9 | 17,852.0 | 24.9 | 2,701.3 | 20,553.3 | 2,676.4 | 69,001.6 |
| 2042 | Change | 7,375.2 | 6,122.3 | 1,252.9 | -423.6 | 5,698.6 | -1,676.6 | -11,357.6 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,694.5 | 18,544.7 | 149.8 | 2,818.4 | 21,363.1 | 2,668.5 | 71,670.8 |
| 2043 | Change | 7,756.5 | 6,342.5 | 1,414.1 | -497.7 | 5,844.8 | -1,911.7 | -13,269.3 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,464.8 | 19,284.9 | 179.9 | 2,932.0 | 22,216.9 | 2,752.1 | 74,422.4 |
| 2044 | Change | 8,089.0 | 6,585.9 | 1,503.1 | -579.3 | 6,006.5 | -2,082.5 | -15,351.8 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,263.2 | 20,022.6 | 240.6 | 3,047.7 | 23,070.3 | 2,807.1 | 77,229.2 |
| 2045 | Change | 8,432.5 | 6,818.0 | 1,614.5 | -668.7 | 6,149.3 | -2,283.2 | -17,635.0 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,088.3 | 20,788.0 | 300.3 | 3,169.9 | 23,957.9 | 2,869.6 | 80,099.2 |
| 2046 | Change | 8,779.6 | 7,058.8 | 1,720.8 | -767.4 | 6,291.4 | -2,488.2 | -20,123.1 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 21,972.3 | 21,571.5 | 400.8 | 3,289.1 | 24,860.6 | 2,888.3 | 82,988.9 |
| 2047 | Change | 9,184.0 | 7,295.8 | 1,888.3 | -875.1 | 6,420.6 | -2,763.4 | -22,886.5 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,817.7 | 22,395.1 | 422.6 | 3,408.8 | 25,803.9 | 2,986.2 | 85,975.9 |
| 2048 | Change | 9,530.3 | 7,557.8 | 1,972.5 | -992.2 | 6,565.6 | -2,964.6 | -25,851.2 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,675.6 | 23,236.2 | 439.4 | 3,531.2 | 26,767.4 | 3,091.8 | 89,068.2 |
| 2049 | Change | 9,889.6 | 7,820.6 | 2,069.0 | -1,117.4 | 6,703.3 | -3,186.4 | -29,037.5 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,562.0 | 24,117.7 | 444.3 | 3,660.2 | 27,777.9 | 3,215.9 | 92,284.2 |
| 2050 | Change | 10,256.8 | 8,121.7 | 2,135.1 | -1,251.8 | 6,869.9 | -3,386.9 | -32,424.5 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,490.7 | 25,072.3 | 418.4 | 3,796.2 | 28,868.5 | 3,377.8 | 95,661.3 |
| 2051 | Change | 10,635.1 | 8,440.9 | 2,194.2 | -1,395.2 | 7,045.8 | -3,589.4 | -36,013.8 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,449.6 | 26,065.3 | 384.3 | 3,940.2 | 30,005.5 | 3,555.9 | 99,216.8 |
| 2052 | Change | 11,020.5 | 8,764.3 | 2,256.2 | -1,547.7 | 7,216.6 | -3,803.9 | -39,817.7 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,431.1 | 27,033.5 | 397.6 | 4,088.8 | 31,122.4 | 3,691.3 | 102,910.2 |
| 2053 | Change | 11,417.9 | 9,097.9 | 2,320.0 | -1,708.0 | 7,389.9 | -4,027.9 | -43,845.7 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,461.5 | 28,084.5 | 377.0 | 4,242.5 | 32,327.0 | 3,865.5 | 106,777.0 |
| 2054 | Change | 11,831.6 | 9,439.5 | 2,392.1 | -1,877.8 | 7,561.7 | -4,269.9 | -48,115.6 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,504.3 | 29,152.0 | 352.3 | 4,403.8 | 33,555.8 | 4,051.4 | 110,827.7 |
| 2055 | Change | 12,256.7 | 9,793.4 | 2,463.4 | -2,058.3 | 7,735.1 | -4,521.6 | -52,637.2 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,677.7 | 30,261.9 | 415.8 | 4,575.7 | 34,837.6 | 4,160.0 | 114,988.1 |
| 2056 | Change | 12,768.2 | 10,165.1 | 2,603.0 | -2,252.5 | 7,912.6 | -4,855.5 | -57,492.7 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.74 | 21.74 | -2.00 | 3.89 | 25.63 | 5.89 | 109.45 |
| 2030 | Change | 2.27 | 2.05 | 0.22 | 0.00 | 2.05 | -0.22 | -0.00 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.75 | -0.23 | 4.02 | 26.77 | 4.25 | 109.59 |
| 2031 | Change | 4.99 | 3.15 | 1.84 | -0.04 | 3.12 | -1.87 | -1.87 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.58 | -0.54 | 4.12 | 27.70 | 4.66 | 110.16 |
| 2032 | Change | 5.50 | 3.97 | 1.53 | -0.10 | 3.87 | -1.63 | -3.44 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.37 | 25.33 | -0.97 | 4.19 | 29.52 | 5.16 | 111.17 |
| 2033 | Change | 6.85 | 5.27 | 1.58 | -0.16 | 5.11 | -1.74 | -5.05 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.06 | 26.46 | -0.40 | 4.25 | 30.71 | 4.65 | 111.62 |
| 2034 | Change | 8.55 | 6.67 | 1.87 | -0.23 | 6.45 | -2.10 | -6.97 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.24 | 28.61 | -0.37 | 4.29 | 32.89 | 4.66 | 112.06 |
| 2035 | Change | 10.69 | 9.21 | 1.48 | -0.29 | 8.92 | -1.77 | -8.49 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.95 | 30.32 | -1.37 | 4.35 | 34.67 | 5.72 | 113.56 |
| 2036 | Change | 11.34 | 10.47 | 0.87 | -0.34 | 10.13 | -1.21 | -9.39 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.38 | 30.48 | -1.10 | 4.41 | 34.89 | 5.51 | 114.84 |
| 2037 | Change | 11.71 | 10.63 | 1.08 | -0.39 | 10.24 | -1.46 | -10.52 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.55 | 30.59 | -1.04 | 4.47 | 35.06 | 5.51 | 116.11 |
| 2038 | Change | 11.82 | 10.69 | 1.13 | -0.43 | 10.25 | -1.57 | -11.70 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.74 | 30.62 | -0.88 | 4.53 | 35.15 | 5.41 | 117.27 |
| 2039 | Change | 11.94 | 10.68 | 1.26 | -0.48 | 10.20 | -1.74 | -13.01 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.34 | 30.45 | -0.10 | 4.57 | 35.01 | 4.67 | 117.67 |
| 2040 | Change | 12.48 | 10.50 | 1.98 | -0.55 | 9.95 | -2.53 | -15.07 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.50 | 30.50 | -0.00 | 4.60 | 35.10 | 4.60 | 117.98 |
| 2041 | Change | 12.56 | 10.50 | 2.06 | -0.64 | 9.86 | -2.70 | -17.22 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.65 | 30.61 | 0.04 | 4.63 | 35.24 | 4.59 | 118.31 |
| 2042 | Change | 12.64 | 10.50 | 2.15 | -0.73 | 9.77 | -2.87 | -19.47 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.90 | 30.65 | 0.25 | 4.66 | 35.31 | 4.41 | 118.45 |
| 2043 | Change | 12.82 | 10.48 | 2.34 | -0.82 | 9.66 | -3.16 | -21.93 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.01 | 30.72 | 0.29 | 4.67 | 35.40 | 4.38 | 118.57 |
| 2044 | Change | 12.89 | 10.49 | 2.39 | -0.92 | 9.57 | -3.32 | -24.46 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.13 | 30.76 | 0.37 | 4.68 | 35.45 | 4.31 | 118.66 |
| 2045 | Change | 12.96 | 10.48 | 2.48 | -1.03 | 9.45 | -3.51 | -27.09 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.26 | 30.82 | 0.45 | 4.70 | 35.51 | 4.25 | 118.74 |
| 2046 | Change | 13.01 | 10.46 | 2.55 | -1.14 | 9.33 | -3.69 | -29.83 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.43 | 30.86 | 0.57 | 4.71 | 35.56 | 4.13 | 118.71 |
| 2047 | Change | 13.14 | 10.44 | 2.70 | -1.25 | 9.18 | -3.95 | -32.74 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.50 | 30.92 | 0.58 | 4.71 | 35.63 | 4.12 | 118.70 |
| 2048 | Change | 13.16 | 10.43 | 2.72 | -1.37 | 9.06 | -4.09 | -35.69 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.55 | 30.97 | 0.59 | 4.71 | 35.67 | 4.12 | 118.71 |
| 2049 | Change | 13.18 | 10.42 | 2.76 | -1.49 | 8.93 | -4.25 | -38.70 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.61 | 31.04 | 0.57 | 4.71 | 35.75 | 4.14 | 118.75 |
| 2050 | Change | 13.20 | 10.45 | 2.75 | -1.61 | 8.84 | -4.36 | -41.72 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.68 | 31.16 | 0.52 | 4.72 | 35.88 | 4.20 | 118.88 |
| 2051 | Change | 13.22 | 10.49 | 2.73 | -1.73 | 8.76 | -4.46 | -44.75 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.75 | 31.29 | 0.46 | 4.73 | 36.02 | 4.27 | 119.09 |
| 2052 | Change | 13.23 | 10.52 | 2.71 | -1.86 | 8.66 | -4.57 | -47.79 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.80 | 31.34 | 0.46 | 4.74 | 36.08 | 4.28 | 119.31 |
| 2053 | Change | 13.24 | 10.55 | 2.69 | -1.98 | 8.57 | -4.67 | -50.83 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 31.87 | 31.45 | 0.42 | 4.75 | 36.20 | 4.33 | 119.58 |
| 2054 | Change | 13.25 | 10.57 | 2.68 | -2.10 | 8.47 | -4.78 | -53.89 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 31.92 | 31.54 | 0.38 | 4.76 | 36.30 | 4.38 | 119.90 |
| 2055 | Change | 13.26 | 10.59 | 2.66 | -2.23 | 8.37 | -4.89 | -56.95 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.06 | 31.62 | 0.43 | 4.78 | 36.41 | 4.35 | 120.17 |
| 2056 | Change | 13.34 | 10.62 | 2.72 | -2.35 | 8.27 | -5.07 | -60.08 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$160.0B** (positive here means a margin). The whole federal budget has the **$2,530.2B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `017e4303f00b8c06d335d04e4ad118821cb6c89d9b4499e10d645c6d7064c28f`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
