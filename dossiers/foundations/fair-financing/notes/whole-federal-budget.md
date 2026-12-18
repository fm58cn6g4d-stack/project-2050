# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.02 trillion (3.73% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.88 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.9% of GDP in FY2040 and 100.7% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 117.9% and 117.1%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,545.8 | 6,867.7 |
| Primary spending | 10,806.3 | 16,208.8 | 5,402.5 |
| Primary balance (+ surplus) | -1,128.2 | 337.0 | 1,465.2 |
| Net interest | 2,772.2 | 2,359.7 | -412.5 |
| Total spending | 13,578.6 | 18,568.5 | 4,990.0 |
| Deficit (+ borrowing) | 3,900.5 | 2,022.7 | -1,877.7 |
| Public debt | 71,902.5 | 60,634.1 | -11,268.3 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,359.7B net interest − ($337.0B primary balance) = $2,022.7B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -525.3 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -412.5 |
| Equals the plan’s overall deficit | 2,022.7 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 94.9 | -181.3 | 1.4 | 2,199.7 |
| 2031 | 2,375.4 | 9.7 | -772.6 | -15.0 | 1,597.6 |
| 2032 | 2,535.1 | 39.2 | -721.5 | -43.6 | 1,809.2 |
| 2033 | 2,882.7 | -63.5 | -690.3 | -73.2 | 2,055.7 |
| 2034 | 2,927.2 | -165.9 | -773.2 | -109.5 | 1,878.5 |
| 2035 | 2,894.9 | -170.0 | -679.1 | -149.3 | 1,896.5 |
| 2036 | 3,238.9 | 121.6 | -768.6 | -185.4 | 2,406.5 |
| 2037 | 3,380.2 | -219.7 | -801.6 | -231.7 | 2,127.2 |
| 2038 | 3,558.3 | -254.1 | -838.1 | -284.7 | 2,181.5 |
| 2039 | 3,729.9 | -315.7 | -886.0 | -343.3 | 2,184.9 |
| 2040 | 3,900.5 | -525.3 | -939.9 | -412.5 | 2,022.7 |
| 2041 | 4,102.4 | -584.2 | -987.6 | -492.8 | 2,037.8 |
| 2042 | 4,353.0 | -646.9 | -1,036.5 | -582.6 | 2,087.0 |
| 2043 | 4,580.3 | -713.5 | -1,150.5 | -681.9 | 2,034.4 |
| 2044 | 4,834.5 | -771.7 | -1,201.5 | -790.5 | 2,070.9 |
| 2045 | 5,090.3 | -834.1 | -1,273.0 | -908.8 | 2,074.4 |
| 2046 | 5,357.8 | -900.5 | -1,334.8 | -1,039.0 | 2,083.5 |
| 2047 | 5,651.7 | -966.9 | -1,458.7 | -1,180.2 | 2,045.9 |
| 2048 | 5,950.8 | -1,029.2 | -1,504.4 | -1,332.9 | 2,084.3 |
| 2049 | 6,278.2 | -1,093.0 | -1,561.9 | -1,496.1 | 2,127.2 |
| 2050 | 6,602.8 | -1,141.3 | -1,604.8 | -1,671.3 | 2,185.4 |
| 2051 | 6,967.2 | -1,180.9 | -1,649.8 | -1,858.5 | 2,278.0 |
| 2052 | 7,359.8 | -1,223.6 | -1,695.0 | -2,058.0 | 2,383.2 |
| 2053 | 7,719.2 | -1,269.5 | -1,739.6 | -2,267.8 | 2,442.3 |
| 2054 | 8,135.4 | -1,319.6 | -1,789.1 | -2,490.4 | 2,536.3 |
| 2055 | 8,573.0 | -1,366.7 | -1,842.1 | -2,727.2 | 2,637.1 |
| 2056 | 9,015.5 | -1,423.1 | -1,955.4 | -2,981.9 | 2,655.1 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.9% of GDP in FY2040 and 100.7% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 117.9% of GDP in FY2040 and 117.1% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.4% of GDP in FY2040 and 116.2% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.19 | 109.7 |
| 2031 | 109.4 | 176.5 | 107.4 | 400.3 | 404.7 | 110.5 | 4.86 | 110.5 |
| 2035 | 110.8 | 252.5 | -82.8 | 1,288.9 | 1,418.6 | 114.0 | 4.70 | 113.7 |
| 2040 | 111.9 | 311.8 | -0.0 | 2,692.1 | 3,242.5 | 117.9 | 4.52 | 117.4 |
| 2045 | 109.0 | 432.8 | -0.6 | 4,589.3 | 6,001.9 | 118.2 | 4.19 | 117.7 |
| 2050 | 104.8 | 463.7 | 40.1 | 7,101.0 | 10,053.5 | 117.8 | 3.94 | 117.0 |
| 2056 | 100.7 | 367.3 | 44.9 | 9,633.7 | 15,614.8 | 117.1 | 3.83 | 116.2 |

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
| 2030 | Booked plan | 7,350.8 | 8,094.4 | -743.5 | 1,456.2 | 9,550.6 | 2,199.7 | 40,919.4 |
| 2030 | Change | 817.0 | 730.6 | 86.4 | 1.4 | 732.0 | -85.0 | -5.5 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,756.1 | 8,794.0 | -37.9 | 1,559.6 | 10,353.6 | 1,597.6 | 42,479.9 |
| 2031 | Change | 1,950.1 | 1,187.2 | 762.9 | -15.0 | 1,172.2 | -777.9 | -783.4 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,295.3 | 9,447.8 | -152.5 | 1,656.6 | 11,104.4 | 1,809.2 | 44,243.8 |
| 2032 | Change | 2,231.5 | 1,549.1 | 682.3 | -43.6 | 1,505.6 | -725.9 | -1,509.3 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,201.8 | 10,512.8 | -311.0 | 1,744.7 | 12,257.5 | 2,055.7 | 46,240.5 |
| 2033 | Change | 2,878.7 | 2,125.0 | 753.8 | -73.2 | 2,051.8 | -827.0 | -2,336.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,322.3 | 11,368.8 | -46.5 | 1,832.0 | 13,200.8 | 1,878.5 | 48,050.2 |
| 2034 | Change | 3,724.3 | 2,785.1 | 939.2 | -109.5 | 2,675.6 | -1,048.7 | -3,385.0 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,729.1 | 12,713.6 | 15.5 | 1,912.0 | 14,625.6 | 1,896.5 | 49,877.0 |
| 2035 | Change | 4,830.9 | 3,981.8 | 849.1 | -149.3 | 3,832.5 | -998.4 | -4,383.4 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,542.0 | 13,942.4 | -400.5 | 2,006.0 | 15,948.5 | 2,406.5 | 52,217.3 |
| 2036 | Change | 5,317.6 | 4,670.6 | 647.0 | -185.4 | 4,485.2 | -832.4 | -5,215.8 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,496.3 | 14,530.0 | -33.7 | 2,093.6 | 16,623.6 | 2,127.2 | 54,295.3 |
| 2037 | Change | 5,930.4 | 4,909.1 | 1,021.3 | -231.7 | 4,677.4 | -1,253.0 | -6,468.8 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,129.6 | 15,128.6 | 1.0 | 2,182.5 | 17,311.1 | 2,181.5 | 56,444.2 |
| 2038 | Change | 6,209.1 | 5,117.0 | 1,092.2 | -284.7 | 4,832.3 | -1,376.8 | -7,845.6 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,799.1 | 15,712.3 | 86.7 | 2,271.6 | 17,984.0 | 2,184.9 | 58,611.6 |
| 2039 | Change | 6,505.1 | 5,303.4 | 1,201.7 | -343.3 | 4,960.1 | -1,545.0 | -9,390.6 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,545.8 | 16,208.8 | 337.0 | 2,359.7 | 18,568.5 | 2,022.7 | 60,634.1 |
| 2040 | Change | 6,867.7 | 5,402.5 | 1,465.2 | -412.5 | 4,990.0 | -1,877.7 | -11,268.3 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,259.6 | 16,849.0 | 410.5 | 2,448.3 | 19,297.4 | 2,037.8 | 62,673.5 |
| 2041 | Change | 7,175.4 | 5,603.6 | 1,571.8 | -492.8 | 5,110.8 | -2,064.6 | -13,332.9 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,995.7 | 17,540.4 | 455.3 | 2,542.3 | 20,082.7 | 2,087.0 | 64,760.3 |
| 2042 | Change | 7,494.0 | 5,810.7 | 1,683.4 | -582.6 | 5,228.1 | -2,266.0 | -15,598.9 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,817.9 | 18,218.2 | 599.7 | 2,634.2 | 20,852.3 | 2,034.4 | 66,795.4 |
| 2043 | Change | 7,879.9 | 6,016.0 | 1,864.0 | -681.9 | 5,334.1 | -2,545.9 | -18,144.7 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,592.9 | 18,943.0 | 649.9 | 2,720.8 | 21,663.8 | 2,070.9 | 68,865.8 |
| 2044 | Change | 8,217.1 | 6,244.0 | 1,973.1 | -790.5 | 5,453.5 | -2,763.6 | -20,908.3 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,396.1 | 19,662.9 | 733.2 | 2,807.5 | 22,470.5 | 2,074.4 | 70,939.9 |
| 2045 | Change | 8,565.4 | 6,458.3 | 2,107.1 | -908.8 | 5,549.5 | -3,015.9 | -23,924.3 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,226.1 | 20,411.3 | 814.8 | 2,898.3 | 23,309.6 | 2,083.5 | 73,023.7 |
| 2046 | Change | 8,917.4 | 6,682.1 | 2,235.3 | -1,039.0 | 5,643.1 | -3,274.3 | -27,198.6 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,115.2 | 21,177.1 | 938.2 | 2,984.1 | 24,161.1 | 2,045.9 | 75,071.0 |
| 2047 | Change | 9,327.0 | 6,901.4 | 2,425.6 | -1,180.2 | 5,721.1 | -3,605.8 | -30,804.5 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,965.9 | 21,982.1 | 983.8 | 3,068.1 | 25,050.2 | 2,084.3 | 77,156.2 |
| 2048 | Change | 9,678.5 | 7,144.8 | 2,533.6 | -1,332.9 | 5,812.0 | -3,866.5 | -34,671.0 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,829.2 | 22,803.8 | 1,025.3 | 3,152.5 | 25,956.4 | 2,127.2 | 79,283.8 |
| 2049 | Change | 10,043.2 | 7,388.3 | 2,654.9 | -1,496.1 | 5,892.2 | -4,151.0 | -38,821.9 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,721.2 | 23,665.9 | 1,055.3 | 3,240.7 | 26,906.6 | 2,185.4 | 81,469.3 |
| 2050 | Change | 10,416.0 | 7,669.9 | 2,746.1 | -1,671.3 | 5,998.6 | -4,417.4 | -43,239.4 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,655.5 | 24,600.6 | 1,054.9 | 3,332.8 | 27,933.5 | 2,278.0 | 83,746.6 |
| 2051 | Change | 10,800.0 | 7,969.3 | 2,830.7 | -1,858.5 | 6,110.8 | -4,689.2 | -47,928.6 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,620.3 | 25,573.5 | 1,046.7 | 3,430.0 | 29,003.5 | 2,383.2 | 86,129.4 |
| 2052 | Change | 11,191.2 | 8,272.6 | 2,918.6 | -2,058.0 | 6,214.6 | -4,976.6 | -52,905.2 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,607.8 | 26,521.2 | 1,086.7 | 3,529.0 | 30,050.2 | 2,442.3 | 88,573.8 |
| 2053 | Change | 11,594.6 | 8,585.5 | 3,009.1 | -2,267.8 | 6,317.7 | -5,276.9 | -58,182.1 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,644.5 | 27,550.9 | 1,093.5 | 3,629.9 | 31,180.8 | 2,536.3 | 91,111.5 |
| 2054 | Change | 12,014.6 | 8,905.9 | 3,108.7 | -2,490.4 | 6,415.5 | -5,599.1 | -63,781.1 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,693.8 | 28,596.0 | 1,097.7 | 3,734.8 | 32,330.8 | 2,637.1 | 93,747.8 |
| 2055 | Change | 12,446.1 | 9,237.4 | 3,208.8 | -2,727.2 | 6,510.2 | -5,936.0 | -69,717.1 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,873.8 | 29,682.6 | 1,191.2 | 3,846.3 | 33,528.9 | 2,655.1 | 96,403.3 |
| 2056 | Change | 12,964.3 | 9,585.8 | 3,378.4 | -2,981.9 | 6,603.9 | -6,360.4 | -76,077.5 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.66 | 21.65 | -1.99 | 3.89 | 25.54 | 5.88 | 109.44 |
| 2030 | Change | 2.19 | 1.95 | 0.23 | 0.00 | 1.96 | -0.23 | -0.01 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.56 | 22.66 | -0.10 | 4.02 | 26.68 | 4.12 | 109.45 |
| 2031 | Change | 5.02 | 3.06 | 1.97 | -0.04 | 3.02 | -2.00 | -2.02 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.08 | 23.46 | -0.38 | 4.11 | 27.57 | 4.49 | 109.85 |
| 2032 | Change | 5.54 | 3.85 | 1.69 | -0.11 | 3.74 | -1.80 | -3.75 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.41 | 25.15 | -0.74 | 4.17 | 29.33 | 4.92 | 110.63 |
| 2033 | Change | 6.89 | 5.08 | 1.80 | -0.18 | 4.91 | -1.98 | -5.59 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.10 | 26.21 | -0.11 | 4.22 | 30.44 | 4.33 | 110.78 |
| 2034 | Change | 8.59 | 6.42 | 2.17 | -0.25 | 6.17 | -2.42 | -7.80 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.28 | 28.25 | 0.03 | 4.25 | 32.49 | 4.21 | 110.81 |
| 2035 | Change | 10.73 | 8.85 | 1.89 | -0.33 | 8.51 | -2.22 | -9.74 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.99 | 29.85 | -0.86 | 4.29 | 34.14 | 5.15 | 111.79 |
| 2036 | Change | 11.38 | 10.00 | 1.39 | -0.40 | 9.60 | -1.78 | -11.17 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.91 | 29.98 | -0.07 | 4.32 | 34.29 | 4.39 | 112.01 |
| 2037 | Change | 12.23 | 10.13 | 2.11 | -0.48 | 9.65 | -2.58 | -13.35 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.08 | 30.08 | 0.00 | 4.34 | 34.41 | 4.34 | 112.21 |
| 2038 | Change | 12.34 | 10.17 | 2.17 | -0.57 | 9.61 | -2.74 | -15.60 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.27 | 30.10 | 0.17 | 4.35 | 34.45 | 4.19 | 112.29 |
| 2039 | Change | 12.46 | 10.16 | 2.30 | -0.66 | 9.50 | -2.96 | -17.99 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.55 | 29.92 | 0.62 | 4.36 | 34.28 | 3.73 | 111.94 |
| 2040 | Change | 12.68 | 9.97 | 2.70 | -0.76 | 9.21 | -3.47 | -20.80 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.70 | 29.97 | 0.73 | 4.36 | 34.33 | 3.62 | 111.49 |
| 2041 | Change | 12.76 | 9.97 | 2.80 | -0.88 | 9.09 | -3.67 | -23.72 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.85 | 30.07 | 0.78 | 4.36 | 34.43 | 3.58 | 111.03 |
| 2042 | Change | 12.85 | 9.96 | 2.89 | -1.00 | 8.96 | -3.89 | -26.74 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.10 | 30.11 | 0.99 | 4.35 | 34.46 | 3.36 | 110.39 |
| 2043 | Change | 13.02 | 9.94 | 3.08 | -1.13 | 8.82 | -4.21 | -29.99 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.22 | 30.18 | 1.04 | 4.33 | 34.51 | 3.30 | 109.72 |
| 2044 | Change | 13.09 | 9.95 | 3.14 | -1.26 | 8.69 | -4.40 | -33.31 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.34 | 30.21 | 1.13 | 4.31 | 34.52 | 3.19 | 108.99 |
| 2045 | Change | 13.16 | 9.92 | 3.24 | -1.40 | 8.53 | -4.63 | -36.76 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.47 | 30.26 | 1.21 | 4.30 | 34.55 | 3.09 | 108.25 |
| 2046 | Change | 13.22 | 9.91 | 3.31 | -1.54 | 8.37 | -4.85 | -40.32 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.64 | 30.29 | 1.34 | 4.27 | 34.56 | 2.93 | 107.39 |
| 2047 | Change | 13.34 | 9.87 | 3.47 | -1.69 | 8.18 | -5.16 | -44.06 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.71 | 30.35 | 1.36 | 4.24 | 34.59 | 2.88 | 106.53 |
| 2048 | Change | 13.36 | 9.86 | 3.50 | -1.84 | 8.02 | -5.34 | -47.87 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.76 | 30.39 | 1.37 | 4.20 | 34.59 | 2.83 | 105.67 |
| 2049 | Change | 13.39 | 9.85 | 3.54 | -1.99 | 7.85 | -5.53 | -51.74 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.81 | 30.45 | 1.36 | 4.17 | 34.62 | 2.81 | 104.84 |
| 2050 | Change | 13.40 | 9.87 | 3.53 | -2.15 | 7.72 | -5.68 | -55.64 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.88 | 30.57 | 1.31 | 4.14 | 34.71 | 2.83 | 104.07 |
| 2051 | Change | 13.42 | 9.90 | 3.52 | -2.31 | 7.59 | -5.83 | -59.56 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.95 | 30.70 | 1.26 | 4.12 | 34.81 | 2.86 | 103.38 |
| 2052 | Change | 13.43 | 9.93 | 3.50 | -2.47 | 7.46 | -5.97 | -63.50 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.01 | 30.75 | 1.26 | 4.09 | 34.84 | 2.83 | 102.69 |
| 2053 | Change | 13.44 | 9.95 | 3.49 | -2.63 | 7.32 | -6.12 | -67.45 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.08 | 30.85 | 1.22 | 4.07 | 34.92 | 2.84 | 102.04 |
| 2054 | Change | 13.46 | 9.97 | 3.48 | -2.79 | 7.18 | -6.27 | -71.43 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.12 | 30.94 | 1.19 | 4.04 | 34.98 | 2.85 | 101.42 |
| 2055 | Change | 13.46 | 9.99 | 3.47 | -2.95 | 7.04 | -6.42 | -75.42 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.26 | 31.02 | 1.24 | 4.02 | 35.04 | 2.77 | 100.75 |
| 2056 | Change | 13.55 | 10.02 | 3.53 | -3.12 | 6.90 | -6.65 | -79.50 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$525.3B** (positive here means a margin). The whole federal budget has the **$2,022.7B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `1e6ae520e970f6fc881fef369e726fc671a928abe471f29ae8e7d20a0823e69b`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
