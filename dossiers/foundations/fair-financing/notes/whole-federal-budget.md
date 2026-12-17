# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.00 trillion (3.69% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.90 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.6% of GDP in FY2040 and 99.8% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 117.6% and 116.1%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,563.0 | 6,884.9 |
| Primary spending | 10,806.3 | 16,208.5 | 5,402.2 |
| Primary balance (+ surplus) | -1,128.2 | 354.5 | 1,482.7 |
| Net interest | 2,772.2 | 2,352.9 | -419.3 |
| Total spending | 13,578.6 | 18,561.4 | 4,982.8 |
| Deficit (+ borrowing) | 3,900.5 | 1,998.4 | -1,902.1 |
| Public debt | 71,902.5 | 60,451.3 | -11,451.2 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,352.9B net interest − ($354.5B primary balance) = $1,998.4B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -542.8 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -419.3 |
| Equals the plan’s overall deficit | 1,998.4 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 90.0 | -181.3 | 1.3 | 2,194.7 |
| 2031 | 2,375.4 | -2.2 | -772.6 | -15.4 | 1,585.2 |
| 2032 | 2,535.1 | 26.8 | -721.5 | -44.5 | 1,795.8 |
| 2033 | 2,882.7 | -76.4 | -690.3 | -74.6 | 2,041.3 |
| 2034 | 2,927.2 | -179.4 | -773.2 | -111.6 | 1,863.0 |
| 2035 | 2,894.9 | -184.1 | -679.1 | -151.9 | 1,879.8 |
| 2036 | 3,238.9 | 106.9 | -768.6 | -188.7 | 2,388.4 |
| 2037 | 3,380.2 | -235.0 | -801.6 | -235.9 | 2,107.7 |
| 2038 | 3,558.3 | -270.1 | -838.1 | -289.6 | 2,160.5 |
| 2039 | 3,729.9 | -332.4 | -886.0 | -349.2 | 2,162.3 |
| 2040 | 3,900.5 | -542.8 | -939.9 | -419.3 | 1,998.4 |
| 2041 | 4,102.4 | -602.4 | -987.6 | -500.6 | 2,011.8 |
| 2042 | 4,353.0 | -665.7 | -1,036.5 | -591.5 | 2,059.2 |
| 2043 | 4,580.3 | -733.0 | -1,150.5 | -692.1 | 2,004.7 |
| 2044 | 4,834.5 | -791.9 | -1,201.5 | -801.9 | 2,039.3 |
| 2045 | 5,090.3 | -855.1 | -1,273.0 | -921.5 | 2,040.6 |
| 2046 | 5,357.8 | -922.2 | -1,334.8 | -1,053.2 | 2,047.6 |
| 2047 | 5,651.7 | -989.4 | -1,458.7 | -1,195.9 | 2,007.7 |
| 2048 | 5,950.8 | -1,052.5 | -1,504.4 | -1,350.2 | 2,043.7 |
| 2049 | 6,278.2 | -1,117.1 | -1,561.9 | -1,515.1 | 2,084.0 |
| 2050 | 6,602.8 | -1,166.2 | -1,604.8 | -1,692.2 | 2,139.6 |
| 2051 | 6,967.2 | -1,206.7 | -1,649.8 | -1,881.3 | 2,229.3 |
| 2052 | 7,359.8 | -1,250.3 | -1,695.0 | -2,082.9 | 2,331.7 |
| 2053 | 7,719.2 | -1,297.1 | -1,739.6 | -2,294.9 | 2,387.7 |
| 2054 | 8,135.4 | -1,348.2 | -1,789.1 | -2,519.8 | 2,478.4 |
| 2055 | 8,573.0 | -1,396.2 | -1,842.1 | -2,759.1 | 2,575.7 |
| 2056 | 9,015.5 | -1,453.6 | -1,955.4 | -3,016.4 | 2,590.1 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.6% of GDP in FY2040 and 99.8% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 117.6% of GDP in FY2040 and 116.1% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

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
| 2050 | 104.1 | 463.7 | 40.1 | 7,101.0 | 10,052.7 | 117.1 | 3.88 | 116.3 |
| 2056 | 99.8 | 367.3 | 44.9 | 9,633.7 | 15,612.8 | 116.1 | 3.76 | 115.3 |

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
| 2030 | Booked plan | 7,355.6 | 8,094.2 | -738.6 | 1,456.1 | 9,550.3 | 2,194.7 | 40,914.3 |
| 2030 | Change | 821.7 | 730.4 | 91.4 | 1.3 | 731.7 | -90.1 | -10.5 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,767.8 | 8,793.8 | -26.0 | 1,559.2 | 10,353.0 | 1,585.2 | 42,462.6 |
| 2031 | Change | 1,961.8 | 1,187.0 | 774.8 | -15.4 | 1,171.5 | -790.2 | -800.8 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,307.4 | 9,447.6 | -140.1 | 1,655.7 | 11,103.3 | 1,795.8 | 44,213.1 |
| 2032 | Change | 2,243.6 | 1,548.9 | 694.7 | -44.5 | 1,504.4 | -739.2 | -1,540.0 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,214.5 | 10,512.6 | -298.1 | 1,743.3 | 12,255.9 | 2,041.3 | 46,195.4 |
| 2033 | Change | 2,891.4 | 2,124.7 | 766.7 | -74.6 | 2,050.1 | -841.3 | -2,381.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,335.5 | 11,368.6 | -33.0 | 1,830.0 | 13,198.5 | 1,863.0 | 47,989.6 |
| 2034 | Change | 3,737.5 | 2,784.9 | 952.6 | -111.6 | 2,673.3 | -1,064.2 | -3,445.5 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,742.9 | 12,713.4 | 29.6 | 1,909.4 | 14,622.7 | 1,879.8 | 49,799.7 |
| 2035 | Change | 4,844.7 | 3,981.5 | 863.2 | -151.9 | 3,829.6 | -1,015.1 | -4,460.7 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,556.4 | 13,942.2 | -385.8 | 2,002.7 | 15,944.9 | 2,388.4 | 52,122.0 |
| 2036 | Change | 5,332.1 | 4,670.4 | 661.7 | -188.7 | 4,481.6 | -850.4 | -5,311.1 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,511.4 | 14,529.7 | -18.3 | 2,089.4 | 16,619.1 | 2,107.7 | 54,180.4 |
| 2037 | Change | 5,945.5 | 4,908.8 | 1,036.7 | -235.9 | 4,672.9 | -1,272.5 | -6,583.6 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,145.4 | 15,128.3 | 17.1 | 2,177.5 | 17,305.8 | 2,160.5 | 56,308.3 |
| 2038 | Change | 6,224.9 | 5,116.7 | 1,108.2 | -289.6 | 4,827.0 | -1,397.9 | -7,981.5 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,815.6 | 15,712.1 | 103.5 | 2,265.8 | 17,977.8 | 2,162.3 | 58,453.1 |
| 2039 | Change | 6,521.6 | 5,303.1 | 1,218.4 | -349.2 | 4,953.9 | -1,567.6 | -9,549.1 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,563.0 | 16,208.5 | 354.5 | 2,352.9 | 18,561.4 | 1,998.4 | 60,451.3 |
| 2040 | Change | 6,884.9 | 5,402.2 | 1,482.7 | -419.3 | 4,982.8 | -1,902.1 | -11,451.2 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,277.4 | 16,848.7 | 428.7 | 2,440.5 | 19,289.2 | 2,011.8 | 62,464.7 |
| 2041 | Change | 7,193.2 | 5,603.3 | 1,589.9 | -500.6 | 5,102.7 | -2,090.6 | -13,541.7 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,014.2 | 17,540.1 | 474.2 | 2,533.4 | 20,073.5 | 2,059.2 | 64,523.7 |
| 2042 | Change | 7,512.5 | 5,810.3 | 1,702.2 | -591.5 | 5,218.8 | -2,293.7 | -15,835.5 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,837.1 | 18,217.9 | 619.2 | 2,624.0 | 20,841.9 | 2,004.7 | 66,529.1 |
| 2043 | Change | 7,899.1 | 6,015.6 | 1,883.5 | -692.1 | 5,323.6 | -2,575.5 | -18,411.0 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,612.8 | 18,942.7 | 670.1 | 2,709.4 | 21,652.1 | 2,039.3 | 68,567.9 |
| 2044 | Change | 8,237.0 | 6,243.7 | 1,993.3 | -801.9 | 5,441.7 | -2,795.3 | -21,206.3 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,416.7 | 19,662.6 | 754.1 | 2,794.8 | 22,457.3 | 2,040.6 | 70,608.2 |
| 2045 | Change | 8,586.0 | 6,457.9 | 2,128.1 | -921.5 | 5,536.4 | -3,049.6 | -24,255.9 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,247.5 | 20,411.0 | 836.5 | 2,884.1 | 23,295.0 | 2,047.6 | 72,656.1 |
| 2046 | Change | 8,938.8 | 6,681.7 | 2,257.0 | -1,053.2 | 5,628.5 | -3,310.2 | -27,566.2 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,137.3 | 21,176.7 | 960.6 | 2,968.3 | 24,145.0 | 2,007.7 | 74,665.2 |
| 2047 | Change | 9,349.1 | 6,901.0 | 2,448.1 | -1,195.9 | 5,705.0 | -3,644.1 | -31,210.2 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,988.8 | 21,981.7 | 1,007.0 | 3,050.7 | 25,032.5 | 2,043.7 | 76,709.8 |
| 2048 | Change | 9,701.3 | 7,144.5 | 2,556.9 | -1,350.2 | 5,794.2 | -3,907.1 | -35,117.3 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,852.9 | 22,803.4 | 1,049.4 | 3,133.5 | 25,936.9 | 2,084.0 | 78,794.3 |
| 2049 | Change | 10,066.9 | 7,387.9 | 2,679.0 | -1,515.1 | 5,872.8 | -4,194.1 | -39,311.5 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,745.7 | 23,665.5 | 1,080.2 | 3,219.8 | 26,885.3 | 2,139.6 | 80,934.0 |
| 2050 | Change | 10,440.5 | 7,669.5 | 2,771.1 | -1,692.2 | 5,977.3 | -4,463.2 | -43,774.7 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,680.9 | 24,600.2 | 1,080.7 | 3,310.0 | 27,910.2 | 2,229.3 | 83,162.6 |
| 2051 | Change | 10,825.3 | 7,968.9 | 2,856.5 | -1,881.3 | 6,087.5 | -4,737.8 | -48,512.5 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,646.5 | 25,573.1 | 1,073.4 | 3,405.1 | 28,978.2 | 2,331.7 | 85,493.9 |
| 2052 | Change | 11,217.4 | 8,272.1 | 2,945.3 | -2,082.9 | 6,189.2 | -5,028.2 | -53,540.7 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,635.0 | 26,520.7 | 1,114.3 | 3,501.9 | 30,022.6 | 2,387.7 | 87,883.6 |
| 2053 | Change | 11,621.7 | 8,585.1 | 3,036.7 | -2,294.9 | 6,290.2 | -5,331.6 | -58,872.2 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,672.6 | 27,550.5 | 1,122.1 | 3,600.5 | 31,150.9 | 2,478.4 | 90,363.3 |
| 2054 | Change | 12,042.6 | 8,905.4 | 3,137.2 | -2,519.8 | 6,385.6 | -5,657.0 | -64,529.3 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,722.8 | 28,595.5 | 1,127.3 | 3,703.0 | 32,298.5 | 2,575.7 | 92,938.3 |
| 2055 | Change | 12,475.2 | 9,236.9 | 3,238.3 | -2,759.1 | 6,477.8 | -5,997.3 | -70,526.6 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,903.9 | 29,682.1 | 1,221.7 | 3,811.8 | 33,494.0 | 2,590.1 | 95,528.8 |
| 2056 | Change | 12,994.3 | 9,585.3 | 3,409.0 | -3,016.4 | 6,568.9 | -6,425.4 | -76,952.0 |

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
| 2033 | Change | 6.92 | 5.08 | 1.83 | -0.18 | 4.90 | -2.01 | -5.70 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.13 | 26.21 | -0.08 | 4.22 | 30.43 | 4.30 | 110.64 |
| 2034 | Change | 8.62 | 6.42 | 2.20 | -0.26 | 6.16 | -2.45 | -7.94 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.31 | 28.24 | 0.07 | 4.24 | 32.49 | 4.18 | 110.64 |
| 2035 | Change | 10.76 | 8.85 | 1.92 | -0.34 | 8.51 | -2.26 | -9.91 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.02 | 29.85 | -0.83 | 4.29 | 34.13 | 5.11 | 111.58 |
| 2036 | Change | 11.41 | 10.00 | 1.42 | -0.40 | 9.59 | -1.82 | -11.37 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.94 | 29.97 | -0.04 | 4.31 | 34.29 | 4.35 | 111.77 |
| 2037 | Change | 12.27 | 10.13 | 2.14 | -0.49 | 9.64 | -2.63 | -13.58 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.11 | 30.07 | 0.03 | 4.33 | 34.40 | 4.29 | 111.94 |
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
| 2043 | Change | 13.05 | 9.94 | 3.11 | -1.14 | 8.80 | -4.26 | -30.43 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.18 | 1.07 | 4.32 | 34.50 | 3.25 | 109.24 |
| 2044 | Change | 13.12 | 9.95 | 3.18 | -1.28 | 8.67 | -4.45 | -33.79 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.37 | 30.21 | 1.16 | 4.29 | 34.50 | 3.14 | 108.48 |
| 2045 | Change | 13.19 | 9.92 | 3.27 | -1.42 | 8.51 | -4.69 | -37.27 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.26 | 1.24 | 4.28 | 34.53 | 3.04 | 107.70 |
| 2046 | Change | 13.25 | 9.90 | 3.35 | -1.56 | 8.34 | -4.91 | -40.86 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.67 | 30.29 | 1.37 | 4.25 | 34.54 | 2.87 | 106.81 |
| 2047 | Change | 13.37 | 9.87 | 3.50 | -1.71 | 8.16 | -5.21 | -44.65 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.74 | 30.35 | 1.39 | 4.21 | 34.56 | 2.82 | 105.91 |
| 2048 | Change | 13.39 | 9.86 | 3.53 | -1.86 | 8.00 | -5.39 | -48.48 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.79 | 30.39 | 1.40 | 4.18 | 34.57 | 2.78 | 105.01 |
| 2049 | Change | 13.42 | 9.85 | 3.57 | -2.02 | 7.83 | -5.59 | -52.39 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.84 | 30.45 | 1.39 | 4.14 | 34.60 | 2.75 | 104.15 |
| 2050 | Change | 13.44 | 9.87 | 3.57 | -2.18 | 7.69 | -5.74 | -56.33 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.91 | 30.57 | 1.34 | 4.11 | 34.68 | 2.77 | 103.35 |
| 2051 | Change | 13.45 | 9.90 | 3.55 | -2.34 | 7.57 | -5.89 | -60.29 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.98 | 30.69 | 1.29 | 4.09 | 34.78 | 2.80 | 102.62 |
| 2052 | Change | 13.46 | 9.93 | 3.54 | -2.50 | 7.43 | -6.04 | -64.26 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.04 | 30.75 | 1.29 | 4.06 | 34.81 | 2.77 | 101.89 |
| 2053 | Change | 13.47 | 9.95 | 3.52 | -2.66 | 7.29 | -6.18 | -68.25 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.11 | 30.85 | 1.26 | 4.03 | 34.89 | 2.78 | 101.20 |
| 2054 | Change | 13.49 | 9.97 | 3.51 | -2.82 | 7.15 | -6.34 | -72.27 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.16 | 30.94 | 1.22 | 4.01 | 34.94 | 2.79 | 100.54 |
| 2055 | Change | 13.50 | 9.99 | 3.50 | -2.98 | 7.01 | -6.49 | -76.30 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.30 | 31.02 | 1.28 | 3.98 | 35.00 | 2.71 | 99.83 |
| 2056 | Change | 13.58 | 10.02 | 3.56 | -3.15 | 6.86 | -6.71 | -80.42 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$542.8B** (positive here means a margin). The whole federal budget has the **$1,998.4B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `966e737037e0bbb6855bcbfc90b72babf0287969ff4af3d601fe1474efc3fbc9`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
