# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.03 trillion (3.74% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.87 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 112.3% of GDP in FY2040 and 100.9% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 118.3% and 117.3%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,559.8 | 6,881.7 |
| Primary spending | 10,806.3 | 16,219.9 | 5,413.6 |
| Primary balance (+ surplus) | -1,128.2 | 340.0 | 1,468.2 |
| Net interest | 2,772.2 | 2,368.3 | -404.0 |
| Total spending | 13,578.6 | 18,588.1 | 5,009.6 |
| Deficit (+ borrowing) | 3,900.5 | 2,028.3 | -1,872.2 |
| Public debt | 71,902.5 | 60,850.6 | -11,051.9 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,368.3B net interest − ($340.0B primary balance) = $2,028.3B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -528.3 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -404.0 |
| Equals the plan’s overall deficit | 2,028.3 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.5 | 0.0 | 1.5 | 2,178.5 |
| 2030 | 2,284.8 | 125.3 | -181.3 | 2.0 | 2,230.8 |
| 2031 | 2,375.4 | 32.8 | -772.6 | -13.3 | 1,622.3 |
| 2032 | 2,535.1 | 62.1 | -721.5 | -41.0 | 1,834.7 |
| 2033 | 2,882.7 | -40.8 | -690.3 | -69.6 | 2,082.0 |
| 2034 | 2,927.2 | -143.8 | -773.2 | -104.9 | 1,905.3 |
| 2035 | 2,894.9 | -148.7 | -679.1 | -143.6 | 1,923.5 |
| 2036 | 3,238.9 | 142.3 | -768.6 | -178.6 | 2,433.9 |
| 2037 | 3,380.2 | -219.0 | -801.6 | -224.0 | 2,135.6 |
| 2038 | 3,558.3 | -255.1 | -838.1 | -276.7 | 2,188.5 |
| 2039 | 3,729.9 | -317.7 | -886.0 | -335.1 | 2,191.2 |
| 2040 | 3,900.5 | -528.3 | -939.9 | -404.0 | 2,028.3 |
| 2041 | 4,102.4 | -588.2 | -987.6 | -484.0 | 2,042.6 |
| 2042 | 4,353.0 | -651.8 | -1,036.5 | -573.6 | 2,091.0 |
| 2043 | 4,580.3 | -719.4 | -1,150.5 | -672.7 | 2,037.7 |
| 2044 | 4,834.5 | -778.5 | -1,201.5 | -781.2 | 2,073.4 |
| 2045 | 5,090.3 | -841.9 | -1,273.0 | -899.4 | 2,076.0 |
| 2046 | 5,357.8 | -909.2 | -1,334.8 | -1,029.5 | 2,084.3 |
| 2047 | 5,651.7 | -976.5 | -1,458.7 | -1,170.7 | 2,045.9 |
| 2048 | 5,950.8 | -1,039.6 | -1,504.4 | -1,323.4 | 2,083.4 |
| 2049 | 6,278.2 | -1,104.3 | -1,561.9 | -1,486.7 | 2,125.3 |
| 2050 | 6,602.8 | -1,153.5 | -1,604.8 | -1,662.0 | 2,182.5 |
| 2051 | 6,967.2 | -1,194.0 | -1,649.8 | -1,849.3 | 2,274.0 |
| 2052 | 7,359.8 | -1,237.6 | -1,695.0 | -2,049.0 | 2,378.2 |
| 2053 | 7,719.2 | -1,284.4 | -1,739.6 | -2,259.0 | 2,436.2 |
| 2054 | 8,135.4 | -1,335.5 | -1,789.1 | -2,481.9 | 2,528.9 |
| 2055 | 8,573.0 | -1,383.5 | -1,842.1 | -2,719.0 | 2,628.4 |
| 2056 | 9,015.5 | -1,440.9 | -1,955.4 | -2,974.1 | 2,645.1 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 112.3% of GDP in FY2040 and 100.9% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 118.3% of GDP in FY2040 and 117.3% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.8% of GDP in FY2040 and 116.4% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.5 | -354.2 | 116.4 | 116.4 | 116.4 | 109.8 | 6.28 | 109.8 |
| 2031 | 109.6 | 176.5 | 107.4 | 400.3 | 404.7 | 110.6 | 4.92 | 110.6 |
| 2035 | 111.2 | 252.5 | -82.8 | 1,288.9 | 1,418.7 | 114.3 | 4.76 | 114.0 |
| 2040 | 112.3 | 311.8 | -0.0 | 2,692.1 | 3,242.6 | 118.3 | 4.53 | 117.8 |
| 2045 | 109.4 | 432.8 | -0.6 | 4,589.3 | 6,002.0 | 118.6 | 4.19 | 118.0 |
| 2050 | 105.1 | 463.7 | 40.1 | 7,101.0 | 10,053.5 | 118.1 | 3.94 | 117.2 |
| 2056 | 100.9 | 367.3 | 44.9 | 9,633.7 | 15,614.7 | 117.3 | 3.82 | 116.4 |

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
| 2030 | Booked plan | 7,345.1 | 8,119.1 | -774.0 | 1,456.8 | 9,575.9 | 2,230.8 | 40,950.9 |
| 2030 | Change | 811.3 | 755.3 | 56.0 | 2.0 | 757.3 | -54.0 | 26.0 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,741.0 | 8,802.0 | -61.0 | 1,561.3 | 10,363.3 | 1,622.3 | 42,536.2 |
| 2031 | Change | 1,935.0 | 1,195.2 | 739.8 | -13.3 | 1,181.9 | -753.1 | -727.1 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,281.5 | 9,456.9 | -175.4 | 1,659.3 | 11,116.2 | 1,834.7 | 44,325.6 |
| 2032 | Change | 2,217.7 | 1,558.3 | 659.4 | -41.0 | 1,517.3 | -700.4 | -1,427.5 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,189.2 | 10,522.9 | -333.6 | 1,748.3 | 12,271.2 | 2,082.0 | 46,348.6 |
| 2033 | Change | 2,866.1 | 2,135.0 | 731.1 | -69.6 | 2,065.4 | -800.7 | -2,228.2 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,310.8 | 11,379.4 | -68.7 | 1,836.7 | 13,216.1 | 1,905.3 | 48,185.0 |
| 2034 | Change | 3,712.8 | 2,795.7 | 917.0 | -104.9 | 2,690.8 | -1,021.9 | -3,250.1 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,718.7 | 12,724.4 | -5.8 | 1,917.7 | 14,642.1 | 1,923.5 | 50,038.9 |
| 2035 | Change | 4,820.4 | 3,992.6 | 827.8 | -143.6 | 3,849.0 | -971.4 | -4,221.5 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,532.2 | 13,953.3 | -421.1 | 2,012.8 | 15,966.1 | 2,433.9 | 52,406.5 |
| 2036 | Change | 5,307.9 | 4,681.5 | 626.4 | -178.6 | 4,502.9 | -805.0 | -5,026.5 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,506.7 | 14,541.1 | -34.3 | 2,101.2 | 16,642.3 | 2,135.6 | 54,492.9 |
| 2037 | Change | 5,940.8 | 4,920.1 | 1,020.6 | -224.0 | 4,696.1 | -1,244.6 | -6,271.2 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,141.2 | 15,139.2 | 2.0 | 2,190.5 | 17,329.7 | 2,188.5 | 56,648.8 |
| 2038 | Change | 6,220.7 | 5,127.6 | 1,093.2 | -276.7 | 4,850.9 | -1,369.8 | -7,641.0 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,811.9 | 15,723.2 | 88.7 | 2,279.9 | 18,003.1 | 2,191.2 | 58,822.5 |
| 2039 | Change | 6,517.9 | 5,314.3 | 1,203.7 | -335.1 | 4,979.2 | -1,538.7 | -9,179.7 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,559.8 | 16,219.9 | 340.0 | 2,368.3 | 18,588.1 | 2,028.3 | 60,850.6 |
| 2040 | Change | 6,881.7 | 5,413.6 | 1,468.2 | -404.0 | 5,009.6 | -1,872.2 | -11,051.9 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,274.9 | 16,860.4 | 414.5 | 2,457.1 | 19,317.5 | 2,042.6 | 62,894.8 |
| 2041 | Change | 7,190.7 | 5,614.9 | 1,575.8 | -484.0 | 5,130.9 | -2,059.8 | -13,111.7 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,012.3 | 17,552.0 | 460.3 | 2,551.3 | 20,103.3 | 2,091.0 | 64,985.5 |
| 2042 | Change | 7,510.6 | 5,822.2 | 1,688.3 | -573.6 | 5,248.7 | -2,261.9 | -15,373.6 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,835.7 | 18,230.1 | 605.6 | 2,643.3 | 20,873.4 | 2,037.7 | 67,023.9 |
| 2043 | Change | 7,897.7 | 6,027.8 | 1,869.9 | -672.7 | 5,355.1 | -2,542.6 | -17,916.2 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,611.9 | 18,955.1 | 656.7 | 2,730.1 | 21,685.2 | 2,073.4 | 69,096.8 |
| 2044 | Change | 8,236.1 | 6,256.1 | 1,980.0 | -781.2 | 5,474.9 | -2,761.2 | -20,677.3 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,416.3 | 19,675.3 | 740.9 | 2,816.9 | 22,492.3 | 2,076.0 | 71,172.5 |
| 2045 | Change | 8,585.6 | 6,470.7 | 2,114.9 | -899.4 | 5,571.3 | -3,014.3 | -23,691.6 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,247.5 | 20,424.0 | 823.5 | 2,907.8 | 23,331.8 | 2,084.3 | 73,257.2 |
| 2046 | Change | 8,938.8 | 6,694.8 | 2,244.0 | -1,029.5 | 5,665.3 | -3,273.5 | -26,965.1 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,137.7 | 21,190.0 | 947.7 | 2,993.6 | 24,183.6 | 2,045.9 | 75,304.4 |
| 2047 | Change | 9,349.5 | 6,914.3 | 2,435.2 | -1,170.7 | 5,743.6 | -3,605.9 | -30,571.0 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,989.6 | 21,995.4 | 994.2 | 3,077.6 | 25,073.0 | 2,083.4 | 77,388.7 |
| 2048 | Change | 9,702.2 | 7,158.1 | 2,544.0 | -1,323.4 | 5,834.7 | -3,867.4 | -34,438.5 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,854.1 | 22,817.4 | 1,036.7 | 3,161.9 | 25,979.4 | 2,125.3 | 79,514.4 |
| 2049 | Change | 10,068.1 | 7,401.9 | 2,666.2 | -1,486.7 | 5,915.2 | -4,152.9 | -38,591.3 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,747.3 | 23,679.8 | 1,067.5 | 3,250.0 | 26,929.8 | 2,182.5 | 81,697.0 |
| 2050 | Change | 10,442.1 | 7,683.8 | 2,758.3 | -1,662.0 | 6,021.8 | -4,420.3 | -43,011.7 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,682.9 | 24,614.9 | 1,068.0 | 3,342.0 | 27,956.9 | 2,274.0 | 83,970.4 |
| 2051 | Change | 10,827.3 | 7,983.5 | 2,843.8 | -1,849.3 | 6,134.2 | -4,693.1 | -47,704.8 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,648.8 | 25,588.1 | 1,060.8 | 3,439.0 | 29,027.1 | 2,378.2 | 86,348.2 |
| 2052 | Change | 11,219.8 | 8,287.1 | 2,932.6 | -2,049.0 | 6,238.1 | -4,981.6 | -52,686.4 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,637.7 | 26,536.1 | 1,101.6 | 3,537.8 | 30,073.9 | 2,436.2 | 88,786.5 |
| 2053 | Change | 11,624.4 | 8,600.4 | 3,024.0 | -2,259.0 | 6,341.4 | -5,283.0 | -57,969.4 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,675.6 | 27,566.2 | 1,109.4 | 3,638.4 | 31,204.6 | 2,528.9 | 91,316.7 |
| 2054 | Change | 12,045.7 | 8,921.1 | 3,124.6 | -2,481.9 | 6,439.2 | -5,606.4 | -63,575.8 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,726.2 | 28,611.6 | 1,114.6 | 3,743.0 | 32,354.6 | 2,628.4 | 93,944.4 |
| 2055 | Change | 12,478.6 | 9,253.0 | 3,225.6 | -2,719.0 | 6,533.9 | -5,944.6 | -69,520.5 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,907.6 | 29,698.6 | 1,209.0 | 3,854.1 | 33,552.7 | 2,645.1 | 96,590.0 |
| 2056 | Change | 12,998.1 | 9,601.8 | 3,396.3 | -2,974.1 | 6,627.7 | -6,370.4 | -75,890.8 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.78 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.64 | 21.71 | -2.07 | 3.90 | 25.61 | 5.97 | 109.52 |
| 2030 | Change | 2.17 | 2.02 | 0.15 | 0.01 | 2.03 | -0.14 | 0.07 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.68 | -0.16 | 4.02 | 26.70 | 4.18 | 109.59 |
| 2031 | Change | 4.99 | 3.08 | 1.91 | -0.03 | 3.05 | -1.94 | -1.87 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.48 | -0.44 | 4.12 | 27.60 | 4.56 | 110.05 |
| 2032 | Change | 5.51 | 3.87 | 1.64 | -0.10 | 3.77 | -1.74 | -3.54 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.38 | 25.18 | -0.80 | 4.18 | 29.36 | 4.98 | 110.89 |
| 2033 | Change | 6.86 | 5.11 | 1.75 | -0.17 | 4.94 | -1.92 | -5.33 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.08 | 26.24 | -0.16 | 4.23 | 30.47 | 4.39 | 111.09 |
| 2034 | Change | 8.56 | 6.45 | 2.11 | -0.24 | 6.20 | -2.36 | -7.49 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.26 | 28.27 | -0.01 | 4.26 | 32.53 | 4.27 | 111.17 |
| 2035 | Change | 10.71 | 8.87 | 1.84 | -0.32 | 8.55 | -2.16 | -9.38 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.97 | 29.87 | -0.90 | 4.31 | 34.18 | 5.21 | 112.19 |
| 2036 | Change | 11.36 | 10.02 | 1.34 | -0.38 | 9.64 | -1.72 | -10.76 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.93 | 30.00 | -0.07 | 4.33 | 34.33 | 4.41 | 112.42 |
| 2037 | Change | 12.26 | 10.15 | 2.11 | -0.46 | 9.69 | -2.57 | -12.94 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.10 | 30.10 | 0.00 | 4.35 | 34.45 | 4.35 | 112.62 |
| 2038 | Change | 12.37 | 10.19 | 2.17 | -0.55 | 9.64 | -2.72 | -15.19 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.29 | 30.12 | 0.17 | 4.37 | 34.49 | 4.20 | 112.70 |
| 2039 | Change | 12.49 | 10.18 | 2.31 | -0.64 | 9.54 | -2.95 | -17.59 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.57 | 29.94 | 0.63 | 4.37 | 34.32 | 3.74 | 112.34 |
| 2040 | Change | 12.70 | 9.99 | 2.71 | -0.75 | 9.25 | -3.46 | -20.40 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.73 | 29.99 | 0.74 | 4.37 | 34.36 | 3.63 | 111.88 |
| 2041 | Change | 12.79 | 9.99 | 2.80 | -0.86 | 9.13 | -3.66 | -23.32 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.88 | 30.09 | 0.79 | 4.37 | 34.47 | 3.59 | 111.42 |
| 2042 | Change | 12.88 | 9.98 | 2.89 | -0.98 | 9.00 | -3.88 | -26.36 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.13 | 30.13 | 1.00 | 4.37 | 34.50 | 3.37 | 110.77 |
| 2043 | Change | 13.05 | 9.96 | 3.09 | -1.11 | 8.85 | -4.20 | -29.61 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.20 | 1.05 | 4.35 | 34.55 | 3.30 | 110.08 |
| 2044 | Change | 13.12 | 9.97 | 3.15 | -1.24 | 8.72 | -4.40 | -32.94 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.37 | 30.23 | 1.14 | 4.33 | 34.56 | 3.19 | 109.35 |
| 2045 | Change | 13.19 | 9.94 | 3.25 | -1.38 | 8.56 | -4.63 | -36.40 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.28 | 1.22 | 4.31 | 34.59 | 3.09 | 108.60 |
| 2046 | Change | 13.25 | 9.92 | 3.33 | -1.53 | 8.40 | -4.85 | -39.97 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.67 | 30.31 | 1.36 | 4.28 | 34.59 | 2.93 | 107.72 |
| 2047 | Change | 13.37 | 9.89 | 3.48 | -1.67 | 8.22 | -5.16 | -43.73 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.74 | 30.37 | 1.37 | 4.25 | 34.62 | 2.88 | 106.85 |
| 2048 | Change | 13.40 | 9.88 | 3.51 | -1.83 | 8.06 | -5.34 | -47.55 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.79 | 30.41 | 1.38 | 4.21 | 34.62 | 2.83 | 105.97 |
| 2049 | Change | 13.42 | 9.86 | 3.55 | -1.98 | 7.88 | -5.53 | -51.43 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.85 | 30.47 | 1.37 | 4.18 | 34.65 | 2.81 | 105.13 |
| 2050 | Change | 13.44 | 9.89 | 3.55 | -2.14 | 7.75 | -5.69 | -55.35 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.92 | 30.59 | 1.33 | 4.15 | 34.74 | 2.83 | 104.35 |
| 2051 | Change | 13.46 | 9.92 | 3.53 | -2.30 | 7.62 | -5.83 | -59.28 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.99 | 30.71 | 1.27 | 4.13 | 34.84 | 2.85 | 103.64 |
| 2052 | Change | 13.47 | 9.95 | 3.52 | -2.46 | 7.49 | -5.98 | -63.24 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.04 | 30.77 | 1.28 | 4.10 | 34.87 | 2.82 | 102.94 |
| 2053 | Change | 13.48 | 9.97 | 3.51 | -2.62 | 7.35 | -6.12 | -67.21 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.11 | 30.87 | 1.24 | 4.07 | 34.95 | 2.83 | 102.27 |
| 2054 | Change | 13.49 | 9.99 | 3.50 | -2.78 | 7.21 | -6.28 | -71.20 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.16 | 30.95 | 1.21 | 4.05 | 35.00 | 2.84 | 101.63 |
| 2055 | Change | 13.50 | 10.01 | 3.49 | -2.94 | 7.07 | -6.43 | -75.21 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.30 | 31.04 | 1.26 | 4.03 | 35.06 | 2.76 | 100.94 |
| 2056 | Change | 13.58 | 10.03 | 3.55 | -3.11 | 6.93 | -6.66 | -79.31 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$528.3B** (positive here means a margin). The whole federal budget has the **$2,028.3B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `45cc9c303e2616730aaeb31bc14b28e8e0f4de3e6e22d0ba5e103657596561ea`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
