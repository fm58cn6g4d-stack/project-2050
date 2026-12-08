# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.52 trillion (4.65% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.38 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 117.6% of GDP in FY2040 and 119.8% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 123.6% and 136.1%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,436.5 | 6,758.4 |
| Primary spending | 10,806.3 | 16,483.1 | 5,676.8 |
| Primary balance (+ surplus) | -1,128.2 | -46.7 | 1,081.6 |
| Net interest | 2,772.2 | 2,473.3 | -299.0 |
| Total spending | 13,578.6 | 18,956.4 | 5,377.8 |
| Deficit (+ borrowing) | 3,900.5 | 2,519.9 | -1,380.6 |
| Public debt | 71,902.5 | 63,725.5 | -8,177.0 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,473.3B net interest − ($-46.7B primary balance) = $2,519.9B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -169.9 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -299.0 |
| Equals the plan’s overall deficit | 2,519.9 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 74.8 | 0.0 | 1.4 | 2,174.7 |
| 2030 | 2,284.8 | 98.5 | -181.8 | 1.3 | 2,202.8 |
| 2031 | 2,375.4 | 45.8 | -738.6 | -13.7 | 1,669.1 |
| 2032 | 2,535.1 | 85.0 | -700.1 | -39.5 | 1,880.5 |
| 2033 | 2,882.7 | 7.2 | -665.0 | -65.8 | 2,159.1 |
| 2034 | 2,927.2 | -87.7 | -722.7 | -97.4 | 2,019.4 |
| 2035 | 2,894.9 | 72.8 | -740.3 | -130.6 | 2,096.9 |
| 2036 | 3,238.9 | 332.0 | -745.7 | -157.7 | 2,667.5 |
| 2037 | 3,380.2 | 247.4 | -776.5 | -187.4 | 2,663.7 |
| 2038 | 3,558.3 | 234.1 | -811.4 | -218.0 | 2,763.0 |
| 2039 | 3,729.9 | 193.9 | -858.6 | -252.5 | 2,812.7 |
| 2040 | 3,900.5 | -169.9 | -911.6 | -299.0 | 2,519.9 |
| 2041 | 4,102.4 | -212.7 | -957.9 | -358.2 | 2,573.5 |
| 2042 | 4,353.0 | -258.1 | -1,005.5 | -424.9 | 2,664.5 |
| 2043 | 4,580.3 | -307.2 | -1,117.9 | -499.4 | 2,655.8 |
| 2044 | 4,834.5 | -347.3 | -1,167.3 | -581.6 | 2,738.3 |
| 2045 | 5,090.3 | -389.6 | -1,236.8 | -671.5 | 2,792.4 |
| 2046 | 5,357.8 | -436.7 | -1,296.4 | -770.9 | 2,853.8 |
| 2047 | 5,651.7 | -483.1 | -1,417.9 | -879.3 | 2,871.4 |
| 2048 | 5,950.8 | -524.5 | -1,461.1 | -997.0 | 2,968.1 |
| 2049 | 6,278.2 | -566.7 | -1,516.0 | -1,123.0 | 3,072.5 |
| 2050 | 6,602.8 | -592.6 | -1,556.7 | -1,258.2 | 3,195.3 |
| 2051 | 6,967.2 | -609.3 | -1,599.6 | -1,402.5 | 3,355.8 |
| 2052 | 7,359.8 | -628.8 | -1,642.6 | -1,556.0 | 3,532.5 |
| 2053 | 7,719.2 | -650.8 | -1,684.9 | -1,717.2 | 3,666.3 |
| 2054 | 8,135.4 | -676.5 | -1,731.9 | -1,888.1 | 3,838.9 |
| 2055 | 8,573.0 | -697.8 | -1,782.4 | -2,069.7 | 4,023.1 |
| 2056 | 9,015.5 | -723.1 | -1,926.8 | -2,265.7 | 4,099.8 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 117.6% of GDP in FY2040 and 119.8% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 123.6% of GDP in FY2040 and 136.1% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 123.1% of GDP in FY2040 and 135.3% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.04 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.9 | 116.9 | 116.9 | 109.7 | 6.20 | 109.7 |
| 2031 | 109.6 | 176.5 | 100.3 | 393.7 | 398.1 | 110.7 | 5.02 | 110.7 |
| 2035 | 112.1 | 252.5 | 0.0 | 1,288.9 | 1,412.6 | 115.3 | 5.32 | 114.7 |
| 2040 | 117.6 | 311.8 | -0.0 | 2,692.1 | 3,237.1 | 123.6 | 5.44 | 123.1 |
| 2045 | 118.5 | 432.8 | -1.1 | 4,588.6 | 5,998.5 | 127.8 | 5.29 | 127.2 |
| 2050 | 118.5 | 463.7 | 36.8 | 7,088.9 | 10,045.3 | 131.5 | 5.24 | 130.6 |
| 2056 | 119.8 | 367.3 | 40.5 | 9,598.1 | 15,597.7 | 136.1 | 5.34 | 135.3 |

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
| 2029 | Booked plan | 6,461.8 | 7,290.7 | -828.9 | 1,345.8 | 8,636.5 | 2,174.7 | 38,740.1 |
| 2029 | Change | 200.9 | 275.7 | -74.8 | 1.4 | 277.2 | 76.3 | 76.3 |
| 2030 | Current law | 6,533.8 | 7,363.8 | -830.0 | 1,454.8 | 8,818.6 | 2,284.8 | 40,924.9 |
| 2030 | Booked plan | 7,381.0 | 8,127.7 | -746.7 | 1,456.1 | 9,583.8 | 2,202.8 | 40,919.2 |
| 2030 | Change | 847.2 | 763.9 | 83.3 | 1.3 | 765.2 | -82.0 | -5.7 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,740.6 | 8,848.6 | -108.1 | 1,561.0 | 10,409.6 | 1,669.1 | 42,551.2 |
| 2031 | Change | 1,934.6 | 1,241.8 | 692.7 | -13.7 | 1,228.2 | -706.4 | -712.1 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,279.2 | 9,499.0 | -219.8 | 1,660.7 | 11,159.7 | 1,880.5 | 44,386.4 |
| 2032 | Change | 2,215.4 | 1,600.3 | 615.1 | -39.5 | 1,560.8 | -654.6 | -1,366.7 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,185.4 | 10,592.4 | -407.0 | 1,752.1 | 12,344.5 | 2,159.1 | 46,486.5 |
| 2033 | Change | 2,862.2 | 2,204.5 | 657.7 | -65.8 | 2,138.7 | -723.5 | -2,090.2 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,305.1 | 11,480.4 | -175.3 | 1,844.1 | 13,324.6 | 2,019.4 | 48,437.1 |
| 2034 | Change | 3,707.2 | 2,896.8 | 810.4 | -97.4 | 2,799.3 | -907.8 | -2,998.0 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,711.2 | 12,877.4 | -166.1 | 1,930.8 | 14,808.1 | 2,096.9 | 50,464.4 |
| 2035 | Change | 4,813.0 | 4,145.5 | 667.5 | -130.6 | 4,015.0 | -798.0 | -3,796.1 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,523.4 | 14,157.1 | -633.8 | 2,033.7 | 16,190.9 | 2,667.5 | 53,065.7 |
| 2036 | Change | 5,299.0 | 4,885.3 | 413.7 | -157.7 | 4,727.7 | -571.4 | -4,367.4 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,242.0 | 14,767.8 | -525.8 | 2,137.9 | 16,905.7 | 2,663.7 | 55,680.1 |
| 2037 | Change | 5,676.0 | 5,146.9 | 529.1 | -187.4 | 4,959.5 | -716.5 | -5,084.0 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,865.4 | 15,379.3 | -513.9 | 2,249.1 | 17,628.4 | 2,763.0 | 58,410.5 |
| 2038 | Change | 5,945.0 | 5,367.7 | 577.3 | -218.0 | 5,149.7 | -795.3 | -5,879.3 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,524.8 | 15,975.1 | -450.3 | 2,362.5 | 18,337.6 | 2,812.7 | 61,205.8 |
| 2039 | Change | 6,230.8 | 5,566.2 | 664.7 | -252.5 | 5,313.7 | -917.2 | -6,796.5 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,436.5 | 16,483.1 | -46.7 | 2,473.3 | 18,956.4 | 2,519.9 | 63,725.5 |
| 2040 | Change | 6,758.4 | 5,676.8 | 1,081.6 | -299.0 | 5,377.8 | -1,380.6 | -8,177.0 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,146.0 | 17,136.7 | 9.4 | 2,582.9 | 19,719.6 | 2,573.5 | 66,300.6 |
| 2041 | Change | 7,061.8 | 5,891.2 | 1,170.6 | -358.2 | 5,533.0 | -1,528.8 | -9,705.9 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,877.9 | 17,842.3 | 35.5 | 2,700.0 | 20,542.4 | 2,664.5 | 68,964.9 |
| 2042 | Change | 7,376.1 | 6,112.6 | 1,263.5 | -424.9 | 5,687.7 | -1,688.4 | -11,394.3 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,695.5 | 18,534.7 | 160.9 | 2,816.6 | 21,351.3 | 2,655.8 | 71,621.3 |
| 2043 | Change | 7,757.5 | 6,332.4 | 1,425.1 | -499.4 | 5,833.0 | -1,924.5 | -13,318.8 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,465.9 | 19,274.5 | 191.4 | 2,929.7 | 22,204.2 | 2,738.3 | 74,359.2 |
| 2044 | Change | 8,090.1 | 6,575.5 | 1,514.6 | -581.6 | 5,993.9 | -2,096.2 | -15,415.0 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,264.3 | 20,011.8 | 252.4 | 3,044.8 | 23,056.7 | 2,792.4 | 77,151.3 |
| 2045 | Change | 8,433.6 | 6,807.2 | 1,626.4 | -671.5 | 6,135.7 | -2,297.9 | -17,712.9 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,089.4 | 20,776.8 | 312.6 | 3,166.4 | 23,943.2 | 2,853.8 | 80,005.4 |
| 2046 | Change | 8,780.7 | 7,047.6 | 1,733.1 | -770.9 | 6,276.7 | -2,504.0 | -20,216.9 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 21,973.4 | 21,559.9 | 413.5 | 3,285.0 | 24,844.9 | 2,871.4 | 82,878.3 |
| 2047 | Change | 9,185.2 | 7,284.2 | 1,901.0 | -879.3 | 6,404.9 | -2,780.3 | -22,997.2 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,818.9 | 22,383.1 | 435.8 | 3,403.9 | 25,787.0 | 2,968.1 | 85,847.2 |
| 2048 | Change | 9,531.5 | 7,545.8 | 1,985.7 | -997.0 | 6,548.8 | -2,982.7 | -25,979.9 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,676.8 | 23,223.7 | 453.1 | 3,525.6 | 26,749.3 | 3,072.5 | 88,920.2 |
| 2049 | Change | 9,890.9 | 7,808.2 | 2,082.7 | -1,123.0 | 6,685.2 | -3,205.7 | -29,185.6 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,563.3 | 24,104.8 | 458.5 | 3,653.8 | 27,758.6 | 3,195.3 | 92,115.6 |
| 2050 | Change | 10,258.1 | 8,108.8 | 2,149.3 | -1,258.2 | 6,850.6 | -3,407.5 | -32,593.1 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,492.0 | 25,058.9 | 433.1 | 3,788.9 | 28,847.8 | 3,355.8 | 95,470.7 |
| 2051 | Change | 10,636.5 | 8,427.6 | 2,208.9 | -1,402.5 | 7,025.1 | -3,611.4 | -36,204.5 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,451.0 | 26,051.5 | 399.5 | 3,932.0 | 29,983.5 | 3,532.5 | 99,002.8 |
| 2052 | Change | 11,021.9 | 8,750.5 | 2,271.4 | -1,556.0 | 7,194.5 | -3,827.3 | -40,031.8 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,432.5 | 27,019.2 | 413.3 | 4,079.6 | 31,098.8 | 3,666.3 | 102,671.1 |
| 2053 | Change | 11,419.3 | 9,083.6 | 2,335.7 | -1,717.2 | 7,366.4 | -4,052.9 | -44,084.7 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,463.0 | 28,069.7 | 393.3 | 4,232.2 | 32,301.9 | 3,838.9 | 106,511.3 |
| 2054 | Change | 11,833.1 | 9,424.7 | 2,408.4 | -1,888.1 | 7,536.6 | -4,296.5 | -48,381.3 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,505.9 | 29,136.7 | 369.2 | 4,392.3 | 33,529.0 | 4,023.1 | 110,533.7 |
| 2055 | Change | 12,258.2 | 9,778.0 | 2,480.2 | -2,069.7 | 7,708.3 | -4,549.9 | -52,931.2 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,708.7 | 30,246.1 | 462.6 | 4,562.5 | 34,808.5 | 4,099.8 | 114,634.0 |
| 2056 | Change | 12,799.1 | 10,149.2 | 2,649.9 | -2,265.7 | 7,883.5 | -4,915.6 | -57,846.8 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.25 | -2.30 | 3.74 | 23.98 | 6.04 | 107.58 |
| 2029 | Change | 0.56 | 0.77 | -0.21 | 0.00 | 0.77 | 0.21 | 0.21 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.74 | 21.74 | -2.00 | 3.89 | 25.63 | 5.89 | 109.44 |
| 2030 | Change | 2.27 | 2.04 | 0.22 | 0.00 | 2.05 | -0.22 | -0.02 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.80 | -0.28 | 4.02 | 26.82 | 4.30 | 109.63 |
| 2031 | Change | 4.98 | 3.20 | 1.78 | -0.04 | 3.16 | -1.82 | -1.83 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.58 | -0.55 | 4.12 | 27.71 | 4.67 | 110.20 |
| 2032 | Change | 5.50 | 3.97 | 1.53 | -0.10 | 3.88 | -1.63 | -3.39 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.37 | 25.34 | -0.97 | 4.19 | 29.54 | 5.17 | 111.22 |
| 2033 | Change | 6.85 | 5.27 | 1.57 | -0.16 | 5.12 | -1.73 | -5.00 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.06 | 26.47 | -0.40 | 4.25 | 30.72 | 4.66 | 111.68 |
| 2034 | Change | 8.55 | 6.68 | 1.87 | -0.22 | 6.45 | -2.09 | -6.91 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.24 | 28.61 | -0.37 | 4.29 | 32.90 | 4.66 | 112.11 |
| 2035 | Change | 10.69 | 9.21 | 1.48 | -0.29 | 8.92 | -1.77 | -8.43 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.95 | 30.31 | -1.36 | 4.35 | 34.66 | 5.71 | 113.60 |
| 2036 | Change | 11.34 | 10.46 | 0.89 | -0.34 | 10.12 | -1.22 | -9.35 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.38 | 30.47 | -1.08 | 4.41 | 34.88 | 5.50 | 114.87 |
| 2037 | Change | 11.71 | 10.62 | 1.09 | -0.39 | 10.23 | -1.48 | -10.49 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.55 | 30.57 | -1.02 | 4.47 | 35.05 | 5.49 | 116.12 |
| 2038 | Change | 11.82 | 10.67 | 1.15 | -0.43 | 10.24 | -1.58 | -11.69 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.74 | 30.61 | -0.86 | 4.53 | 35.13 | 5.39 | 117.26 |
| 2039 | Change | 11.94 | 10.66 | 1.27 | -0.48 | 10.18 | -1.76 | -13.02 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.34 | 30.43 | -0.09 | 4.57 | 35.00 | 4.65 | 117.65 |
| 2040 | Change | 12.48 | 10.48 | 2.00 | -0.55 | 9.93 | -2.55 | -15.10 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.50 | 30.48 | 0.02 | 4.59 | 35.08 | 4.58 | 117.94 |
| 2041 | Change | 12.56 | 10.48 | 2.08 | -0.64 | 9.84 | -2.72 | -17.27 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.65 | 30.59 | 0.06 | 4.63 | 35.22 | 4.57 | 118.24 |
| 2042 | Change | 12.65 | 10.48 | 2.17 | -0.73 | 9.75 | -2.89 | -19.54 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.90 | 30.63 | 0.27 | 4.65 | 35.29 | 4.39 | 118.36 |
| 2043 | Change | 12.82 | 10.47 | 2.36 | -0.83 | 9.64 | -3.18 | -22.01 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.01 | 30.71 | 0.30 | 4.67 | 35.38 | 4.36 | 118.47 |
| 2044 | Change | 12.89 | 10.48 | 2.41 | -0.93 | 9.55 | -3.34 | -24.56 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.13 | 30.75 | 0.39 | 4.68 | 35.42 | 4.29 | 118.54 |
| 2045 | Change | 12.96 | 10.46 | 2.50 | -1.03 | 9.43 | -3.53 | -27.21 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.26 | 30.80 | 0.46 | 4.69 | 35.49 | 4.23 | 118.60 |
| 2046 | Change | 13.02 | 10.45 | 2.57 | -1.14 | 9.30 | -3.71 | -29.97 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.43 | 30.84 | 0.59 | 4.70 | 35.54 | 4.11 | 118.56 |
| 2047 | Change | 13.14 | 10.42 | 2.72 | -1.26 | 9.16 | -3.98 | -32.90 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.50 | 30.90 | 0.60 | 4.70 | 35.60 | 4.10 | 118.52 |
| 2048 | Change | 13.16 | 10.42 | 2.74 | -1.38 | 9.04 | -4.12 | -35.87 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.56 | 30.95 | 0.60 | 4.70 | 35.65 | 4.09 | 118.51 |
| 2049 | Change | 13.18 | 10.41 | 2.78 | -1.50 | 8.91 | -4.27 | -38.90 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.61 | 31.02 | 0.59 | 4.70 | 35.72 | 4.11 | 118.54 |
| 2050 | Change | 13.20 | 10.43 | 2.77 | -1.62 | 8.82 | -4.38 | -41.94 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.68 | 31.14 | 0.54 | 4.71 | 35.85 | 4.17 | 118.64 |
| 2051 | Change | 13.22 | 10.47 | 2.74 | -1.74 | 8.73 | -4.49 | -44.99 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.75 | 31.27 | 0.48 | 4.72 | 35.99 | 4.24 | 118.83 |
| 2052 | Change | 13.23 | 10.50 | 2.73 | -1.87 | 8.64 | -4.59 | -48.05 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.80 | 31.33 | 0.48 | 4.73 | 36.05 | 4.25 | 119.03 |
| 2053 | Change | 13.24 | 10.53 | 2.71 | -1.99 | 8.54 | -4.70 | -51.11 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 31.88 | 31.44 | 0.44 | 4.74 | 36.18 | 4.30 | 119.28 |
| 2054 | Change | 13.25 | 10.55 | 2.70 | -2.11 | 8.44 | -4.81 | -54.18 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 31.92 | 31.52 | 0.40 | 4.75 | 36.27 | 4.35 | 119.58 |
| 2055 | Change | 13.26 | 10.58 | 2.68 | -2.24 | 8.34 | -4.92 | -57.26 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.09 | 31.61 | 0.48 | 4.77 | 36.38 | 4.28 | 119.80 |
| 2056 | Change | 13.38 | 10.61 | 2.77 | -2.37 | 8.24 | -5.14 | -60.45 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$169.9B** (positive here means a margin). The whole federal budget has the **$2,519.9B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `363f5980f0c76fc25aaa1b89cc976bbe7ace9f8926f93b2fad1fb22c277ef6f9`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
