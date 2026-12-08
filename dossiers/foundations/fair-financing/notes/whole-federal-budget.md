# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.33 trillion (4.30% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.57 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 114.9% of GDP in FY2040 and 112.7% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 120.0% and 125.2%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,579.9 | 6,901.9 |
| Primary spending | 10,806.3 | 16,492.6 | 5,686.2 |
| Primary balance (+ surplus) | -1,128.2 | 87.4 | 1,215.6 |
| Net interest | 2,772.2 | 2,418.4 | -353.9 |
| Total spending | 13,578.6 | 18,910.9 | 5,332.3 |
| Deficit (+ borrowing) | 3,900.5 | 2,331.0 | -1,569.5 |
| Public debt | 71,902.5 | 62,256.1 | -9,646.3 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,418.4B net interest − ($87.4B primary balance) = $2,331.0B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -304.0 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -353.9 |
| Equals the plan’s overall deficit | 2,331.0 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 99.1 | -181.3 | 1.5 | 2,204.0 |
| 2031 | 2,375.4 | 12.5 | -765.6 | -14.7 | 1,607.7 |
| 2032 | 2,535.1 | 50.7 | -709.6 | -42.6 | 1,833.6 |
| 2033 | 2,882.7 | -39.6 | -665.1 | -70.7 | 2,107.3 |
| 2034 | 2,927.2 | -134.7 | -722.9 | -104.4 | 1,965.2 |
| 2035 | 2,894.9 | 29.1 | -743.8 | -139.7 | 2,040.5 |
| 2036 | 3,238.9 | 289.0 | -745.7 | -169.0 | 2,613.2 |
| 2037 | 3,380.2 | -31.3 | -776.5 | -206.0 | 2,366.4 |
| 2038 | 3,558.3 | -54.4 | -811.4 | -248.9 | 2,443.5 |
| 2039 | 3,729.9 | -105.0 | -858.6 | -296.7 | 2,469.7 |
| 2040 | 3,900.5 | -304.0 | -911.6 | -353.9 | 2,331.0 |
| 2041 | 4,102.4 | -351.9 | -957.9 | -421.1 | 2,371.4 |
| 2042 | 4,353.0 | -402.6 | -1,005.5 | -496.5 | 2,448.4 |
| 2043 | 4,580.3 | -457.3 | -1,117.9 | -580.4 | 2,424.7 |
| 2044 | 4,834.5 | -503.1 | -1,167.3 | -672.4 | 2,491.8 |
| 2045 | 5,090.3 | -551.2 | -1,236.8 | -772.7 | 2,529.6 |
| 2046 | 5,357.8 | -604.2 | -1,296.4 | -883.4 | 2,573.8 |
| 2047 | 5,651.7 | -656.7 | -1,417.9 | -1,003.7 | 2,573.5 |
| 2048 | 5,950.8 | -704.4 | -1,461.1 | -1,134.0 | 2,651.3 |
| 2049 | 6,278.2 | -753.0 | -1,516.0 | -1,273.3 | 2,735.9 |
| 2050 | 6,602.8 | -785.6 | -1,556.7 | -1,422.7 | 2,837.8 |
| 2051 | 6,967.2 | -809.1 | -1,599.6 | -1,582.2 | 2,976.3 |
| 2052 | 7,359.8 | -835.7 | -1,642.6 | -1,751.8 | 3,129.8 |
| 2053 | 7,719.2 | -865.0 | -1,684.9 | -1,930.0 | 3,239.3 |
| 2054 | 8,135.4 | -898.2 | -1,731.9 | -2,118.9 | 3,386.3 |
| 2055 | 8,573.0 | -927.3 | -1,782.4 | -2,319.7 | 3,543.6 |
| 2056 | 9,015.5 | -964.9 | -1,893.1 | -2,535.6 | 3,621.8 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 114.9% of GDP in FY2040 and 112.7% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 120.0% of GDP in FY2040 and 125.2% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 119.4% of GDP in FY2040 and 124.3% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.8 | 6.21 | 109.8 |
| 2031 | 109.5 | 176.5 | 100.4 | 393.3 | 397.7 | 110.5 | 4.87 | 110.5 |
| 2035 | 111.5 | 214.8 | 0.0 | 1,251.2 | 1,374.9 | 114.6 | 5.11 | 114.0 |
| 2040 | 114.9 | 221.3 | -0.0 | 2,233.4 | 2,735.1 | 120.0 | 4.89 | 119.4 |
| 2045 | 114.5 | 324.0 | -1.1 | 3,623.6 | 4,836.4 | 121.9 | 4.66 | 121.4 |
| 2050 | 113.1 | 333.7 | 36.8 | 5,517.7 | 7,965.9 | 123.4 | 4.51 | 122.5 |
| 2056 | 112.7 | 207.3 | 40.5 | 7,145.1 | 11,969.7 | 125.2 | 4.53 | 124.3 |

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
| 2031 | Booked plan | 8,782.2 | 8,829.9 | -47.7 | 1,560.0 | 10,389.8 | 1,607.7 | 42,494.3 |
| 2031 | Change | 1,976.2 | 1,223.1 | 753.1 | -14.7 | 1,208.4 | -767.8 | -769.0 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,321.1 | 9,497.1 | -176.0 | 1,657.6 | 11,154.8 | 1,833.6 | 44,282.7 |
| 2032 | Change | 2,257.4 | 1,598.5 | 658.9 | -42.6 | 1,555.9 | -701.4 | -1,470.5 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,228.6 | 10,588.7 | -360.1 | 1,747.2 | 12,335.9 | 2,107.3 | 46,330.9 |
| 2033 | Change | 2,905.5 | 2,200.9 | 704.6 | -70.7 | 2,130.1 | -775.4 | -2,245.8 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,349.9 | 11,478.0 | -128.1 | 1,837.1 | 13,315.1 | 1,965.2 | 48,227.3 |
| 2034 | Change | 3,751.9 | 2,894.3 | 857.6 | -104.4 | 2,789.9 | -962.0 | -3,207.9 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,757.7 | 12,876.6 | -118.9 | 1,921.6 | 14,798.2 | 2,040.5 | 50,198.2 |
| 2035 | Change | 4,859.5 | 4,144.8 | 714.7 | -139.7 | 4,005.1 | -854.4 | -4,062.3 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,571.5 | 14,162.3 | -590.8 | 2,022.4 | 16,184.7 | 2,613.2 | 52,745.1 |
| 2036 | Change | 5,347.2 | 4,890.5 | 456.7 | -169.0 | 4,721.5 | -625.7 | -4,687.9 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,526.8 | 14,774.0 | -247.1 | 2,119.3 | 16,893.2 | 2,366.4 | 55,062.3 |
| 2037 | Change | 5,960.9 | 5,153.1 | 807.8 | -206.0 | 4,947.1 | -1,013.8 | -5,701.8 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,161.1 | 15,386.4 | -225.3 | 2,218.2 | 17,604.6 | 2,443.5 | 57,473.2 |
| 2038 | Change | 6,240.6 | 5,374.8 | 865.9 | -248.9 | 5,125.8 | -1,114.8 | -6,816.6 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,831.6 | 15,983.0 | -151.4 | 2,318.3 | 18,301.3 | 2,469.7 | 59,925.4 |
| 2039 | Change | 6,537.6 | 5,574.1 | 963.6 | -296.7 | 5,277.4 | -1,260.2 | -8,076.8 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,579.9 | 16,492.6 | 87.4 | 2,418.4 | 18,910.9 | 2,331.0 | 62,256.1 |
| 2040 | Change | 6,901.9 | 5,686.2 | 1,215.6 | -353.9 | 5,332.3 | -1,569.5 | -9,646.3 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,295.0 | 17,146.4 | 148.6 | 2,520.0 | 19,666.4 | 2,371.4 | 64,629.1 |
| 2041 | Change | 7,210.7 | 5,900.9 | 1,309.8 | -421.1 | 5,479.8 | -1,731.0 | -11,377.3 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,032.3 | 17,852.3 | 180.0 | 2,628.4 | 20,480.7 | 2,448.4 | 67,077.3 |
| 2042 | Change | 7,530.6 | 6,122.6 | 1,408.0 | -496.5 | 5,626.1 | -1,904.6 | -13,281.9 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,855.8 | 18,544.8 | 311.0 | 2,735.7 | 21,280.5 | 2,424.7 | 69,502.7 |
| 2043 | Change | 7,917.8 | 6,342.6 | 1,575.2 | -580.4 | 5,762.2 | -2,155.6 | -15,437.5 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,632.1 | 19,285.0 | 347.1 | 2,838.9 | 22,123.9 | 2,491.8 | 71,994.0 |
| 2044 | Change | 8,256.3 | 6,586.0 | 1,670.4 | -672.4 | 5,913.6 | -2,342.7 | -17,780.2 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,436.7 | 20,022.7 | 414.0 | 2,943.6 | 22,966.3 | 2,529.6 | 74,523.3 |
| 2045 | Change | 8,606.0 | 6,818.0 | 1,787.9 | -772.7 | 6,045.3 | -2,560.7 | -20,340.9 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,268.1 | 20,788.0 | 480.1 | 3,053.9 | 23,841.9 | 2,573.8 | 77,097.5 |
| 2046 | Change | 8,959.4 | 7,058.8 | 1,900.6 | -883.4 | 6,175.4 | -2,784.0 | -23,124.8 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,158.6 | 21,571.5 | 587.1 | 3,160.6 | 24,732.1 | 2,573.5 | 79,672.3 |
| 2047 | Change | 9,370.4 | 7,295.8 | 2,074.6 | -1,003.7 | 6,292.1 | -3,078.3 | -26,203.1 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,010.8 | 22,395.1 | 615.7 | 3,267.0 | 25,662.1 | 2,651.3 | 82,324.5 |
| 2048 | Change | 9,723.3 | 7,557.8 | 2,165.5 | -1,134.0 | 6,423.8 | -3,299.5 | -29,502.7 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,875.6 | 23,236.2 | 639.4 | 3,375.3 | 26,611.5 | 2,735.9 | 85,060.8 |
| 2049 | Change | 10,089.6 | 7,820.6 | 2,269.0 | -1,273.3 | 6,547.3 | -3,542.3 | -33,044.9 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,769.2 | 24,117.7 | 651.5 | 3,489.3 | 27,607.0 | 2,837.8 | 87,898.8 |
| 2050 | Change | 10,464.0 | 8,121.7 | 2,342.3 | -1,422.7 | 6,699.0 | -3,765.0 | -36,809.9 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,705.2 | 25,072.3 | 632.9 | 3,609.2 | 28,681.5 | 2,976.3 | 90,874.4 |
| 2051 | Change | 10,849.6 | 8,440.9 | 2,408.7 | -1,582.2 | 6,858.8 | -3,990.8 | -40,800.7 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,671.7 | 26,065.3 | 606.4 | 3,736.1 | 29,801.4 | 3,129.8 | 94,003.8 |
| 2052 | Change | 11,242.6 | 8,764.3 | 2,478.3 | -1,751.8 | 7,012.5 | -4,230.1 | -45,030.8 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,661.0 | 27,033.5 | 627.5 | 3,866.8 | 30,900.3 | 3,239.3 | 97,245.1 |
| 2053 | Change | 11,647.8 | 9,097.9 | 2,549.9 | -1,930.0 | 7,167.9 | -4,479.9 | -49,510.7 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,699.5 | 28,084.5 | 615.0 | 4,001.3 | 32,085.9 | 3,386.3 | 100,632.8 |
| 2054 | Change | 12,069.6 | 9,439.5 | 2,630.1 | -2,118.9 | 7,320.5 | -4,749.0 | -54,259.8 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,750.7 | 29,152.0 | 598.7 | 4,142.3 | 33,294.4 | 3,543.6 | 104,175.7 |
| 2055 | Change | 12,503.1 | 9,793.4 | 2,709.7 | -2,319.7 | 7,473.7 | -5,029.4 | -59,289.2 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,932.7 | 30,261.9 | 670.8 | 4,292.6 | 34,554.5 | 3,621.8 | 107,798.0 |
| 2056 | Change | 13,023.2 | 10,165.1 | 2,858.1 | -2,535.6 | 7,629.5 | -5,393.7 | -64,682.8 |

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
| 2031 | Booked plan | 22.63 | 22.75 | -0.12 | 4.02 | 26.77 | 4.14 | 109.49 |
| 2031 | Change | 5.09 | 3.15 | 1.94 | -0.04 | 3.11 | -1.98 | -1.98 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.14 | 23.58 | -0.44 | 4.12 | 27.70 | 4.55 | 109.95 |
| 2032 | Change | 5.60 | 3.97 | 1.64 | -0.11 | 3.86 | -1.74 | -3.65 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.47 | 25.33 | -0.86 | 4.18 | 29.51 | 5.04 | 110.85 |
| 2033 | Change | 6.95 | 5.27 | 1.69 | -0.17 | 5.10 | -1.86 | -5.37 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.17 | 26.46 | -0.30 | 4.24 | 30.70 | 4.53 | 111.19 |
| 2034 | Change | 8.65 | 6.67 | 1.98 | -0.24 | 6.43 | -2.22 | -7.40 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.61 | -0.26 | 4.27 | 32.88 | 4.53 | 111.52 |
| 2035 | Change | 10.80 | 9.21 | 1.59 | -0.31 | 8.90 | -1.90 | -9.02 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 30.32 | -1.26 | 4.33 | 34.65 | 5.59 | 112.92 |
| 2036 | Change | 11.45 | 10.47 | 0.98 | -0.36 | 10.11 | -1.34 | -10.04 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.97 | 30.48 | -0.51 | 4.37 | 34.85 | 4.88 | 113.59 |
| 2037 | Change | 12.30 | 10.63 | 1.67 | -0.43 | 10.21 | -2.09 | -11.76 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 30.59 | -0.45 | 4.41 | 35.00 | 4.86 | 114.26 |
| 2038 | Change | 12.41 | 10.69 | 1.72 | -0.49 | 10.19 | -2.22 | -13.55 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 30.62 | -0.29 | 4.44 | 35.06 | 4.73 | 114.81 |
| 2039 | Change | 12.53 | 10.68 | 1.85 | -0.57 | 10.11 | -2.41 | -15.47 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 30.45 | 0.16 | 4.46 | 34.91 | 4.30 | 114.93 |
| 2040 | Change | 12.74 | 10.50 | 2.24 | -0.65 | 9.84 | -2.90 | -17.81 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.77 | 30.50 | 0.26 | 4.48 | 34.98 | 4.22 | 114.97 |
| 2041 | Change | 12.83 | 10.50 | 2.33 | -0.75 | 9.75 | -3.08 | -20.24 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.92 | 30.61 | 0.31 | 4.51 | 35.11 | 4.20 | 115.01 |
| 2042 | Change | 12.91 | 10.50 | 2.41 | -0.85 | 9.65 | -3.27 | -22.77 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 30.65 | 0.51 | 4.52 | 35.17 | 4.01 | 114.86 |
| 2043 | Change | 13.09 | 10.48 | 2.60 | -0.96 | 9.52 | -3.56 | -25.51 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.28 | 30.72 | 0.55 | 4.52 | 35.25 | 3.97 | 114.70 |
| 2044 | Change | 13.15 | 10.49 | 2.66 | -1.07 | 9.42 | -3.73 | -28.33 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.76 | 0.64 | 4.52 | 35.29 | 3.89 | 114.50 |
| 2045 | Change | 13.22 | 10.48 | 2.75 | -1.19 | 9.29 | -3.93 | -31.25 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.53 | 30.82 | 0.71 | 4.53 | 35.34 | 3.82 | 114.29 |
| 2046 | Change | 13.28 | 10.46 | 2.82 | -1.31 | 9.15 | -4.13 | -34.28 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.70 | 30.86 | 0.84 | 4.52 | 35.38 | 3.68 | 113.97 |
| 2047 | Change | 13.40 | 10.44 | 2.97 | -1.44 | 9.00 | -4.40 | -37.48 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.92 | 0.85 | 4.51 | 35.43 | 3.66 | 113.66 |
| 2048 | Change | 13.42 | 10.43 | 2.99 | -1.57 | 8.87 | -4.56 | -40.73 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.97 | 0.85 | 4.50 | 35.47 | 3.65 | 113.36 |
| 2049 | Change | 13.45 | 10.42 | 3.02 | -1.70 | 8.73 | -4.72 | -44.04 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 31.04 | 0.84 | 4.49 | 35.53 | 3.65 | 113.11 |
| 2050 | Change | 13.47 | 10.45 | 3.01 | -1.83 | 8.62 | -4.84 | -47.37 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 31.16 | 0.79 | 4.49 | 35.64 | 3.70 | 112.93 |
| 2051 | Change | 13.48 | 10.49 | 2.99 | -1.97 | 8.52 | -4.96 | -50.70 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 31.29 | 0.73 | 4.48 | 35.77 | 3.76 | 112.83 |
| 2052 | Change | 13.49 | 10.52 | 2.97 | -2.10 | 8.42 | -5.08 | -54.05 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 31.34 | 0.73 | 4.48 | 35.82 | 3.76 | 112.74 |
| 2053 | Change | 13.50 | 10.55 | 2.96 | -2.24 | 8.31 | -5.19 | -57.40 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 31.45 | 0.69 | 4.48 | 35.93 | 3.79 | 112.70 |
| 2054 | Change | 13.52 | 10.57 | 2.95 | -2.37 | 8.20 | -5.32 | -60.77 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.19 | 31.54 | 0.65 | 4.48 | 36.02 | 3.83 | 112.70 |
| 2055 | Change | 13.53 | 10.59 | 2.93 | -2.51 | 8.09 | -5.44 | -64.14 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.33 | 31.62 | 0.70 | 4.49 | 36.11 | 3.78 | 112.65 |
| 2056 | Change | 13.61 | 10.62 | 2.99 | -2.65 | 7.97 | -5.64 | -67.60 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$304.0B** (positive here means a margin). The whole federal budget has the **$2,331.0B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `c5ef739c19744bf0e972547f417ad6d95244e08df363bc182ffd781effe6cdf3`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
