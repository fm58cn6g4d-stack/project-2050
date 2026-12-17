# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.98 trillion (3.65% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.92 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.3% of GDP in FY2040 and 99.0% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 117.2% and 115.4%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,577.9 | 6,899.9 |
| Primary spending | 10,806.3 | 16,209.5 | 5,403.2 |
| Primary balance (+ surplus) | -1,128.2 | 368.4 | 1,496.6 |
| Net interest | 2,772.2 | 2,345.8 | -426.4 |
| Total spending | 13,578.6 | 18,555.4 | 4,976.8 |
| Deficit (+ borrowing) | 3,900.5 | 1,977.4 | -1,923.0 |
| Public debt | 71,902.5 | 60,263.6 | -11,638.8 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,345.8B net interest − ($368.4B primary balance) = $1,977.4B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -556.7 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -426.4 |
| Equals the plan’s overall deficit | 1,977.4 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 68.2 | -181.3 | 0.9 | 2,172.6 |
| 2031 | 2,375.4 | -12.9 | -772.6 | -16.5 | 1,573.4 |
| 2032 | 2,535.1 | 15.0 | -721.5 | -46.0 | 1,782.5 |
| 2033 | 2,882.7 | -88.5 | -690.3 | -76.7 | 2,027.1 |
| 2034 | 2,927.2 | -191.9 | -773.2 | -114.2 | 1,847.9 |
| 2035 | 2,894.9 | -196.8 | -679.1 | -155.2 | 1,863.8 |
| 2036 | 3,238.9 | 93.9 | -768.6 | -192.6 | 2,371.5 |
| 2037 | 3,380.2 | -248.3 | -801.6 | -240.6 | 2,089.7 |
| 2038 | 3,558.3 | -283.7 | -838.1 | -295.1 | 2,141.4 |
| 2039 | 3,729.9 | -346.3 | -886.0 | -355.5 | 2,142.2 |
| 2040 | 3,900.5 | -556.7 | -939.9 | -426.4 | 1,977.4 |
| 2041 | 4,102.4 | -616.8 | -987.6 | -508.6 | 1,989.4 |
| 2042 | 4,353.0 | -680.6 | -1,036.5 | -600.5 | 2,035.4 |
| 2043 | 4,580.3 | -748.4 | -1,150.5 | -702.0 | 1,979.4 |
| 2044 | 4,834.5 | -807.9 | -1,201.5 | -813.0 | 2,012.3 |
| 2045 | 5,090.3 | -870.3 | -1,273.0 | -933.7 | 2,013.2 |
| 2046 | 5,357.8 | -938.0 | -1,334.8 | -1,066.5 | 2,018.4 |
| 2047 | 5,651.7 | -1,005.8 | -1,458.7 | -1,210.5 | 1,976.7 |
| 2048 | 5,950.8 | -1,069.4 | -1,504.4 | -1,366.1 | 2,010.9 |
| 2049 | 6,278.2 | -1,134.6 | -1,561.9 | -1,532.4 | 2,049.2 |
| 2050 | 6,602.8 | -1,184.4 | -1,604.8 | -1,710.9 | 2,102.6 |
| 2051 | 6,967.2 | -1,225.5 | -1,649.8 | -1,901.6 | 2,190.2 |
| 2052 | 7,359.8 | -1,269.8 | -1,695.0 | -2,104.9 | 2,290.2 |
| 2053 | 7,719.2 | -1,317.3 | -1,739.6 | -2,318.6 | 2,343.7 |
| 2054 | 8,135.4 | -1,369.1 | -1,789.1 | -2,545.4 | 2,431.9 |
| 2055 | 8,573.0 | -1,417.9 | -1,842.1 | -2,786.6 | 2,526.5 |
| 2056 | 9,015.5 | -1,476.0 | -1,955.4 | -3,046.0 | 2,538.0 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.3% of GDP in FY2040 and 99.0% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 117.2% of GDP in FY2040 and 115.4% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 116.7% of GDP in FY2040 and 114.5% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.12 | 109.7 |
| 2031 | 109.3 | 176.5 | 107.4 | 400.3 | 404.7 | 110.4 | 4.80 | 110.4 |
| 2035 | 110.4 | 252.5 | -82.8 | 1,288.9 | 1,418.6 | 113.6 | 4.62 | 113.3 |
| 2040 | 111.3 | 311.8 | -0.0 | 2,692.1 | 3,242.4 | 117.2 | 4.44 | 116.7 |
| 2045 | 108.0 | 432.8 | -0.6 | 4,589.3 | 6,001.4 | 117.2 | 4.09 | 116.7 |
| 2050 | 103.5 | 463.7 | 40.1 | 7,101.0 | 10,052.0 | 116.5 | 3.84 | 115.6 |
| 2056 | 99.0 | 367.3 | 44.9 | 9,633.7 | 15,611.1 | 115.4 | 3.71 | 114.5 |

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
| 2030 | Booked plan | 7,378.9 | 8,095.8 | -716.9 | 1,455.7 | 9,551.5 | 2,172.6 | 40,892.2 |
| 2030 | Change | 845.1 | 732.0 | 113.1 | 0.9 | 732.9 | -112.2 | -32.7 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,780.2 | 8,795.5 | -15.3 | 1,558.1 | 10,353.6 | 1,573.4 | 42,428.6 |
| 2031 | Change | 1,974.2 | 1,188.7 | 785.5 | -16.5 | 1,172.2 | -802.0 | -834.7 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,319.1 | 9,447.5 | -128.3 | 1,654.2 | 11,101.7 | 1,782.5 | 44,165.9 |
| 2032 | Change | 2,255.4 | 1,548.8 | 706.5 | -46.0 | 1,502.8 | -752.5 | -1,587.2 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,226.6 | 10,512.5 | -285.9 | 1,741.2 | 12,253.7 | 2,027.1 | 46,134.0 |
| 2033 | Change | 2,903.5 | 2,124.7 | 778.8 | -76.7 | 2,048.0 | -855.5 | -2,442.8 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,347.9 | 11,368.5 | -20.6 | 1,827.3 | 13,195.8 | 1,847.9 | 47,913.1 |
| 2034 | Change | 3,749.9 | 2,784.8 | 965.1 | -114.2 | 2,670.6 | -1,079.3 | -3,522.1 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,755.7 | 12,713.3 | 42.4 | 1,906.1 | 14,619.5 | 1,863.8 | 49,707.2 |
| 2035 | Change | 4,857.5 | 3,981.5 | 875.9 | -155.2 | 3,826.3 | -1,031.1 | -4,553.2 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,569.5 | 13,942.2 | -372.7 | 1,998.8 | 15,941.0 | 2,371.5 | 52,012.4 |
| 2036 | Change | 5,345.2 | 4,670.4 | 674.8 | -192.6 | 4,477.8 | -867.4 | -5,420.6 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,524.8 | 14,529.8 | -5.0 | 2,084.7 | 16,614.5 | 2,089.7 | 54,052.9 |
| 2037 | Change | 5,958.9 | 4,908.9 | 1,050.0 | -240.6 | 4,668.4 | -1,290.5 | -6,711.2 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,159.1 | 15,128.5 | 30.6 | 2,172.1 | 17,300.5 | 2,141.4 | 56,161.8 |
| 2038 | Change | 6,238.6 | 5,116.9 | 1,121.8 | -295.1 | 4,821.8 | -1,416.9 | -8,128.1 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,829.6 | 15,712.3 | 117.4 | 2,259.5 | 17,971.8 | 2,142.2 | 58,286.4 |
| 2039 | Change | 6,535.6 | 5,303.3 | 1,232.3 | -355.5 | 4,947.9 | -1,587.7 | -9,715.8 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,577.9 | 16,209.5 | 368.4 | 2,345.8 | 18,555.4 | 1,977.4 | 60,263.6 |
| 2040 | Change | 6,899.9 | 5,403.2 | 1,496.6 | -426.4 | 4,976.8 | -1,923.0 | -11,638.8 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,293.0 | 16,849.9 | 443.1 | 2,432.5 | 19,282.4 | 1,989.4 | 62,254.7 |
| 2041 | Change | 7,208.7 | 5,604.4 | 1,604.3 | -508.6 | 5,095.8 | -2,112.9 | -13,751.8 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,030.3 | 17,541.3 | 489.1 | 2,524.4 | 20,065.7 | 2,035.4 | 64,289.8 |
| 2042 | Change | 7,528.6 | 5,811.5 | 1,717.1 | -600.5 | 5,211.0 | -2,317.6 | -16,069.4 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,853.8 | 18,219.1 | 634.7 | 2,614.0 | 20,833.2 | 1,979.4 | 66,269.8 |
| 2043 | Change | 7,915.8 | 6,016.9 | 1,898.9 | -702.0 | 5,314.9 | -2,600.9 | -18,670.3 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,630.1 | 18,944.0 | 686.1 | 2,698.3 | 21,642.4 | 2,012.3 | 68,281.6 |
| 2044 | Change | 8,254.3 | 6,245.0 | 2,009.3 | -813.0 | 5,432.0 | -2,822.3 | -21,492.6 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,434.7 | 19,665.3 | 769.4 | 2,782.6 | 22,447.9 | 2,013.2 | 70,294.5 |
| 2045 | Change | 8,604.0 | 6,460.6 | 2,143.3 | -933.7 | 5,526.9 | -3,077.0 | -24,569.6 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,266.1 | 20,413.8 | 852.3 | 2,870.7 | 23,284.5 | 2,018.4 | 72,313.3 |
| 2046 | Change | 8,957.4 | 6,684.5 | 2,272.8 | -1,066.5 | 5,618.0 | -3,339.4 | -27,909.0 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,156.6 | 21,179.6 | 977.0 | 2,953.7 | 24,133.4 | 1,976.7 | 74,291.4 |
| 2047 | Change | 9,368.4 | 6,903.9 | 2,464.5 | -1,210.5 | 5,693.4 | -3,675.0 | -31,584.0 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,008.8 | 21,984.8 | 1,024.0 | 3,034.8 | 25,019.6 | 2,010.9 | 76,303.2 |
| 2048 | Change | 9,721.3 | 7,147.5 | 2,573.8 | -1,366.1 | 5,781.4 | -3,940.0 | -35,524.0 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,873.6 | 22,806.6 | 1,067.0 | 3,116.2 | 25,922.8 | 2,049.2 | 78,352.8 |
| 2049 | Change | 10,087.6 | 7,391.1 | 2,696.6 | -1,532.4 | 5,858.6 | -4,229.0 | -39,752.9 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,767.2 | 23,668.7 | 1,098.4 | 3,201.1 | 26,869.8 | 2,102.6 | 80,455.6 |
| 2050 | Change | 10,462.0 | 7,672.7 | 2,789.3 | -1,710.9 | 5,961.8 | -4,500.2 | -44,253.1 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,703.1 | 24,603.6 | 1,099.5 | 3,289.7 | 27,893.3 | 2,190.2 | 82,645.1 |
| 2051 | Change | 10,847.6 | 7,972.2 | 2,875.3 | -1,901.6 | 6,070.6 | -4,777.0 | -49,030.1 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,669.5 | 25,576.6 | 1,092.9 | 3,383.1 | 28,959.7 | 2,290.2 | 84,934.8 |
| 2052 | Change | 11,240.4 | 8,275.6 | 2,964.8 | -2,104.9 | 6,170.7 | -5,069.7 | -54,099.7 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,658.8 | 26,524.3 | 1,134.5 | 3,478.2 | 30,002.5 | 2,343.7 | 87,280.6 |
| 2053 | Change | 11,645.6 | 8,588.7 | 3,056.9 | -2,318.6 | 6,270.1 | -5,375.5 | -59,475.2 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,697.2 | 27,554.2 | 1,143.0 | 3,574.9 | 31,129.1 | 2,431.9 | 89,713.9 |
| 2054 | Change | 12,067.3 | 8,909.1 | 3,158.2 | -2,545.4 | 6,363.8 | -5,703.5 | -65,178.7 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,748.3 | 28,599.4 | 1,148.9 | 3,675.4 | 32,274.9 | 2,526.5 | 92,239.6 |
| 2055 | Change | 12,500.7 | 9,240.8 | 3,259.9 | -2,786.6 | 6,454.2 | -6,046.5 | -71,225.3 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,930.3 | 29,686.1 | 1,244.1 | 3,782.2 | 33,468.3 | 2,538.0 | 94,778.1 |
| 2056 | Change | 13,020.7 | 9,589.3 | 3,431.4 | -3,046.0 | 6,543.3 | -6,477.4 | -77,702.7 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.73 | 21.65 | -1.92 | 3.89 | 25.55 | 5.81 | 109.36 |
| 2030 | Change | 2.26 | 1.96 | 0.30 | 0.00 | 1.96 | -0.30 | -0.09 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.62 | 22.66 | -0.04 | 4.01 | 26.68 | 4.05 | 109.32 |
| 2031 | Change | 5.09 | 3.06 | 2.02 | -0.04 | 3.02 | -2.07 | -2.15 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.14 | 23.46 | -0.32 | 4.11 | 27.56 | 4.43 | 109.66 |
| 2032 | Change | 5.60 | 3.85 | 1.75 | -0.11 | 3.73 | -1.87 | -3.94 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.47 | 25.15 | -0.68 | 4.17 | 29.32 | 4.85 | 110.38 |
| 2033 | Change | 6.95 | 5.08 | 1.86 | -0.18 | 4.90 | -2.05 | -5.84 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.16 | 26.21 | -0.05 | 4.21 | 30.42 | 4.26 | 110.47 |
| 2034 | Change | 8.65 | 6.42 | 2.23 | -0.26 | 6.16 | -2.49 | -8.12 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.24 | 0.09 | 4.23 | 32.48 | 4.14 | 110.43 |
| 2035 | Change | 10.79 | 8.85 | 1.95 | -0.34 | 8.50 | -2.29 | -10.12 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.85 | -0.80 | 4.28 | 34.13 | 5.08 | 111.35 |
| 2036 | Change | 11.44 | 10.00 | 1.44 | -0.41 | 9.59 | -1.86 | -11.60 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.96 | 29.98 | -0.01 | 4.30 | 34.28 | 4.31 | 111.51 |
| 2037 | Change | 12.29 | 10.13 | 2.17 | -0.50 | 9.63 | -2.66 | -13.85 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 30.08 | 0.06 | 4.32 | 34.39 | 4.26 | 111.65 |
| 2038 | Change | 12.40 | 10.17 | 2.23 | -0.59 | 9.59 | -2.82 | -16.16 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 30.10 | 0.22 | 4.33 | 34.43 | 4.10 | 111.67 |
| 2039 | Change | 12.52 | 10.16 | 2.36 | -0.68 | 9.48 | -3.04 | -18.61 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.93 | 0.68 | 4.33 | 34.26 | 3.65 | 111.26 |
| 2040 | Change | 12.74 | 9.98 | 2.76 | -0.79 | 9.19 | -3.55 | -21.49 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.76 | 29.97 | 0.79 | 4.33 | 34.30 | 3.54 | 110.74 |
| 2041 | Change | 12.82 | 9.97 | 2.85 | -0.90 | 9.06 | -3.76 | -24.46 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.91 | 30.08 | 0.84 | 4.33 | 34.40 | 3.49 | 110.23 |
| 2042 | Change | 12.91 | 9.96 | 2.94 | -1.03 | 8.93 | -3.97 | -27.55 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 30.11 | 1.05 | 4.32 | 34.43 | 3.27 | 109.52 |
| 2043 | Change | 13.08 | 9.94 | 3.14 | -1.16 | 8.78 | -4.30 | -30.86 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.27 | 30.18 | 1.09 | 4.30 | 34.48 | 3.21 | 108.79 |
| 2044 | Change | 13.15 | 9.95 | 3.20 | -1.30 | 8.65 | -4.50 | -34.24 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.21 | 1.18 | 4.28 | 34.49 | 3.09 | 108.00 |
| 2045 | Change | 13.22 | 9.93 | 3.29 | -1.43 | 8.49 | -4.73 | -37.75 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.52 | 30.26 | 1.26 | 4.26 | 34.52 | 2.99 | 107.20 |
| 2046 | Change | 13.28 | 9.91 | 3.37 | -1.58 | 8.33 | -4.95 | -41.37 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.69 | 30.30 | 1.40 | 4.23 | 34.52 | 2.83 | 106.27 |
| 2047 | Change | 13.40 | 9.88 | 3.53 | -1.73 | 8.14 | -5.26 | -45.18 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.35 | 1.41 | 4.19 | 34.54 | 2.78 | 105.35 |
| 2048 | Change | 13.42 | 9.87 | 3.55 | -1.89 | 7.98 | -5.44 | -49.05 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.40 | 1.42 | 4.15 | 34.55 | 2.73 | 104.42 |
| 2049 | Change | 13.44 | 9.85 | 3.59 | -2.04 | 7.81 | -5.64 | -52.98 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.46 | 1.41 | 4.12 | 34.58 | 2.71 | 103.53 |
| 2050 | Change | 13.46 | 9.87 | 3.59 | -2.20 | 7.67 | -5.79 | -56.95 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.58 | 1.37 | 4.09 | 34.66 | 2.72 | 102.70 |
| 2051 | Change | 13.48 | 9.91 | 3.57 | -2.36 | 7.54 | -5.94 | -60.93 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.70 | 1.31 | 4.06 | 34.76 | 2.75 | 101.95 |
| 2052 | Change | 13.49 | 9.93 | 3.56 | -2.53 | 7.41 | -6.09 | -64.93 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.75 | 1.32 | 4.03 | 34.78 | 2.72 | 101.19 |
| 2053 | Change | 13.50 | 9.96 | 3.54 | -2.69 | 7.27 | -6.23 | -68.95 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.86 | 1.28 | 4.00 | 34.86 | 2.72 | 100.47 |
| 2054 | Change | 13.51 | 9.98 | 3.54 | -2.85 | 7.13 | -6.39 | -73.00 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.18 | 30.94 | 1.24 | 3.98 | 34.92 | 2.73 | 99.79 |
| 2055 | Change | 13.52 | 10.00 | 3.53 | -3.01 | 6.98 | -6.54 | -77.05 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.32 | 31.02 | 1.30 | 3.95 | 34.98 | 2.65 | 99.05 |
| 2056 | Change | 13.61 | 10.02 | 3.59 | -3.18 | 6.84 | -6.77 | -81.20 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$556.7B** (positive here means a margin). The whole federal budget has the **$1,977.4B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `581f603672ff6ec546d61d9939e582da65f0385054988ec732500ddc1b79b35f`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
