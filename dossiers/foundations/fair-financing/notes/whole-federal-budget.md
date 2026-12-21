# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.03 trillion (3.74% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.87 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 112.3% of GDP in FY2040 and 100.9% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 118.3% and 117.2%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,559.8 | 6,881.7 |
| Primary spending | 10,806.3 | 16,219.8 | 5,413.5 |
| Primary balance (+ surplus) | -1,128.2 | 340.0 | 1,468.2 |
| Net interest | 2,772.2 | 2,366.9 | -405.4 |
| Total spending | 13,578.6 | 18,586.7 | 5,008.2 |
| Deficit (+ borrowing) | 3,900.5 | 2,026.9 | -1,873.6 |
| Public debt | 71,902.5 | 60,815.1 | -11,087.4 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,366.9B net interest − ($340.0B primary balance) = $2,026.9B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -528.3 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -405.4 |
| Equals the plan’s overall deficit | 2,026.9 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 107.0 | -181.3 | 1.6 | 2,212.1 |
| 2031 | 2,375.4 | 31.9 | -772.6 | -14.1 | 1,620.7 |
| 2032 | 2,535.1 | 61.3 | -721.5 | -41.8 | 1,833.0 |
| 2033 | 2,882.7 | -41.6 | -690.3 | -70.5 | 2,080.3 |
| 2034 | 2,927.2 | -144.6 | -773.2 | -105.8 | 1,903.6 |
| 2035 | 2,894.9 | -149.5 | -679.1 | -144.6 | 1,921.7 |
| 2036 | 3,238.9 | 141.5 | -768.6 | -179.7 | 2,432.0 |
| 2037 | 3,380.2 | -219.7 | -801.6 | -225.2 | 2,133.6 |
| 2038 | 3,558.3 | -255.1 | -838.1 | -277.9 | 2,187.2 |
| 2039 | 3,729.9 | -317.7 | -886.0 | -336.4 | 2,189.8 |
| 2040 | 3,900.5 | -528.3 | -939.9 | -405.4 | 2,026.9 |
| 2041 | 4,102.4 | -588.2 | -987.6 | -485.5 | 2,041.1 |
| 2042 | 4,353.0 | -651.8 | -1,036.5 | -575.1 | 2,089.5 |
| 2043 | 4,580.3 | -719.4 | -1,150.5 | -674.3 | 2,036.1 |
| 2044 | 4,834.5 | -778.5 | -1,201.5 | -782.9 | 2,071.7 |
| 2045 | 5,090.3 | -841.9 | -1,273.0 | -901.1 | 2,074.2 |
| 2046 | 5,357.8 | -909.2 | -1,334.8 | -1,031.3 | 2,082.5 |
| 2047 | 5,651.7 | -976.5 | -1,458.7 | -1,172.6 | 2,043.9 |
| 2048 | 5,950.8 | -1,039.6 | -1,504.4 | -1,325.4 | 2,081.4 |
| 2049 | 6,278.2 | -1,104.3 | -1,561.9 | -1,488.7 | 2,123.2 |
| 2050 | 6,602.8 | -1,153.5 | -1,604.8 | -1,664.1 | 2,180.3 |
| 2051 | 6,967.2 | -1,194.0 | -1,649.8 | -1,851.6 | 2,271.8 |
| 2052 | 7,359.8 | -1,237.7 | -1,695.0 | -2,051.3 | 2,375.9 |
| 2053 | 7,719.2 | -1,284.5 | -1,739.6 | -2,261.4 | 2,433.7 |
| 2054 | 8,135.4 | -1,335.5 | -1,789.1 | -2,484.4 | 2,526.4 |
| 2055 | 8,573.0 | -1,383.6 | -1,842.1 | -2,721.7 | 2,625.7 |
| 2056 | 9,015.5 | -1,440.9 | -1,955.4 | -2,976.8 | 2,642.3 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 112.3% of GDP in FY2040 and 100.9% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 118.3% of GDP in FY2040 and 117.2% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.7% of GDP in FY2040 and 116.3% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.5 | -354.2 | 116.4 | 116.4 | 116.4 | 109.8 | 6.23 | 109.8 |
| 2031 | 109.5 | 176.5 | 107.4 | 400.3 | 404.7 | 110.6 | 4.92 | 110.6 |
| 2035 | 111.1 | 252.5 | -82.8 | 1,288.9 | 1,418.7 | 114.3 | 4.75 | 114.0 |
| 2040 | 112.3 | 311.8 | -0.0 | 2,692.1 | 3,242.6 | 118.3 | 4.53 | 117.7 |
| 2045 | 109.3 | 432.8 | -0.6 | 4,589.3 | 6,002.0 | 118.5 | 4.19 | 118.0 |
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
| 2029 | Booked plan | 6,461.8 | 7,293.9 | -832.1 | 1,345.8 | 8,639.8 | 2,178.0 | 38,743.4 |
| 2029 | Change | 200.9 | 278.9 | -78.0 | 1.5 | 280.4 | 79.5 | 79.5 |
| 2030 | Current law | 6,533.8 | 7,363.8 | -830.0 | 1,454.8 | 8,818.6 | 2,284.8 | 40,924.9 |
| 2030 | Booked plan | 7,345.1 | 8,100.8 | -755.7 | 1,456.4 | 9,557.2 | 2,212.1 | 40,931.7 |
| 2030 | Change | 811.3 | 737.0 | 74.3 | 1.6 | 738.6 | -72.7 | 6.9 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,741.0 | 8,801.2 | -60.1 | 1,560.5 | 10,361.7 | 1,620.7 | 42,515.4 |
| 2031 | Change | 1,935.0 | 1,194.4 | 740.7 | -14.1 | 1,180.3 | -754.8 | -747.9 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,281.5 | 9,456.1 | -174.6 | 1,658.4 | 11,114.5 | 1,833.0 | 44,303.2 |
| 2032 | Change | 2,217.7 | 1,557.5 | 660.3 | -41.8 | 1,515.7 | -702.0 | -1,449.9 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,189.2 | 10,522.1 | -332.9 | 1,747.5 | 12,269.5 | 2,080.3 | 46,324.5 |
| 2033 | Change | 2,866.1 | 2,134.2 | 731.9 | -70.5 | 2,063.8 | -802.4 | -2,252.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,310.8 | 11,378.6 | -67.9 | 1,835.7 | 13,214.3 | 1,903.6 | 48,159.2 |
| 2034 | Change | 3,712.8 | 2,795.0 | 917.8 | -105.8 | 2,689.1 | -1,023.7 | -3,276.0 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,718.7 | 12,723.7 | -5.0 | 1,916.7 | 14,640.4 | 1,921.7 | 50,011.3 |
| 2035 | Change | 4,820.4 | 3,991.8 | 828.6 | -144.6 | 3,847.2 | -973.2 | -4,249.2 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,532.2 | 13,952.5 | -420.3 | 2,011.7 | 15,964.2 | 2,432.0 | 52,377.1 |
| 2036 | Change | 5,307.9 | 4,680.7 | 627.1 | -179.7 | 4,501.0 | -806.8 | -5,056.0 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,506.7 | 14,540.3 | -33.6 | 2,100.0 | 16,640.4 | 2,133.6 | 54,461.5 |
| 2037 | Change | 5,940.8 | 4,919.4 | 1,021.4 | -225.2 | 4,694.2 | -1,246.6 | -6,302.6 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,141.2 | 15,139.1 | 2.0 | 2,189.2 | 17,328.4 | 2,187.2 | 56,616.1 |
| 2038 | Change | 6,220.7 | 5,127.5 | 1,093.2 | -277.9 | 4,849.6 | -1,371.2 | -7,673.7 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,811.9 | 15,723.2 | 88.8 | 2,278.6 | 18,001.7 | 2,189.8 | 58,788.4 |
| 2039 | Change | 6,517.9 | 5,314.2 | 1,203.7 | -336.4 | 4,977.8 | -1,540.1 | -9,213.8 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,559.8 | 16,219.8 | 340.0 | 2,366.9 | 18,586.7 | 2,026.9 | 60,815.1 |
| 2040 | Change | 6,881.7 | 5,413.5 | 1,468.2 | -405.4 | 5,008.2 | -1,873.6 | -11,087.4 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,274.9 | 16,860.3 | 414.5 | 2,455.7 | 19,316.0 | 2,041.1 | 62,857.8 |
| 2041 | Change | 7,190.7 | 5,614.9 | 1,575.8 | -485.5 | 5,129.4 | -2,061.3 | -13,148.6 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,012.3 | 17,552.0 | 460.3 | 2,549.8 | 20,101.8 | 2,089.5 | 64,947.0 |
| 2042 | Change | 7,510.6 | 5,822.2 | 1,688.4 | -575.1 | 5,247.1 | -2,263.5 | -15,412.1 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,835.7 | 18,230.0 | 605.7 | 2,641.7 | 20,871.8 | 2,036.1 | 66,983.8 |
| 2043 | Change | 7,897.7 | 6,027.8 | 1,869.9 | -674.3 | 5,353.5 | -2,544.2 | -17,956.3 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,611.9 | 18,955.1 | 656.8 | 2,728.5 | 21,683.6 | 2,071.7 | 69,055.0 |
| 2044 | Change | 8,236.1 | 6,256.1 | 1,980.0 | -782.9 | 5,473.2 | -2,762.8 | -20,719.2 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,416.3 | 19,675.3 | 741.0 | 2,815.2 | 22,490.5 | 2,074.2 | 71,128.9 |
| 2045 | Change | 8,585.6 | 6,470.6 | 2,114.9 | -901.1 | 5,569.5 | -3,016.0 | -23,735.2 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,247.5 | 20,424.0 | 823.5 | 2,905.9 | 23,329.9 | 2,082.5 | 73,211.8 |
| 2046 | Change | 8,938.8 | 6,694.7 | 2,244.0 | -1,031.3 | 5,663.4 | -3,275.4 | -27,010.5 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,137.7 | 21,190.0 | 947.7 | 2,991.7 | 24,181.7 | 2,043.9 | 75,257.1 |
| 2047 | Change | 9,349.5 | 6,914.3 | 2,435.2 | -1,172.6 | 5,741.7 | -3,607.8 | -30,618.4 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,989.6 | 21,995.4 | 994.2 | 3,075.6 | 25,071.0 | 2,081.4 | 77,339.3 |
| 2048 | Change | 9,702.2 | 7,158.1 | 2,544.1 | -1,325.4 | 5,832.7 | -3,869.4 | -34,487.8 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,854.1 | 22,817.4 | 1,036.7 | 3,159.9 | 25,977.3 | 2,123.2 | 79,463.0 |
| 2049 | Change | 10,068.1 | 7,401.9 | 2,666.3 | -1,488.7 | 5,913.2 | -4,155.0 | -38,642.8 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,747.3 | 23,679.8 | 1,067.6 | 3,247.9 | 26,927.6 | 2,180.3 | 81,643.4 |
| 2050 | Change | 10,442.1 | 7,683.7 | 2,758.4 | -1,664.1 | 6,019.6 | -4,422.5 | -43,065.3 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,682.9 | 24,614.8 | 1,068.0 | 3,339.8 | 27,954.6 | 2,271.8 | 83,914.5 |
| 2051 | Change | 10,827.3 | 7,983.5 | 2,843.8 | -1,851.6 | 6,131.9 | -4,695.4 | -47,760.6 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,648.8 | 25,588.1 | 1,060.8 | 3,436.7 | 29,024.7 | 2,375.9 | 86,290.0 |
| 2052 | Change | 11,219.8 | 8,287.1 | 2,932.7 | -2,051.3 | 6,235.8 | -4,984.0 | -52,744.6 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,637.7 | 26,536.0 | 1,101.7 | 3,535.4 | 30,071.4 | 2,433.7 | 88,725.8 |
| 2053 | Change | 11,624.4 | 8,600.4 | 3,024.1 | -2,261.4 | 6,338.9 | -5,285.5 | -58,030.1 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,675.6 | 27,566.1 | 1,109.5 | 3,635.9 | 31,202.0 | 2,526.4 | 91,253.5 |
| 2054 | Change | 12,045.7 | 8,921.1 | 3,124.6 | -2,484.4 | 6,436.7 | -5,609.0 | -63,639.1 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,726.2 | 28,611.6 | 1,114.6 | 3,740.4 | 32,352.0 | 2,625.7 | 93,878.5 |
| 2055 | Change | 12,478.6 | 9,252.9 | 3,225.6 | -2,721.7 | 6,531.3 | -5,947.3 | -69,586.4 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,907.6 | 29,698.5 | 1,209.1 | 3,851.4 | 33,549.9 | 2,642.3 | 96,521.2 |
| 2056 | Change | 12,998.1 | 9,601.7 | 3,396.3 | -2,976.8 | 6,624.9 | -6,373.2 | -75,959.6 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.64 | 21.67 | -2.02 | 3.90 | 25.56 | 5.92 | 109.47 |
| 2030 | Change | 2.17 | 1.97 | 0.20 | 0.00 | 1.98 | -0.19 | 0.02 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.68 | -0.15 | 4.02 | 26.70 | 4.18 | 109.54 |
| 2031 | Change | 4.99 | 3.08 | 1.91 | -0.04 | 3.04 | -1.94 | -1.93 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.48 | -0.43 | 4.12 | 27.60 | 4.55 | 110.00 |
| 2032 | Change | 5.51 | 3.87 | 1.64 | -0.10 | 3.76 | -1.74 | -3.60 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.38 | 25.17 | -0.80 | 4.18 | 29.36 | 4.98 | 110.83 |
| 2033 | Change | 6.86 | 5.11 | 1.75 | -0.17 | 4.94 | -1.92 | -5.39 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.08 | 26.23 | -0.16 | 4.23 | 30.47 | 4.39 | 111.03 |
| 2034 | Change | 8.56 | 6.44 | 2.12 | -0.24 | 6.20 | -2.36 | -7.55 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.26 | 28.27 | -0.01 | 4.26 | 32.53 | 4.27 | 111.11 |
| 2035 | Change | 10.71 | 8.87 | 1.84 | -0.32 | 8.55 | -2.16 | -9.44 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.97 | 29.87 | -0.90 | 4.31 | 34.18 | 5.21 | 112.13 |
| 2036 | Change | 11.36 | 10.02 | 1.34 | -0.38 | 9.64 | -1.73 | -10.82 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.93 | 30.00 | -0.07 | 4.33 | 34.33 | 4.40 | 112.35 |
| 2037 | Change | 12.26 | 10.15 | 2.11 | -0.46 | 9.68 | -2.57 | -13.00 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.10 | 30.10 | 0.00 | 4.35 | 34.45 | 4.35 | 112.55 |
| 2038 | Change | 12.37 | 10.19 | 2.17 | -0.55 | 9.64 | -2.73 | -15.26 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.29 | 30.12 | 0.17 | 4.37 | 34.49 | 4.20 | 112.63 |
| 2039 | Change | 12.49 | 10.18 | 2.31 | -0.64 | 9.54 | -2.95 | -17.65 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.57 | 29.94 | 0.63 | 4.37 | 34.31 | 3.74 | 112.27 |
| 2040 | Change | 12.70 | 9.99 | 2.71 | -0.75 | 9.25 | -3.46 | -20.47 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.73 | 29.99 | 0.74 | 4.37 | 34.36 | 3.63 | 111.81 |
| 2041 | Change | 12.79 | 9.99 | 2.80 | -0.86 | 9.12 | -3.67 | -23.39 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.88 | 30.09 | 0.79 | 4.37 | 34.47 | 3.58 | 111.35 |
| 2042 | Change | 12.88 | 9.98 | 2.89 | -0.99 | 9.00 | -3.88 | -26.42 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.13 | 30.13 | 1.00 | 4.37 | 34.49 | 3.36 | 110.70 |
| 2043 | Change | 13.05 | 9.96 | 3.09 | -1.11 | 8.85 | -4.20 | -29.68 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.20 | 1.05 | 4.35 | 34.55 | 3.30 | 110.02 |
| 2044 | Change | 13.12 | 9.97 | 3.15 | -1.25 | 8.72 | -4.40 | -33.01 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.37 | 30.23 | 1.14 | 4.33 | 34.56 | 3.19 | 109.28 |
| 2045 | Change | 13.19 | 9.94 | 3.25 | -1.38 | 8.56 | -4.63 | -36.47 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.28 | 1.22 | 4.31 | 34.58 | 3.09 | 108.53 |
| 2046 | Change | 13.25 | 9.92 | 3.33 | -1.53 | 8.40 | -4.86 | -40.04 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.67 | 30.31 | 1.36 | 4.28 | 34.59 | 2.92 | 107.65 |
| 2047 | Change | 13.37 | 9.89 | 3.48 | -1.68 | 8.21 | -5.16 | -43.80 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.74 | 30.37 | 1.37 | 4.25 | 34.61 | 2.87 | 106.78 |
| 2048 | Change | 13.40 | 9.88 | 3.51 | -1.83 | 8.05 | -5.34 | -47.62 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.79 | 30.41 | 1.38 | 4.21 | 34.62 | 2.83 | 105.90 |
| 2049 | Change | 13.42 | 9.86 | 3.55 | -1.98 | 7.88 | -5.54 | -51.50 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.85 | 30.47 | 1.37 | 4.18 | 34.65 | 2.81 | 105.06 |
| 2050 | Change | 13.44 | 9.89 | 3.55 | -2.14 | 7.75 | -5.69 | -55.42 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.92 | 30.59 | 1.33 | 4.15 | 34.74 | 2.82 | 104.28 |
| 2051 | Change | 13.46 | 9.92 | 3.53 | -2.30 | 7.62 | -5.84 | -59.35 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.99 | 30.71 | 1.27 | 4.12 | 34.84 | 2.85 | 103.57 |
| 2052 | Change | 13.47 | 9.95 | 3.52 | -2.46 | 7.48 | -5.98 | -63.31 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.04 | 30.76 | 1.28 | 4.10 | 34.86 | 2.82 | 102.87 |
| 2053 | Change | 13.48 | 9.97 | 3.51 | -2.62 | 7.35 | -6.13 | -67.28 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.11 | 30.87 | 1.24 | 4.07 | 34.94 | 2.83 | 102.20 |
| 2054 | Change | 13.49 | 9.99 | 3.50 | -2.78 | 7.21 | -6.28 | -71.27 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.16 | 30.95 | 1.21 | 4.05 | 35.00 | 2.84 | 101.56 |
| 2055 | Change | 13.50 | 10.01 | 3.49 | -2.94 | 7.07 | -6.43 | -75.28 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.30 | 31.04 | 1.26 | 4.02 | 35.06 | 2.76 | 100.87 |
| 2056 | Change | 13.58 | 10.03 | 3.55 | -3.11 | 6.92 | -6.66 | -79.38 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$528.3B** (positive here means a margin). The whole federal budget has the **$2,026.9B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `f28c7a39b9436c35ec1d21c055f9f482e6c779ff2ddcb4b79934919b096e02c5`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
