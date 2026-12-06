# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.44 trillion (4.50% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.46 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 118.0% of GDP in FY2040 and 118.6% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 124.0% and 135.0%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,349.8 | 6,671.7 |
| Primary spending | 10,806.3 | 16,303.4 | 5,497.1 |
| Primary balance (+ surplus) | -1,128.2 | 46.3 | 1,174.6 |
| Net interest | 2,772.2 | 2,482.3 | -289.9 |
| Total spending | 13,578.6 | 18,785.8 | 5,207.2 |
| Deficit (+ borrowing) | 3,900.5 | 2,436.0 | -1,464.5 |
| Public debt | 71,902.5 | 63,910.9 | -7,991.5 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,482.3B net interest − ($46.3B primary balance) = $2,436.0B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -262.9 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -289.9 |
| Equals the plan’s overall deficit | 2,436.0 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 86.6 | 0.0 | 1.7 | 2,186.8 |
| 2030 | 2,284.8 | 116.5 | -181.8 | 2.2 | 2,221.6 |
| 2031 | 2,375.4 | 70.2 | -744.7 | -12.1 | 1,688.9 |
| 2032 | 2,535.1 | 140.4 | -708.6 | -36.6 | 1,930.2 |
| 2033 | 2,882.7 | 85.4 | -679.7 | -60.7 | 2,227.7 |
| 2034 | 2,927.2 | -7.5 | -738.4 | -89.6 | 2,091.8 |
| 2035 | 2,894.9 | 112.2 | -667.1 | -118.9 | 2,221.1 |
| 2036 | 3,238.9 | 324.5 | -725.6 | -143.0 | 2,694.8 |
| 2037 | 3,380.2 | 213.5 | -768.0 | -172.0 | 2,653.7 |
| 2038 | 3,558.3 | 177.4 | -811.4 | -203.6 | 2,720.6 |
| 2039 | 3,729.9 | 110.7 | -858.6 | -240.4 | 2,741.7 |
| 2040 | 3,900.5 | -262.9 | -911.6 | -289.9 | 2,436.0 |
| 2041 | 4,102.4 | -291.1 | -956.1 | -352.2 | 2,503.0 |
| 2042 | 4,353.0 | -324.7 | -1,003.3 | -421.5 | 2,603.4 |
| 2043 | 4,580.3 | -365.3 | -1,117.7 | -498.4 | 2,598.8 |
| 2044 | 4,834.5 | -399.2 | -1,168.9 | -582.9 | 2,683.6 |
| 2045 | 5,090.3 | -437.2 | -1,241.0 | -675.0 | 2,737.1 |
| 2046 | 5,357.8 | -480.3 | -1,304.9 | -776.6 | 2,795.9 |
| 2047 | 5,651.7 | -528.3 | -1,435.1 | -887.7 | 2,800.7 |
| 2048 | 5,950.8 | -571.0 | -1,484.6 | -1,008.5 | 2,886.7 |
| 2049 | 6,278.2 | -616.5 | -1,467.6 | -1,136.5 | 3,057.7 |
| 2050 | 6,602.8 | -647.2 | -1,512.3 | -1,272.5 | 3,170.9 |
| 2051 | 6,967.2 | -669.9 | -1,563.6 | -1,418.1 | 3,315.5 |
| 2052 | 7,359.8 | -696.1 | -1,616.9 | -1,573.6 | 3,473.2 |
| 2053 | 7,719.2 | -724.7 | -1,668.4 | -1,737.6 | 3,588.6 |
| 2054 | 8,135.4 | -757.5 | -1,822.3 | -1,914.2 | 3,641.4 |
| 2055 | 8,573.0 | -786.0 | -1,887.1 | -2,104.5 | 3,795.5 |
| 2056 | 9,015.5 | -819.4 | -1,952.2 | -2,308.6 | 3,935.4 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 118.0% of GDP in FY2040 and 118.6% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 124.0% of GDP in FY2040 and 135.0% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 123.4% of GDP in FY2040 and 134.1% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.07 | 107.6 |
| 2030 | 109.5 | -354.2 | 116.9 | 116.9 | 116.9 | 109.8 | 6.25 | 109.8 |
| 2031 | 109.8 | 176.5 | 106.5 | 399.8 | 404.3 | 110.8 | 5.09 | 110.8 |
| 2035 | 112.9 | 252.5 | -45.1 | 1,288.9 | 1,416.6 | 116.1 | 5.50 | 115.5 |
| 2040 | 118.0 | 311.8 | 0.0 | 2,692.1 | 3,241.8 | 124.0 | 5.28 | 123.4 |
| 2045 | 118.4 | 432.8 | 3.2 | 4,590.3 | 6,004.9 | 127.6 | 5.21 | 127.0 |
| 2050 | 118.1 | 463.7 | -7.7 | 7,046.8 | 10,012.6 | 131.0 | 5.15 | 130.2 |
| 2056 | 118.6 | 367.3 | 65.9 | 9,698.4 | 15,693.7 | 135.0 | 5.20 | 134.1 |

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
| 2030 | Booked plan | 7,381.0 | 8,145.7 | -764.7 | 1,456.9 | 9,602.7 | 2,221.6 | 40,950.1 |
| 2030 | Change | 847.2 | 781.9 | 65.3 | 2.2 | 784.1 | -63.1 | 25.2 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,740.6 | 8,866.9 | -126.3 | 1,562.5 | 10,429.4 | 1,688.9 | 42,601.9 |
| 2031 | Change | 1,934.6 | 1,260.1 | 674.5 | -12.1 | 1,248.0 | -686.6 | -661.4 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,279.2 | 9,545.8 | -266.6 | 1,663.6 | 11,209.4 | 1,930.2 | 44,486.9 |
| 2032 | Change | 2,215.4 | 1,647.2 | 568.2 | -36.6 | 1,610.6 | -604.9 | -1,266.3 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,185.4 | 10,655.8 | -470.4 | 1,757.3 | 12,413.0 | 2,227.7 | 46,655.5 |
| 2033 | Change | 2,862.2 | 2,267.9 | 594.3 | -60.7 | 2,207.2 | -655.0 | -1,921.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,305.1 | 11,544.9 | -239.8 | 1,852.0 | 13,396.9 | 2,091.8 | 48,678.4 |
| 2034 | Change | 3,707.2 | 2,961.3 | 745.9 | -89.6 | 2,871.7 | -835.5 | -2,756.7 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,675.2 | 12,953.8 | -278.6 | 1,942.4 | 14,896.3 | 2,221.1 | 50,829.8 |
| 2035 | Change | 4,777.0 | 4,222.0 | 554.9 | -118.9 | 4,103.1 | -673.9 | -3,430.6 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,448.6 | 14,095.0 | -646.4 | 2,048.4 | 16,143.4 | 2,694.8 | 53,458.4 |
| 2036 | Change | 5,224.3 | 4,823.2 | 401.1 | -143.0 | 4,680.1 | -544.1 | -3,974.7 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,164.4 | 14,664.9 | -500.5 | 2,153.2 | 16,818.1 | 2,653.7 | 56,062.9 |
| 2037 | Change | 5,598.4 | 5,044.0 | 554.5 | -172.0 | 4,872.0 | -726.5 | -4,701.2 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,784.9 | 15,242.1 | -457.1 | 2,263.5 | 17,505.6 | 2,720.6 | 58,750.9 |
| 2038 | Change | 5,864.5 | 5,230.5 | 634.0 | -203.6 | 5,026.8 | -837.7 | -5,538.9 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,441.3 | 15,808.4 | -367.1 | 2,374.6 | 18,183.0 | 2,741.7 | 61,475.1 |
| 2039 | Change | 6,147.3 | 5,399.5 | 747.8 | -240.4 | 5,159.1 | -988.2 | -6,527.1 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,349.8 | 16,303.4 | 46.3 | 2,482.3 | 18,785.8 | 2,436.0 | 63,910.9 |
| 2040 | Change | 6,671.7 | 5,497.1 | 1,174.6 | -289.9 | 5,207.2 | -1,464.5 | -7,991.5 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,065.8 | 16,979.9 | 85.9 | 2,588.9 | 19,568.9 | 2,503.0 | 66,415.6 |
| 2041 | Change | 6,981.6 | 5,734.5 | 1,247.2 | -352.2 | 5,382.3 | -1,599.3 | -9,590.9 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,804.8 | 17,704.7 | 100.0 | 2,703.4 | 20,408.2 | 2,603.4 | 69,018.7 |
| 2042 | Change | 7,303.1 | 5,975.0 | 1,328.1 | -421.5 | 5,553.5 | -1,749.6 | -11,340.4 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,630.5 | 18,411.7 | 218.8 | 2,817.7 | 21,229.4 | 2,598.8 | 71,618.2 |
| 2043 | Change | 7,692.5 | 6,209.5 | 1,483.1 | -498.4 | 5,711.1 | -1,981.5 | -13,321.9 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,407.7 | 19,162.9 | 244.8 | 2,928.5 | 22,091.3 | 2,683.6 | 74,301.3 |
| 2044 | Change | 8,031.9 | 6,463.9 | 1,568.1 | -582.9 | 5,881.0 | -2,150.9 | -15,472.8 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,213.0 | 19,908.7 | 304.3 | 3,041.3 | 22,950.0 | 2,737.1 | 77,038.1 |
| 2045 | Change | 8,382.2 | 6,704.0 | 1,678.2 | -675.0 | 6,029.1 | -2,353.2 | -17,826.0 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,047.3 | 20,682.6 | 364.7 | 3,160.6 | 23,843.2 | 2,795.9 | 79,834.4 |
| 2046 | Change | 8,738.6 | 6,953.3 | 1,785.3 | -776.6 | 6,176.7 | -2,561.9 | -20,387.9 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 21,942.3 | 21,466.4 | 475.9 | 3,276.6 | 24,742.9 | 2,800.7 | 82,636.5 |
| 2047 | Change | 9,154.0 | 7,190.6 | 1,963.4 | -887.7 | 6,303.0 | -2,851.1 | -23,239.0 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,796.7 | 22,291.0 | 505.7 | 3,392.4 | 25,683.4 | 2,886.7 | 85,524.0 |
| 2048 | Change | 9,509.3 | 7,453.7 | 2,055.6 | -1,008.5 | 6,445.1 | -3,064.1 | -26,303.1 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,584.2 | 23,129.7 | 454.5 | 3,512.1 | 26,641.9 | 3,057.7 | 88,582.2 |
| 2049 | Change | 9,798.2 | 7,714.2 | 2,084.0 | -1,136.5 | 6,577.7 | -3,220.5 | -29,523.6 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,475.6 | 24,007.0 | 468.6 | 3,639.5 | 27,646.5 | 3,170.9 | 91,753.2 |
| 2050 | Change | 10,170.4 | 8,011.0 | 2,159.4 | -1,272.5 | 6,738.5 | -3,431.9 | -32,955.5 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,415.4 | 24,957.7 | 457.7 | 3,773.3 | 28,731.0 | 3,315.5 | 95,068.1 |
| 2051 | Change | 10,559.9 | 8,326.3 | 2,233.5 | -1,418.1 | 6,908.3 | -3,651.6 | -36,607.1 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,387.7 | 25,946.6 | 441.1 | 3,914.3 | 29,860.9 | 3,473.2 | 98,540.9 |
| 2052 | Change | 10,958.6 | 8,645.6 | 2,313.0 | -1,573.6 | 7,072.0 | -3,886.6 | -40,493.7 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,381.2 | 26,910.6 | 470.6 | 4,059.2 | 30,969.7 | 3,588.6 | 102,131.5 |
| 2053 | Change | 11,367.9 | 8,974.9 | 2,393.0 | -1,737.6 | 7,237.3 | -4,130.7 | -44,624.3 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,521.8 | 27,957.1 | 564.7 | 4,206.1 | 32,163.2 | 3,641.4 | 105,774.3 |
| 2054 | Change | 11,891.9 | 9,312.0 | 2,579.8 | -1,914.2 | 7,397.9 | -4,494.0 | -49,118.3 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,582.1 | 29,020.0 | 562.0 | 4,357.6 | 33,377.6 | 3,795.5 | 109,569.0 |
| 2055 | Change | 12,334.4 | 9,661.4 | 2,673.1 | -2,104.5 | 7,556.9 | -4,777.5 | -53,895.9 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,709.5 | 30,125.2 | 584.3 | 4,519.6 | 34,644.9 | 3,935.4 | 113,504.8 |
| 2056 | Change | 12,800.0 | 10,028.4 | 2,771.6 | -2,308.6 | 7,719.9 | -5,080.1 | -58,976.0 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.28 | -2.33 | 3.74 | 24.02 | 6.07 | 107.62 |
| 2029 | Change | 0.56 | 0.80 | -0.24 | 0.00 | 0.80 | 0.25 | 0.25 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.74 | 21.79 | -2.05 | 3.90 | 25.68 | 5.94 | 109.52 |
| 2030 | Change | 2.27 | 2.09 | 0.17 | 0.01 | 2.10 | -0.17 | 0.07 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.85 | -0.33 | 4.03 | 26.87 | 4.35 | 109.76 |
| 2031 | Change | 4.98 | 3.25 | 1.74 | -0.03 | 3.22 | -1.77 | -1.70 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.70 | -0.66 | 4.13 | 27.83 | 4.79 | 110.45 |
| 2032 | Change | 5.50 | 4.09 | 1.41 | -0.09 | 4.00 | -1.50 | -3.14 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.37 | 25.49 | -1.13 | 4.20 | 29.70 | 5.33 | 111.63 |
| 2033 | Change | 6.85 | 5.43 | 1.42 | -0.15 | 5.28 | -1.57 | -4.60 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.06 | 26.62 | -0.55 | 4.27 | 30.89 | 4.82 | 112.23 |
| 2034 | Change | 8.55 | 6.83 | 1.72 | -0.21 | 6.62 | -1.93 | -6.36 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.16 | 28.78 | -0.62 | 4.32 | 33.09 | 4.93 | 112.93 |
| 2035 | Change | 10.61 | 9.38 | 1.23 | -0.26 | 9.12 | -1.50 | -7.62 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.79 | 30.17 | -1.38 | 4.39 | 34.56 | 5.77 | 114.44 |
| 2036 | Change | 11.18 | 10.33 | 0.86 | -0.31 | 10.02 | -1.16 | -8.51 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.22 | 30.25 | -1.03 | 4.44 | 34.70 | 5.47 | 115.66 |
| 2037 | Change | 11.55 | 10.41 | 1.14 | -0.35 | 10.05 | -1.50 | -9.70 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.39 | 30.30 | -0.91 | 4.50 | 34.80 | 5.41 | 116.80 |
| 2038 | Change | 11.66 | 10.40 | 1.26 | -0.40 | 9.99 | -1.67 | -11.01 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.58 | 30.29 | -0.70 | 4.55 | 34.84 | 5.25 | 117.78 |
| 2039 | Change | 11.78 | 10.34 | 1.43 | -0.46 | 9.88 | -1.89 | -12.50 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.18 | 30.10 | 0.09 | 4.58 | 34.68 | 4.50 | 117.99 |
| 2040 | Change | 12.32 | 10.15 | 2.17 | -0.54 | 9.61 | -2.70 | -14.75 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.36 | 30.20 | 0.15 | 4.61 | 34.81 | 4.45 | 118.14 |
| 2041 | Change | 12.42 | 10.20 | 2.22 | -0.63 | 9.57 | -2.84 | -17.06 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.53 | 30.36 | 0.17 | 4.64 | 34.99 | 4.46 | 118.33 |
| 2042 | Change | 12.52 | 10.24 | 2.28 | -0.72 | 9.52 | -3.00 | -19.44 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.79 | 30.43 | 0.36 | 4.66 | 35.08 | 4.29 | 118.36 |
| 2043 | Change | 12.71 | 10.26 | 2.45 | -0.82 | 9.44 | -3.27 | -22.02 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 30.92 | 30.53 | 0.39 | 4.67 | 35.20 | 4.28 | 118.38 |
| 2044 | Change | 12.80 | 10.30 | 2.50 | -0.93 | 9.37 | -3.43 | -24.65 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.06 | 30.59 | 0.47 | 4.67 | 35.26 | 4.21 | 118.36 |
| 2045 | Change | 12.88 | 10.30 | 2.58 | -1.04 | 9.26 | -3.62 | -27.39 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.20 | 30.66 | 0.54 | 4.69 | 35.34 | 4.14 | 118.35 |
| 2046 | Change | 12.95 | 10.31 | 2.65 | -1.15 | 9.16 | -3.80 | -30.22 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.39 | 30.71 | 0.68 | 4.69 | 35.39 | 4.01 | 118.21 |
| 2047 | Change | 13.09 | 10.29 | 2.81 | -1.27 | 9.02 | -4.08 | -33.24 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.47 | 30.78 | 0.70 | 4.68 | 35.46 | 3.99 | 118.08 |
| 2048 | Change | 13.13 | 10.29 | 2.84 | -1.39 | 8.90 | -4.23 | -36.32 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.43 | 30.83 | 0.61 | 4.68 | 35.51 | 4.08 | 118.06 |
| 2049 | Change | 13.06 | 10.28 | 2.78 | -1.51 | 8.77 | -4.29 | -39.35 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.50 | 30.89 | 0.60 | 4.68 | 35.58 | 4.08 | 118.07 |
| 2050 | Change | 13.09 | 10.31 | 2.78 | -1.64 | 8.67 | -4.42 | -42.41 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.58 | 31.02 | 0.57 | 4.69 | 35.70 | 4.12 | 118.14 |
| 2051 | Change | 13.12 | 10.35 | 2.78 | -1.76 | 8.58 | -4.54 | -45.49 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.67 | 31.14 | 0.53 | 4.70 | 35.84 | 4.17 | 118.28 |
| 2052 | Change | 13.15 | 10.38 | 2.78 | -1.89 | 8.49 | -4.67 | -48.60 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.74 | 31.20 | 0.55 | 4.71 | 35.91 | 4.16 | 118.41 |
| 2053 | Change | 13.18 | 10.41 | 2.77 | -2.01 | 8.39 | -4.79 | -51.74 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 31.94 | 31.31 | 0.63 | 4.71 | 36.02 | 4.08 | 118.46 |
| 2054 | Change | 13.32 | 10.43 | 2.89 | -2.14 | 8.29 | -5.03 | -55.01 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.00 | 31.40 | 0.61 | 4.71 | 36.11 | 4.11 | 118.54 |
| 2055 | Change | 13.34 | 10.45 | 2.89 | -2.28 | 8.18 | -5.17 | -58.31 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.09 | 31.48 | 0.61 | 4.72 | 36.21 | 4.11 | 118.62 |
| 2056 | Change | 13.38 | 10.48 | 2.90 | -2.41 | 8.07 | -5.31 | -61.63 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$262.9B** (positive here means a margin). The whole federal budget has the **$2,436.0B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `2040d9131923fd1b1a83d5fe9e0b077048c9ae4e224ca59aaad2a8d395eefa8d`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
