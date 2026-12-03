# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.30 trillion (4.25% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.60 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 116.0% of GDP in FY2040 and 113.5% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 122.0% and 129.9%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,442.6 | 6,764.5 |
| Primary spending | 10,806.3 | 16,303.4 | 5,497.1 |
| Primary balance (+ surplus) | -1,128.2 | 139.1 | 1,267.3 |
| Net interest | 2,772.2 | 2,442.9 | -329.3 |
| Total spending | 13,578.6 | 18,746.4 | 5,167.8 |
| Deficit (+ borrowing) | 3,900.5 | 2,303.8 | -1,596.6 |
| Public debt | 71,902.5 | 62,858.5 | -9,043.9 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,442.9B net interest − ($139.1B primary balance) = $2,303.8B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -355.7 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -329.3 |
| Equals the plan’s overall deficit | 2,303.8 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 86.6 | 0.0 | 1.7 | 2,186.8 |
| 2030 | 2,284.8 | 50.9 | -181.8 | 0.9 | 2,154.8 |
| 2031 | 2,375.4 | 2.5 | -744.7 | -16.0 | 1,617.2 |
| 2032 | 2,535.1 | 70.4 | -708.6 | -43.4 | 1,853.4 |
| 2033 | 2,882.7 | 13.2 | -679.7 | -70.4 | 2,145.7 |
| 2034 | 2,927.2 | -81.6 | -738.4 | -102.6 | 2,004.7 |
| 2035 | 2,894.9 | 36.4 | -667.1 | -135.5 | 2,128.7 |
| 2036 | 3,238.9 | 245.4 | -725.6 | -163.4 | 2,595.4 |
| 2037 | 3,380.2 | 131.7 | -768.0 | -197.0 | 2,546.9 |
| 2038 | 3,558.3 | 92.6 | -811.4 | -233.1 | 2,606.4 |
| 2039 | 3,729.9 | 21.9 | -858.6 | -274.6 | 2,618.7 |
| 2040 | 3,900.5 | -355.7 | -911.6 | -329.3 | 2,303.8 |
| 2041 | 4,102.4 | -388.0 | -956.1 | -397.2 | 2,361.1 |
| 2042 | 4,353.0 | -425.5 | -1,003.3 | -472.6 | 2,451.5 |
| 2043 | 4,580.3 | -470.2 | -1,117.7 | -556.1 | 2,436.2 |
| 2044 | 4,834.5 | -508.3 | -1,168.9 | -647.5 | 2,509.9 |
| 2045 | 5,090.3 | -550.8 | -1,241.0 | -747.0 | 2,551.5 |
| 2046 | 5,357.8 | -599.3 | -1,304.9 | -856.6 | 2,597.0 |
| 2047 | 5,651.7 | -652.0 | -1,435.1 | -976.1 | 2,588.6 |
| 2048 | 5,950.8 | -699.4 | -1,484.6 | -1,105.9 | 2,660.9 |
| 2049 | 6,278.2 | -750.0 | -1,467.6 | -1,243.3 | 2,817.3 |
| 2050 | 6,602.8 | -785.9 | -1,512.3 | -1,389.5 | 2,915.1 |
| 2051 | 6,967.2 | -813.8 | -1,563.6 | -1,546.0 | 3,043.7 |
| 2052 | 7,359.8 | -845.3 | -1,616.9 | -1,713.1 | 3,184.6 |
| 2053 | 7,719.2 | -879.0 | -1,668.4 | -1,889.3 | 3,282.5 |
| 2054 | 8,135.4 | -917.3 | -1,822.3 | -2,078.7 | 3,317.0 |
| 2055 | 8,573.0 | -951.5 | -1,887.1 | -2,282.8 | 3,451.6 |
| 2056 | 9,015.5 | -991.5 | -1,952.2 | -2,501.6 | 3,570.2 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 116.0% of GDP in FY2040 and 113.5% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 122.0% of GDP in FY2040 and 129.9% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 121.5% of GDP in FY2040 and 128.9% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.07 | 107.6 |
| 2030 | 109.3 | -354.2 | 116.9 | 116.9 | 116.9 | 109.7 | 6.08 | 109.7 |
| 2031 | 109.4 | 176.5 | 106.5 | 399.8 | 404.3 | 110.4 | 4.91 | 110.4 |
| 2035 | 111.9 | 252.5 | -45.1 | 1,288.9 | 1,416.5 | 115.0 | 5.29 | 114.5 |
| 2040 | 116.0 | 311.8 | 0.0 | 2,692.1 | 3,241.3 | 122.0 | 5.04 | 121.5 |
| 2045 | 115.5 | 432.8 | 3.2 | 4,590.3 | 6,003.3 | 124.7 | 4.93 | 124.2 |
| 2050 | 114.2 | 463.7 | -7.7 | 7,046.8 | 10,008.8 | 127.1 | 4.82 | 126.3 |
| 2056 | 113.5 | 367.3 | 65.9 | 9,698.4 | 15,684.6 | 129.9 | 4.81 | 128.9 |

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
| 2029 | Booked plan | 6,461.8 | 7,302.5 | -840.8 | 1,346.0 | 8,648.6 | 2,186.8 | 38,752.2 |
| 2029 | Change | 200.9 | 287.5 | -86.6 | 1.7 | 289.2 | 88.3 | 88.3 |
| 2030 | Current law | 6,533.8 | 7,363.8 | -830.0 | 1,454.8 | 8,818.6 | 2,284.8 | 40,924.9 |
| 2030 | Booked plan | 7,446.6 | 8,145.7 | -699.1 | 1,455.7 | 9,601.4 | 2,154.8 | 40,883.2 |
| 2030 | Change | 912.7 | 781.9 | 130.8 | 0.9 | 782.8 | -130.0 | -41.6 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,808.4 | 8,866.9 | -58.5 | 1,558.6 | 10,425.5 | 1,617.2 | 42,463.4 |
| 2031 | Change | 2,002.4 | 1,260.1 | 742.3 | -16.0 | 1,244.1 | -758.3 | -799.9 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,349.3 | 9,545.8 | -196.6 | 1,656.8 | 11,202.7 | 1,853.4 | 44,271.6 |
| 2032 | Change | 2,285.5 | 1,647.2 | 638.3 | -43.4 | 1,603.8 | -681.6 | -1,481.6 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,257.6 | 10,655.8 | -398.2 | 1,747.5 | 12,403.3 | 2,145.7 | 46,358.2 |
| 2033 | Change | 2,934.5 | 2,267.9 | 666.6 | -70.4 | 2,197.5 | -737.0 | -2,218.6 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,379.2 | 11,544.9 | -165.8 | 1,838.9 | 13,383.9 | 2,004.7 | 48,294.0 |
| 2034 | Change | 3,781.2 | 2,961.3 | 819.9 | -102.6 | 2,858.6 | -922.6 | -3,141.1 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,751.0 | 12,953.8 | -202.8 | 1,925.9 | 14,879.7 | 2,128.7 | 50,353.1 |
| 2035 | Change | 4,852.8 | 4,222.0 | 630.8 | -135.5 | 4,086.6 | -766.2 | -3,907.3 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,527.7 | 14,095.0 | -567.3 | 2,028.1 | 16,123.0 | 2,595.4 | 52,882.2 |
| 2036 | Change | 5,303.3 | 4,823.2 | 480.2 | -163.4 | 4,659.8 | -643.5 | -4,550.9 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,246.2 | 14,664.9 | -418.7 | 2,128.3 | 16,793.2 | 2,546.9 | 55,379.9 |
| 2037 | Change | 5,680.3 | 5,044.0 | 636.3 | -197.0 | 4,847.0 | -833.3 | -5,384.2 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,869.7 | 15,242.1 | -372.3 | 2,234.1 | 17,476.1 | 2,606.4 | 57,953.8 |
| 2038 | Change | 5,949.3 | 5,230.5 | 718.8 | -233.1 | 4,997.4 | -951.9 | -6,336.1 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,530.1 | 15,808.4 | -278.3 | 2,340.4 | 18,148.8 | 2,618.7 | 60,554.9 |
| 2039 | Change | 6,236.1 | 5,399.5 | 836.7 | -274.6 | 5,124.9 | -1,111.2 | -7,447.3 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,442.6 | 16,303.4 | 139.1 | 2,442.9 | 18,746.4 | 2,303.8 | 62,858.5 |
| 2040 | Change | 6,764.5 | 5,497.1 | 1,267.3 | -329.3 | 5,167.8 | -1,596.6 | -9,043.9 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,162.8 | 16,979.9 | 182.8 | 2,543.9 | 19,523.9 | 2,361.1 | 65,221.3 |
| 2041 | Change | 7,078.5 | 5,734.5 | 1,344.1 | -397.2 | 5,337.3 | -1,741.3 | -10,785.2 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,905.6 | 17,704.7 | 200.8 | 2,652.3 | 20,357.0 | 2,451.5 | 67,672.5 |
| 2042 | Change | 7,403.9 | 5,975.0 | 1,428.9 | -472.6 | 5,502.4 | -1,901.5 | -12,686.7 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,735.4 | 18,411.7 | 323.7 | 2,760.0 | 21,171.7 | 2,436.2 | 70,109.4 |
| 2043 | Change | 7,797.4 | 6,209.5 | 1,588.0 | -556.1 | 5,653.4 | -2,144.0 | -14,830.7 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,516.9 | 19,162.9 | 354.0 | 2,863.9 | 22,026.7 | 2,509.9 | 72,618.8 |
| 2044 | Change | 8,141.1 | 6,463.9 | 1,677.2 | -647.5 | 5,816.4 | -2,324.7 | -17,155.4 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,326.6 | 19,908.7 | 417.9 | 2,969.4 | 22,878.1 | 2,551.5 | 75,169.9 |
| 2045 | Change | 8,495.9 | 6,704.0 | 1,791.8 | -747.0 | 5,957.1 | -2,538.8 | -19,694.2 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,166.2 | 20,682.6 | 483.7 | 3,080.7 | 23,763.2 | 2,597.0 | 77,767.3 |
| 2046 | Change | 8,857.5 | 6,953.3 | 1,904.2 | -856.6 | 6,096.7 | -2,760.8 | -22,455.0 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,065.9 | 21,466.4 | 599.6 | 3,188.1 | 24,654.5 | 2,588.6 | 80,357.2 |
| 2047 | Change | 9,277.7 | 7,190.6 | 2,087.1 | -976.1 | 6,214.5 | -3,063.2 | -25,518.2 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,925.1 | 22,291.0 | 634.2 | 3,295.0 | 25,586.0 | 2,660.9 | 83,019.0 |
| 2048 | Change | 9,637.7 | 7,453.7 | 2,184.0 | -1,105.9 | 6,347.8 | -3,289.9 | -28,808.2 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,717.7 | 23,129.7 | 587.9 | 3,405.3 | 26,535.0 | 2,817.3 | 85,836.8 |
| 2049 | Change | 9,931.7 | 7,714.2 | 2,217.5 | -1,243.3 | 6,470.9 | -3,460.8 | -32,269.0 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,614.4 | 24,007.0 | 607.3 | 3,522.5 | 27,529.5 | 2,915.1 | 88,752.0 |
| 2050 | Change | 10,309.2 | 8,011.0 | 2,298.2 | -1,389.5 | 6,621.5 | -3,687.7 | -35,956.7 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,559.3 | 24,957.7 | 601.7 | 3,645.4 | 28,603.1 | 3,043.7 | 91,795.0 |
| 2051 | Change | 10,703.8 | 8,326.3 | 2,377.4 | -1,546.0 | 6,780.3 | -3,923.4 | -39,880.1 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,536.8 | 25,946.6 | 590.2 | 3,774.8 | 29,721.4 | 3,184.6 | 94,979.2 |
| 2052 | Change | 11,107.7 | 8,645.6 | 2,462.1 | -1,713.1 | 6,932.5 | -4,175.2 | -44,055.4 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,535.5 | 26,910.6 | 625.0 | 3,907.5 | 30,818.0 | 3,282.5 | 98,263.8 |
| 2053 | Change | 11,522.3 | 8,974.9 | 2,547.4 | -1,889.3 | 7,085.6 | -4,436.7 | -48,492.1 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,681.6 | 27,957.1 | 724.5 | 4,041.5 | 31,998.6 | 3,317.0 | 101,582.2 |
| 2054 | Change | 12,051.7 | 9,312.0 | 2,739.6 | -2,078.7 | 7,233.3 | -4,818.4 | -53,310.4 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,747.6 | 29,020.0 | 727.6 | 4,179.2 | 33,199.3 | 3,451.6 | 105,033.1 |
| 2055 | Change | 12,500.0 | 9,661.4 | 2,838.6 | -2,282.8 | 7,378.6 | -5,121.4 | -58,431.8 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,881.7 | 30,125.2 | 756.5 | 4,326.6 | 34,451.9 | 3,570.2 | 108,603.6 |
| 2056 | Change | 12,972.2 | 10,028.4 | 2,943.7 | -2,501.6 | 7,526.8 | -5,445.3 | -63,877.2 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.28 | -2.33 | 3.74 | 24.02 | 6.07 | 107.62 |
| 2029 | Change | 0.56 | 0.80 | -0.24 | 0.00 | 0.80 | 0.25 | 0.25 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.92 | 21.79 | -1.87 | 3.89 | 25.68 | 5.76 | 109.34 |
| 2030 | Change | 2.44 | 2.09 | 0.35 | 0.00 | 2.09 | -0.35 | -0.11 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.69 | 22.85 | -0.15 | 4.02 | 26.86 | 4.17 | 109.41 |
| 2031 | Change | 5.16 | 3.25 | 1.91 | -0.04 | 3.21 | -1.95 | -2.06 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.21 | 23.70 | -0.49 | 4.11 | 27.81 | 4.60 | 109.92 |
| 2032 | Change | 5.67 | 4.09 | 1.58 | -0.11 | 3.98 | -1.69 | -3.68 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.54 | 25.49 | -0.95 | 4.18 | 29.68 | 5.13 | 110.92 |
| 2033 | Change | 7.02 | 5.43 | 1.59 | -0.17 | 5.26 | -1.76 | -5.31 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.24 | 26.62 | -0.38 | 4.24 | 30.86 | 4.62 | 111.35 |
| 2034 | Change | 8.72 | 6.83 | 1.89 | -0.24 | 6.59 | -2.13 | -7.24 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.33 | 28.78 | -0.45 | 4.28 | 33.06 | 4.73 | 111.87 |
| 2035 | Change | 10.78 | 9.38 | 1.40 | -0.30 | 9.08 | -1.70 | -8.68 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.96 | 30.17 | -1.21 | 4.34 | 34.52 | 5.56 | 113.21 |
| 2036 | Change | 11.35 | 10.33 | 1.03 | -0.35 | 9.98 | -1.38 | -9.74 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.39 | 30.25 | -0.86 | 4.39 | 34.64 | 5.25 | 114.25 |
| 2037 | Change | 11.72 | 10.41 | 1.31 | -0.41 | 10.00 | -1.72 | -11.11 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.56 | 30.30 | -0.74 | 4.44 | 34.74 | 5.18 | 115.21 |
| 2038 | Change | 11.83 | 10.40 | 1.43 | -0.46 | 9.93 | -1.89 | -12.60 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.75 | 30.29 | -0.53 | 4.48 | 34.77 | 5.02 | 116.01 |
| 2039 | Change | 11.95 | 10.34 | 1.60 | -0.53 | 9.82 | -2.13 | -14.27 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.36 | 30.10 | 0.26 | 4.51 | 34.61 | 4.25 | 116.05 |
| 2040 | Change | 12.49 | 10.15 | 2.34 | -0.61 | 9.54 | -2.95 | -16.70 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.53 | 30.20 | 0.33 | 4.53 | 34.73 | 4.20 | 116.02 |
| 2041 | Change | 12.59 | 10.20 | 2.39 | -0.71 | 9.49 | -3.10 | -19.19 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.70 | 30.36 | 0.34 | 4.55 | 34.90 | 4.20 | 116.03 |
| 2042 | Change | 12.69 | 10.24 | 2.45 | -0.81 | 9.43 | -3.26 | -21.75 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.96 | 30.43 | 0.54 | 4.56 | 34.99 | 4.03 | 115.87 |
| 2043 | Change | 12.89 | 10.26 | 2.62 | -0.92 | 9.34 | -3.54 | -24.51 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.09 | 30.53 | 0.56 | 4.56 | 35.09 | 4.00 | 115.70 |
| 2044 | Change | 12.97 | 10.30 | 2.67 | -1.03 | 9.27 | -3.70 | -27.33 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.23 | 30.59 | 0.64 | 4.56 | 35.15 | 3.92 | 115.49 |
| 2045 | Change | 13.05 | 10.30 | 2.75 | -1.15 | 9.15 | -3.90 | -30.26 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.38 | 30.66 | 0.72 | 4.57 | 35.23 | 3.85 | 115.28 |
| 2046 | Change | 13.13 | 10.31 | 2.82 | -1.27 | 9.04 | -4.09 | -33.29 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.56 | 30.71 | 0.86 | 4.56 | 35.27 | 3.70 | 114.95 |
| 2047 | Change | 13.27 | 10.29 | 2.99 | -1.40 | 8.89 | -4.38 | -36.50 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.65 | 30.78 | 0.88 | 4.55 | 35.33 | 3.67 | 114.62 |
| 2048 | Change | 13.31 | 10.29 | 3.02 | -1.53 | 8.76 | -4.54 | -39.77 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.61 | 30.83 | 0.78 | 4.54 | 35.36 | 3.75 | 114.40 |
| 2049 | Change | 13.24 | 10.28 | 2.96 | -1.66 | 8.62 | -4.61 | -43.01 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.67 | 30.89 | 0.78 | 4.53 | 35.43 | 3.75 | 114.21 |
| 2050 | Change | 13.27 | 10.31 | 2.96 | -1.79 | 8.52 | -4.75 | -46.27 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.76 | 31.02 | 0.75 | 4.53 | 35.55 | 3.78 | 114.08 |
| 2051 | Change | 13.30 | 10.35 | 2.95 | -1.92 | 8.43 | -4.88 | -49.56 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.85 | 31.14 | 0.71 | 4.53 | 35.67 | 3.82 | 114.00 |
| 2052 | Change | 13.33 | 10.38 | 2.96 | -2.06 | 8.32 | -5.01 | -52.88 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.92 | 31.20 | 0.72 | 4.53 | 35.73 | 3.81 | 113.92 |
| 2053 | Change | 13.36 | 10.41 | 2.95 | -2.19 | 8.21 | -5.14 | -56.22 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.12 | 31.31 | 0.81 | 4.53 | 35.84 | 3.71 | 113.76 |
| 2054 | Change | 13.50 | 10.43 | 3.07 | -2.33 | 8.10 | -5.40 | -59.70 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.18 | 31.40 | 0.79 | 4.52 | 35.92 | 3.73 | 113.63 |
| 2055 | Change | 13.52 | 10.45 | 3.07 | -2.47 | 7.98 | -5.54 | -63.21 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.27 | 31.48 | 0.79 | 4.52 | 36.00 | 3.73 | 113.50 |
| 2056 | Change | 13.56 | 10.48 | 3.08 | -2.61 | 7.87 | -5.69 | -66.75 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$355.7B** (positive here means a margin). The whole federal budget has the **$2,303.8B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `a6e07892d8c465b6435ab7a73142b74586308bd260626fb7f94eb728624fb134`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
