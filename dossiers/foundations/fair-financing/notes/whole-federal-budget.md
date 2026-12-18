# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.00 trillion (3.69% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.90 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.6% of GDP in FY2040 and 99.8% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 117.6% and 116.2%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,563.2 | 6,885.1 |
| Primary spending | 10,806.3 | 16,208.8 | 5,402.5 |
| Primary balance (+ surplus) | -1,128.2 | 354.4 | 1,482.6 |
| Net interest | 2,772.2 | 2,352.9 | -419.3 |
| Total spending | 13,578.6 | 18,561.7 | 4,983.2 |
| Deficit (+ borrowing) | 3,900.5 | 1,998.6 | -1,901.9 |
| Public debt | 71,902.5 | 60,452.2 | -11,450.3 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,352.9B net interest − ($354.4B primary balance) = $1,998.6B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -542.7 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -419.3 |
| Equals the plan’s overall deficit | 1,998.6 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 90.0 | -181.3 | 1.3 | 2,194.7 |
| 2031 | 2,375.4 | -2.2 | -772.6 | -15.4 | 1,585.2 |
| 2032 | 2,535.1 | 26.8 | -721.5 | -44.5 | 1,795.9 |
| 2033 | 2,882.7 | -76.3 | -690.3 | -74.6 | 2,041.4 |
| 2034 | 2,927.2 | -179.4 | -773.2 | -111.6 | 1,863.1 |
| 2035 | 2,894.9 | -184.0 | -679.1 | -151.9 | 1,879.9 |
| 2036 | 3,238.9 | 107.0 | -768.6 | -188.7 | 2,388.5 |
| 2037 | 3,380.2 | -234.9 | -801.6 | -235.8 | 2,107.8 |
| 2038 | 3,558.3 | -270.0 | -838.1 | -289.6 | 2,160.6 |
| 2039 | 3,729.9 | -332.3 | -886.0 | -349.2 | 2,162.4 |
| 2040 | 3,900.5 | -542.7 | -939.9 | -419.3 | 1,998.6 |
| 2041 | 4,102.4 | -602.2 | -987.6 | -500.6 | 2,012.0 |
| 2042 | 4,353.0 | -665.5 | -1,036.5 | -591.5 | 2,059.4 |
| 2043 | 4,580.3 | -732.9 | -1,150.5 | -692.0 | 2,004.9 |
| 2044 | 4,834.5 | -791.7 | -1,201.5 | -801.9 | 2,039.5 |
| 2045 | 5,090.3 | -854.9 | -1,273.0 | -921.5 | 2,040.9 |
| 2046 | 5,357.8 | -922.1 | -1,334.8 | -1,053.1 | 2,047.8 |
| 2047 | 5,651.7 | -989.2 | -1,458.7 | -1,195.9 | 2,007.9 |
| 2048 | 5,950.8 | -1,052.3 | -1,504.4 | -1,350.1 | 2,044.0 |
| 2049 | 6,278.2 | -1,116.9 | -1,561.9 | -1,515.0 | 2,084.3 |
| 2050 | 6,602.8 | -1,166.0 | -1,604.8 | -1,692.1 | 2,139.9 |
| 2051 | 6,967.2 | -1,206.5 | -1,649.8 | -1,881.2 | 2,229.7 |
| 2052 | 7,359.8 | -1,250.1 | -1,695.0 | -2,082.7 | 2,332.0 |
| 2053 | 7,719.2 | -1,296.9 | -1,739.6 | -2,294.7 | 2,388.0 |
| 2054 | 8,135.4 | -1,348.0 | -1,789.1 | -2,519.6 | 2,478.8 |
| 2055 | 8,573.0 | -1,396.0 | -1,842.1 | -2,758.9 | 2,576.1 |
| 2056 | 9,015.5 | -1,453.4 | -1,955.4 | -3,016.2 | 2,590.5 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.6% of GDP in FY2040 and 99.8% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 117.6% of GDP in FY2040 and 116.2% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.0% of GDP in FY2040 and 115.3% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.18 | 109.7 |
| 2031 | 109.4 | 176.5 | 107.4 | 400.3 | 404.7 | 110.4 | 4.83 | 110.4 |
| 2035 | 110.6 | 252.5 | -82.8 | 1,288.9 | 1,418.6 | 113.8 | 4.66 | 113.5 |
| 2040 | 111.6 | 311.8 | -0.0 | 2,692.1 | 3,242.4 | 117.6 | 4.47 | 117.0 |
| 2045 | 108.5 | 432.8 | -0.6 | 4,589.3 | 6,001.6 | 117.7 | 4.13 | 117.2 |
| 2050 | 104.2 | 463.7 | 40.1 | 7,101.0 | 10,052.7 | 117.1 | 3.88 | 116.3 |
| 2056 | 99.8 | 367.3 | 44.9 | 9,633.7 | 15,612.8 | 116.2 | 3.76 | 115.3 |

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
| 2030 | Booked plan | 7,355.8 | 8,094.4 | -738.6 | 1,456.1 | 9,550.5 | 2,194.7 | 40,914.4 |
| 2030 | Change | 821.9 | 730.6 | 91.4 | 1.3 | 731.9 | -90.0 | -10.5 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,768.0 | 8,794.0 | -26.0 | 1,559.2 | 10,353.2 | 1,585.2 | 42,462.6 |
| 2031 | Change | 1,962.0 | 1,187.2 | 774.8 | -15.4 | 1,171.7 | -790.2 | -800.7 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,307.6 | 9,447.8 | -140.2 | 1,655.7 | 11,103.5 | 1,795.9 | 44,213.2 |
| 2032 | Change | 2,243.8 | 1,549.1 | 694.7 | -44.5 | 1,504.7 | -739.2 | -1,539.9 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,214.7 | 10,512.8 | -298.1 | 1,743.3 | 12,256.1 | 2,041.4 | 46,195.6 |
| 2033 | Change | 2,891.6 | 2,125.0 | 766.6 | -74.6 | 2,050.3 | -841.3 | -2,381.2 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,335.7 | 11,368.8 | -33.1 | 1,830.0 | 13,198.8 | 1,863.1 | 47,989.8 |
| 2034 | Change | 3,737.7 | 2,785.1 | 952.6 | -111.6 | 2,673.6 | -1,064.2 | -3,445.4 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,743.1 | 12,713.6 | 29.5 | 1,909.4 | 14,623.0 | 1,879.9 | 49,800.0 |
| 2035 | Change | 4,844.9 | 3,981.8 | 863.1 | -151.9 | 3,829.8 | -1,015.1 | -4,460.4 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,556.6 | 13,942.4 | -385.8 | 2,002.7 | 15,945.1 | 2,388.5 | 52,122.3 |
| 2036 | Change | 5,332.3 | 4,670.6 | 661.6 | -188.7 | 4,481.9 | -850.3 | -5,310.8 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,511.6 | 14,530.0 | -18.4 | 2,089.4 | 16,619.4 | 2,107.8 | 54,180.9 |
| 2037 | Change | 5,945.6 | 4,909.1 | 1,036.6 | -235.8 | 4,673.2 | -1,272.4 | -6,583.2 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,145.5 | 15,128.6 | 17.0 | 2,177.5 | 17,306.1 | 2,160.6 | 56,308.9 |
| 2038 | Change | 6,225.1 | 5,117.0 | 1,108.1 | -289.6 | 4,827.3 | -1,397.7 | -7,980.9 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,815.7 | 15,712.3 | 103.4 | 2,265.8 | 17,978.1 | 2,162.4 | 58,453.8 |
| 2039 | Change | 6,521.7 | 5,303.4 | 1,218.3 | -349.2 | 4,954.2 | -1,567.5 | -9,548.4 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,563.2 | 16,208.8 | 354.4 | 2,352.9 | 18,561.7 | 1,998.6 | 60,452.2 |
| 2040 | Change | 6,885.1 | 5,402.5 | 1,482.6 | -419.3 | 4,983.2 | -1,901.9 | -11,450.3 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,277.6 | 16,849.0 | 428.6 | 2,440.5 | 19,289.6 | 2,012.0 | 62,465.7 |
| 2041 | Change | 7,193.4 | 5,603.6 | 1,589.8 | -500.6 | 5,103.0 | -2,090.4 | -13,540.7 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,014.4 | 17,540.4 | 474.0 | 2,533.4 | 20,073.8 | 2,059.4 | 64,524.9 |
| 2042 | Change | 7,512.7 | 5,810.7 | 1,702.1 | -591.5 | 5,219.2 | -2,293.6 | -15,834.3 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,837.3 | 18,218.2 | 619.1 | 2,624.0 | 20,842.2 | 2,004.9 | 66,530.5 |
| 2043 | Change | 7,899.3 | 6,016.0 | 1,883.3 | -692.0 | 5,323.9 | -2,575.3 | -18,409.6 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,613.0 | 18,943.0 | 670.0 | 2,709.5 | 21,652.5 | 2,039.5 | 68,569.5 |
| 2044 | Change | 8,237.2 | 6,244.0 | 1,993.2 | -801.9 | 5,442.1 | -2,795.1 | -21,204.7 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,416.9 | 19,662.9 | 754.0 | 2,794.9 | 22,457.8 | 2,040.9 | 70,610.0 |
| 2045 | Change | 8,586.2 | 6,458.3 | 2,127.9 | -921.5 | 5,536.8 | -3,049.4 | -24,254.1 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,247.7 | 20,411.3 | 836.4 | 2,884.1 | 23,295.5 | 2,047.8 | 72,658.2 |
| 2046 | Change | 8,939.0 | 6,682.1 | 2,256.9 | -1,053.1 | 5,629.0 | -3,310.0 | -27,564.1 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,137.5 | 21,177.1 | 960.5 | 2,968.4 | 24,145.5 | 2,007.9 | 74,667.5 |
| 2047 | Change | 9,349.3 | 6,901.4 | 2,447.9 | -1,195.9 | 5,705.5 | -3,643.8 | -31,207.9 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,989.0 | 21,982.1 | 1,006.9 | 3,050.8 | 25,033.0 | 2,044.0 | 76,712.4 |
| 2048 | Change | 9,701.6 | 7,144.8 | 2,556.7 | -1,350.1 | 5,794.7 | -3,906.8 | -35,114.8 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,853.1 | 22,803.8 | 1,049.3 | 3,133.6 | 25,937.4 | 2,084.3 | 78,797.2 |
| 2049 | Change | 10,067.1 | 7,388.3 | 2,678.8 | -1,515.0 | 5,873.3 | -4,193.8 | -39,308.6 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,746.0 | 23,665.9 | 1,080.1 | 3,219.9 | 26,885.8 | 2,139.9 | 80,937.1 |
| 2050 | Change | 10,440.8 | 7,669.9 | 2,770.9 | -1,692.1 | 5,977.8 | -4,462.9 | -43,771.5 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,681.1 | 24,600.6 | 1,080.5 | 3,310.2 | 27,910.8 | 2,229.7 | 83,166.1 |
| 2051 | Change | 10,825.6 | 7,969.3 | 2,856.3 | -1,881.2 | 6,088.1 | -4,737.5 | -48,509.0 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,646.8 | 25,573.5 | 1,073.2 | 3,405.2 | 28,978.8 | 2,332.0 | 85,497.7 |
| 2052 | Change | 11,217.7 | 8,272.6 | 2,945.1 | -2,082.7 | 6,189.8 | -5,027.9 | -53,536.9 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,635.3 | 26,521.2 | 1,114.1 | 3,502.1 | 30,023.3 | 2,388.0 | 87,887.8 |
| 2053 | Change | 11,622.0 | 8,585.5 | 3,036.5 | -2,294.7 | 6,290.8 | -5,331.2 | -58,868.1 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,672.9 | 27,550.9 | 1,121.9 | 3,600.7 | 31,151.6 | 2,478.8 | 90,367.9 |
| 2054 | Change | 12,042.9 | 8,905.9 | 3,137.0 | -2,519.6 | 6,386.3 | -5,656.6 | -64,524.7 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,723.1 | 28,596.0 | 1,127.1 | 3,703.2 | 32,299.2 | 2,576.1 | 92,943.2 |
| 2055 | Change | 12,475.5 | 9,237.4 | 3,238.1 | -2,758.9 | 6,478.5 | -5,996.9 | -70,521.7 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,904.2 | 29,682.6 | 1,221.5 | 3,812.0 | 33,494.7 | 2,590.5 | 95,534.2 |
| 2056 | Change | 12,994.6 | 9,585.8 | 3,408.8 | -3,016.2 | 6,569.7 | -6,424.9 | -76,946.6 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.67 | 21.65 | -1.98 | 3.89 | 25.54 | 5.87 | 109.42 |
| 2030 | Change | 2.20 | 1.95 | 0.24 | 0.00 | 1.96 | -0.24 | -0.03 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.59 | 22.66 | -0.07 | 4.02 | 26.67 | 4.08 | 109.40 |
| 2031 | Change | 5.05 | 3.06 | 2.00 | -0.04 | 3.02 | -2.04 | -2.06 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.11 | 23.46 | -0.35 | 4.11 | 27.57 | 4.46 | 109.77 |
| 2032 | Change | 5.57 | 3.85 | 1.72 | -0.11 | 3.74 | -1.84 | -3.82 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.44 | 25.15 | -0.71 | 4.17 | 29.32 | 4.88 | 110.53 |
| 2033 | Change | 6.92 | 5.08 | 1.83 | -0.18 | 4.91 | -2.01 | -5.70 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.14 | 26.21 | -0.08 | 4.22 | 30.43 | 4.30 | 110.64 |
| 2034 | Change | 8.62 | 6.42 | 2.20 | -0.26 | 6.16 | -2.45 | -7.94 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.31 | 28.25 | 0.07 | 4.24 | 32.49 | 4.18 | 110.64 |
| 2035 | Change | 10.76 | 8.85 | 1.92 | -0.34 | 8.51 | -2.26 | -9.91 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.02 | 29.85 | -0.83 | 4.29 | 34.13 | 5.11 | 111.58 |
| 2036 | Change | 11.42 | 10.00 | 1.42 | -0.40 | 9.59 | -1.82 | -11.37 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.94 | 29.98 | -0.04 | 4.31 | 34.29 | 4.35 | 111.78 |
| 2037 | Change | 12.27 | 10.13 | 2.14 | -0.49 | 9.64 | -2.62 | -13.58 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.11 | 30.08 | 0.03 | 4.33 | 34.40 | 4.30 | 111.94 |
| 2038 | Change | 12.38 | 10.17 | 2.20 | -0.58 | 9.60 | -2.78 | -15.87 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.30 | 30.10 | 0.20 | 4.34 | 34.44 | 4.14 | 111.99 |
| 2039 | Change | 12.49 | 10.16 | 2.33 | -0.67 | 9.49 | -3.00 | -18.29 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.58 | 29.92 | 0.65 | 4.34 | 34.27 | 3.69 | 111.60 |
| 2040 | Change | 12.71 | 9.97 | 2.74 | -0.77 | 9.20 | -3.51 | -21.14 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.73 | 29.97 | 0.76 | 4.34 | 34.31 | 3.58 | 111.12 |
| 2041 | Change | 12.80 | 9.97 | 2.83 | -0.89 | 9.08 | -3.72 | -24.09 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.89 | 30.07 | 0.81 | 4.34 | 34.42 | 3.53 | 110.63 |
| 2042 | Change | 12.88 | 9.96 | 2.92 | -1.01 | 8.95 | -3.93 | -27.15 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.13 | 30.11 | 1.02 | 4.34 | 34.44 | 3.31 | 109.95 |
| 2043 | Change | 13.05 | 9.94 | 3.11 | -1.14 | 8.80 | -4.26 | -30.42 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.18 | 1.07 | 4.32 | 34.50 | 3.25 | 109.24 |
| 2044 | Change | 13.12 | 9.95 | 3.18 | -1.28 | 8.67 | -4.45 | -33.78 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.37 | 30.21 | 1.16 | 4.29 | 34.50 | 3.14 | 108.49 |
| 2045 | Change | 13.19 | 9.92 | 3.27 | -1.42 | 8.51 | -4.69 | -37.26 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.26 | 1.24 | 4.28 | 34.53 | 3.04 | 107.71 |
| 2046 | Change | 13.25 | 9.91 | 3.35 | -1.56 | 8.34 | -4.91 | -40.86 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.67 | 30.29 | 1.37 | 4.25 | 34.54 | 2.87 | 106.81 |
| 2047 | Change | 13.37 | 9.87 | 3.50 | -1.71 | 8.16 | -5.21 | -44.64 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.74 | 30.35 | 1.39 | 4.21 | 34.56 | 2.82 | 105.91 |
| 2048 | Change | 13.39 | 9.86 | 3.53 | -1.86 | 8.00 | -5.39 | -48.48 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.79 | 30.39 | 1.40 | 4.18 | 34.57 | 2.78 | 105.02 |
| 2049 | Change | 13.42 | 9.85 | 3.57 | -2.02 | 7.83 | -5.59 | -52.39 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.84 | 30.45 | 1.39 | 4.14 | 34.60 | 2.75 | 104.15 |
| 2050 | Change | 13.44 | 9.87 | 3.57 | -2.18 | 7.69 | -5.74 | -56.33 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.91 | 30.57 | 1.34 | 4.11 | 34.69 | 2.77 | 103.35 |
| 2051 | Change | 13.45 | 9.90 | 3.55 | -2.34 | 7.57 | -5.89 | -60.28 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.98 | 30.70 | 1.29 | 4.09 | 34.78 | 2.80 | 102.62 |
| 2052 | Change | 13.46 | 9.93 | 3.53 | -2.50 | 7.43 | -6.03 | -64.26 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.04 | 30.75 | 1.29 | 4.06 | 34.81 | 2.77 | 101.89 |
| 2053 | Change | 13.47 | 9.95 | 3.52 | -2.66 | 7.29 | -6.18 | -68.25 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.11 | 30.85 | 1.26 | 4.03 | 34.89 | 2.78 | 101.20 |
| 2054 | Change | 13.49 | 9.97 | 3.51 | -2.82 | 7.15 | -6.33 | -72.26 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.16 | 30.94 | 1.22 | 4.01 | 34.94 | 2.79 | 100.55 |
| 2055 | Change | 13.50 | 9.99 | 3.50 | -2.98 | 7.01 | -6.49 | -76.29 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.30 | 31.02 | 1.28 | 3.98 | 35.00 | 2.71 | 99.84 |
| 2056 | Change | 13.58 | 10.02 | 3.56 | -3.15 | 6.87 | -6.71 | -80.41 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$542.7B** (positive here means a margin). The whole federal budget has the **$1,998.6B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `c240b1b3c5c66b050287f337def97f38bfd32077e5bcfac19b347a2ce5a53410`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
