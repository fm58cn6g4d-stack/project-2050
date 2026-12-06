# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.43 trillion (4.49% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.47 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 117.7% of GDP in FY2040 and 116.7% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 123.7% and 133.0%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,436.5 | 6,758.4 |
| Primary spending | 10,806.3 | 16,393.6 | 5,587.3 |
| Primary balance (+ surplus) | -1,128.2 | 42.9 | 1,171.1 |
| Net interest | 2,772.2 | 2,475.7 | -296.6 |
| Total spending | 13,578.6 | 18,869.3 | 5,290.7 |
| Deficit (+ borrowing) | 3,900.5 | 2,432.8 | -1,467.6 |
| Public debt | 71,902.5 | 63,743.0 | -8,159.5 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,475.7B net interest − ($42.9B primary balance) = $2,432.8B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -259.5 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -296.6 |
| Equals the plan’s overall deficit | 2,432.8 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 86.6 | 0.0 | 1.7 | 2,186.8 |
| 2030 | 2,284.8 | 98.4 | -181.8 | 1.8 | 2,203.3 |
| 2031 | 2,375.4 | 45.8 | -744.7 | -13.3 | 1,663.2 |
| 2032 | 2,535.1 | 115.4 | -708.6 | -38.8 | 1,903.0 |
| 2033 | 2,882.7 | 59.8 | -679.7 | -63.9 | 2,198.8 |
| 2034 | 2,927.2 | -33.7 | -738.4 | -94.0 | 2,061.2 |
| 2035 | 2,894.9 | 99.3 | -667.1 | -124.3 | 2,202.8 |
| 2036 | 3,238.9 | 325.9 | -725.6 | -148.9 | 2,690.4 |
| 2037 | 3,380.2 | 215.5 | -768.0 | -178.2 | 2,649.5 |
| 2038 | 3,558.3 | 179.8 | -811.4 | -210.0 | 2,716.7 |
| 2039 | 3,729.9 | 113.7 | -858.6 | -246.8 | 2,738.2 |
| 2040 | 3,900.5 | -259.5 | -911.6 | -296.6 | 2,432.8 |
| 2041 | 4,102.4 | -307.3 | -957.9 | -359.4 | 2,477.7 |
| 2042 | 4,353.0 | -358.0 | -1,005.5 | -430.1 | 2,559.3 |
| 2043 | 4,580.3 | -412.6 | -1,117.9 | -509.2 | 2,540.6 |
| 2044 | 4,834.5 | -458.3 | -1,167.3 | -596.3 | 2,612.7 |
| 2045 | 5,090.3 | -506.4 | -1,236.8 | -691.5 | 2,655.6 |
| 2046 | 5,357.8 | -559.4 | -1,296.6 | -796.7 | 2,705.2 |
| 2047 | 5,651.7 | -611.8 | -1,418.2 | -911.5 | 2,710.3 |
| 2048 | 5,950.8 | -659.5 | -1,461.6 | -1,036.0 | 2,793.7 |
| 2049 | 6,278.2 | -708.2 | -1,516.5 | -1,169.4 | 2,884.1 |
| 2050 | 6,602.8 | -740.8 | -1,557.3 | -1,312.6 | 2,992.1 |
| 2051 | 6,967.2 | -764.1 | -1,600.2 | -1,465.5 | 3,137.4 |
| 2052 | 7,359.8 | -790.2 | -1,643.2 | -1,628.3 | 3,298.1 |
| 2053 | 7,719.2 | -819.0 | -1,685.6 | -1,799.5 | 3,415.1 |
| 2054 | 8,135.4 | -851.6 | -1,732.7 | -1,981.0 | 3,570.1 |
| 2055 | 8,573.0 | -880.3 | -1,783.2 | -2,174.0 | 3,735.5 |
| 2056 | 9,015.5 | -913.4 | -1,927.6 | -2,382.4 | 3,792.2 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 117.7% of GDP in FY2040 and 116.7% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 123.7% of GDP in FY2040 and 133.0% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 123.1% of GDP in FY2040 and 132.1% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.07 | 107.6 |
| 2030 | 109.5 | -354.2 | 116.9 | 116.9 | 116.9 | 109.8 | 6.21 | 109.8 |
| 2031 | 109.6 | 176.5 | 106.5 | 399.8 | 404.3 | 110.7 | 5.03 | 110.7 |
| 2035 | 112.6 | 252.5 | -45.1 | 1,288.9 | 1,416.6 | 115.7 | 5.46 | 115.2 |
| 2040 | 117.7 | 311.8 | 0.0 | 2,692.1 | 3,241.7 | 123.7 | 5.28 | 123.1 |
| 2045 | 117.7 | 432.8 | -1.0 | 4,588.6 | 6,003.4 | 126.9 | 5.08 | 126.4 |
| 2050 | 116.7 | 463.7 | 37.4 | 7,090.9 | 10,051.8 | 129.6 | 4.98 | 128.8 |
| 2056 | 116.7 | 367.3 | 41.3 | 9,604.4 | 15,607.0 | 133.0 | 5.02 | 132.1 |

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
| 2030 | Booked plan | 7,381.0 | 8,127.7 | -746.7 | 1,456.6 | 9,584.3 | 2,203.3 | 40,931.7 |
| 2030 | Change | 847.2 | 763.9 | 83.3 | 1.8 | 765.7 | -81.5 | 6.8 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,740.6 | 8,842.5 | -101.9 | 1,561.4 | 10,403.8 | 1,663.2 | 42,557.9 |
| 2031 | Change | 1,934.6 | 1,235.7 | 698.9 | -13.3 | 1,222.4 | -712.2 | -705.4 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,279.2 | 9,520.9 | -241.6 | 1,661.4 | 11,182.2 | 1,903.0 | 44,415.7 |
| 2032 | Change | 2,215.4 | 1,622.2 | 593.2 | -38.8 | 1,583.4 | -632.0 | -1,337.4 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,185.4 | 10,630.2 | -444.9 | 1,754.0 | 12,384.2 | 2,198.8 | 46,555.5 |
| 2033 | Change | 2,862.2 | 2,242.4 | 619.9 | -63.9 | 2,178.4 | -683.8 | -2,021.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,305.1 | 11,518.8 | -213.7 | 1,847.6 | 13,366.4 | 2,061.2 | 48,547.9 |
| 2034 | Change | 3,707.2 | 2,935.1 | 772.0 | -94.0 | 2,841.2 | -866.0 | -2,887.3 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,711.2 | 12,977.0 | -265.8 | 1,937.0 | 14,914.1 | 2,202.8 | 50,681.1 |
| 2035 | Change | 4,813.0 | 4,245.2 | 567.8 | -124.3 | 4,120.9 | -692.1 | -3,579.3 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,523.4 | 14,171.2 | -647.8 | 2,042.6 | 16,213.8 | 2,690.4 | 53,305.3 |
| 2036 | Change | 5,299.0 | 4,899.4 | 399.6 | -148.9 | 4,750.5 | -548.5 | -4,127.8 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,242.0 | 14,744.4 | -502.4 | 2,147.1 | 16,891.5 | 2,649.5 | 55,905.6 |
| 2037 | Change | 5,676.0 | 5,123.5 | 552.5 | -178.2 | 4,945.3 | -730.7 | -4,858.5 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,865.4 | 15,325.0 | -459.5 | 2,257.2 | 17,582.2 | 2,716.7 | 58,589.7 |
| 2038 | Change | 5,945.0 | 5,313.4 | 631.6 | -210.0 | 5,103.4 | -841.6 | -5,700.1 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,524.8 | 15,894.8 | -370.0 | 2,368.1 | 18,263.0 | 2,738.2 | 61,310.4 |
| 2039 | Change | 6,230.8 | 5,485.9 | 744.9 | -246.8 | 5,239.1 | -991.8 | -6,691.9 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,436.5 | 16,393.6 | 42.9 | 2,475.7 | 18,869.3 | 2,432.8 | 63,743.0 |
| 2040 | Change | 6,758.4 | 5,587.3 | 1,171.1 | -296.6 | 5,290.7 | -1,467.6 | -8,159.5 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,146.0 | 17,042.0 | 104.0 | 2,581.7 | 19,623.7 | 2,477.7 | 66,222.3 |
| 2041 | Change | 7,061.8 | 5,796.6 | 1,265.3 | -359.4 | 5,437.1 | -1,624.7 | -9,784.2 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,877.9 | 17,742.4 | 135.4 | 2,694.8 | 20,437.2 | 2,559.3 | 68,781.3 |
| 2042 | Change | 7,376.1 | 6,012.7 | 1,363.5 | -430.1 | 5,582.5 | -1,793.6 | -11,577.8 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,695.5 | 18,429.3 | 266.3 | 2,806.9 | 21,236.2 | 2,540.6 | 71,322.7 |
| 2043 | Change | 7,757.5 | 6,227.0 | 1,530.5 | -509.2 | 5,717.9 | -2,039.6 | -13,617.5 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,465.9 | 19,163.5 | 302.4 | 2,915.1 | 22,078.5 | 2,612.7 | 73,934.8 |
| 2044 | Change | 8,090.1 | 6,464.5 | 1,625.6 | -596.3 | 5,868.2 | -2,221.9 | -15,839.3 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,264.3 | 19,895.0 | 369.3 | 3,024.8 | 22,919.8 | 2,655.6 | 76,590.1 |
| 2045 | Change | 8,433.6 | 6,690.4 | 1,743.2 | -691.5 | 5,998.9 | -2,434.7 | -18,274.0 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,089.4 | 20,654.0 | 435.4 | 3,140.6 | 23,794.6 | 2,705.2 | 79,295.6 |
| 2046 | Change | 8,780.7 | 6,924.7 | 1,856.0 | -796.7 | 6,128.0 | -2,652.7 | -20,926.7 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 21,973.4 | 21,430.9 | 542.5 | 3,252.8 | 24,683.7 | 2,710.3 | 82,007.3 |
| 2047 | Change | 9,185.2 | 7,155.2 | 2,030.0 | -911.5 | 6,243.7 | -2,941.5 | -23,868.1 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,818.9 | 22,247.7 | 571.2 | 3,364.9 | 25,612.6 | 2,793.7 | 84,801.9 |
| 2048 | Change | 9,531.5 | 7,410.4 | 2,121.1 | -1,036.0 | 6,374.4 | -3,157.1 | -27,025.2 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,676.8 | 23,081.7 | 595.2 | 3,479.2 | 26,560.9 | 2,884.1 | 87,686.4 |
| 2049 | Change | 9,890.9 | 7,666.1 | 2,224.7 | -1,169.4 | 6,496.7 | -3,394.1 | -30,419.4 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,563.3 | 23,956.1 | 607.3 | 3,599.4 | 27,555.4 | 2,992.1 | 90,678.6 |
| 2050 | Change | 10,258.1 | 7,960.0 | 2,298.1 | -1,312.6 | 6,647.4 | -3,610.7 | -34,030.1 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,492.0 | 24,903.5 | 588.5 | 3,725.8 | 28,629.4 | 3,137.4 | 93,815.3 |
| 2051 | Change | 10,636.5 | 8,272.2 | 2,364.3 | -1,465.5 | 6,806.7 | -3,829.8 | -37,859.9 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,451.0 | 25,889.4 | 561.6 | 3,859.6 | 29,749.0 | 3,298.1 | 97,112.9 |
| 2052 | Change | 11,021.9 | 8,588.4 | 2,433.5 | -1,628.3 | 6,960.1 | -4,061.8 | -41,921.6 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,432.5 | 26,850.4 | 582.2 | 3,997.3 | 30,847.7 | 3,415.1 | 100,530.1 |
| 2053 | Change | 11,419.3 | 8,914.7 | 2,504.6 | -1,799.5 | 7,115.2 | -4,304.1 | -46,225.7 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,463.0 | 27,893.8 | 569.2 | 4,139.2 | 32,033.1 | 3,570.1 | 104,101.5 |
| 2054 | Change | 11,833.1 | 9,248.8 | 2,584.3 | -1,981.0 | 7,267.8 | -4,565.3 | -50,791.1 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,505.9 | 28,953.4 | 552.5 | 4,288.0 | 33,241.4 | 3,735.5 | 107,836.3 |
| 2055 | Change | 12,258.2 | 9,594.7 | 2,663.5 | -2,174.0 | 7,420.7 | -4,837.5 | -55,628.6 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,708.7 | 30,055.0 | 653.6 | 4,445.8 | 34,500.9 | 3,792.2 | 111,628.9 |
| 2056 | Change | 12,799.1 | 9,958.2 | 2,840.9 | -2,382.4 | 7,575.9 | -5,223.3 | -60,851.9 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.28 | -2.33 | 3.74 | 24.02 | 6.07 | 107.62 |
| 2029 | Change | 0.56 | 0.80 | -0.24 | 0.00 | 0.80 | 0.25 | 0.25 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.74 | 21.74 | -2.00 | 3.90 | 25.63 | 5.89 | 109.47 |
| 2030 | Change | 2.27 | 2.04 | 0.22 | 0.00 | 2.05 | -0.22 | 0.02 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.78 | -0.26 | 4.02 | 26.81 | 4.29 | 109.65 |
| 2031 | Change | 4.98 | 3.18 | 1.80 | -0.03 | 3.15 | -1.83 | -1.82 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.64 | -0.60 | 4.12 | 27.76 | 4.72 | 110.28 |
| 2032 | Change | 5.50 | 4.03 | 1.47 | -0.10 | 3.93 | -1.57 | -3.32 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.37 | 25.43 | -1.06 | 4.20 | 29.63 | 5.26 | 111.39 |
| 2033 | Change | 6.85 | 5.37 | 1.48 | -0.15 | 5.21 | -1.64 | -4.84 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.06 | 26.56 | -0.49 | 4.26 | 30.82 | 4.75 | 111.93 |
| 2034 | Change | 8.55 | 6.77 | 1.78 | -0.22 | 6.55 | -2.00 | -6.66 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.24 | 28.83 | -0.59 | 4.30 | 33.13 | 4.89 | 112.60 |
| 2035 | Change | 10.69 | 9.43 | 1.26 | -0.28 | 9.16 | -1.54 | -7.95 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.95 | 30.34 | -1.39 | 4.37 | 34.71 | 5.76 | 114.11 |
| 2036 | Change | 11.34 | 10.49 | 0.86 | -0.32 | 10.17 | -1.17 | -8.84 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.38 | 30.42 | -1.04 | 4.43 | 34.85 | 5.47 | 115.33 |
| 2037 | Change | 11.71 | 10.57 | 1.14 | -0.37 | 10.20 | -1.51 | -10.02 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.55 | 30.47 | -0.91 | 4.49 | 34.95 | 5.40 | 116.48 |
| 2038 | Change | 11.82 | 10.56 | 1.26 | -0.42 | 10.15 | -1.67 | -11.33 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.74 | 30.45 | -0.71 | 4.54 | 34.99 | 5.25 | 117.46 |
| 2039 | Change | 11.94 | 10.51 | 1.43 | -0.47 | 10.04 | -1.90 | -12.82 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.34 | 30.26 | 0.08 | 4.57 | 34.84 | 4.49 | 117.68 |
| 2040 | Change | 12.48 | 10.31 | 2.16 | -0.55 | 9.77 | -2.71 | -15.06 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.50 | 30.32 | 0.19 | 4.59 | 34.91 | 4.41 | 117.80 |
| 2041 | Change | 12.56 | 10.31 | 2.25 | -0.64 | 9.67 | -2.89 | -17.40 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.65 | 30.42 | 0.23 | 4.62 | 35.04 | 4.39 | 117.93 |
| 2042 | Change | 12.65 | 10.31 | 2.34 | -0.74 | 9.57 | -3.08 | -19.85 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.90 | 30.46 | 0.44 | 4.64 | 35.10 | 4.20 | 117.87 |
| 2043 | Change | 12.82 | 10.29 | 2.53 | -0.84 | 9.45 | -3.37 | -22.50 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.01 | 30.53 | 0.48 | 4.64 | 35.18 | 4.16 | 117.79 |
| 2044 | Change | 12.89 | 10.30 | 2.59 | -0.95 | 9.35 | -3.54 | -25.24 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.13 | 30.57 | 0.57 | 4.65 | 35.21 | 4.08 | 117.68 |
| 2045 | Change | 12.96 | 10.28 | 2.68 | -1.06 | 9.22 | -3.74 | -28.08 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.26 | 30.62 | 0.65 | 4.66 | 35.27 | 4.01 | 117.55 |
| 2046 | Change | 13.02 | 10.27 | 2.75 | -1.18 | 9.08 | -3.93 | -31.02 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.43 | 30.66 | 0.78 | 4.65 | 35.31 | 3.88 | 117.31 |
| 2047 | Change | 13.14 | 10.24 | 2.90 | -1.30 | 8.93 | -4.21 | -34.14 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.50 | 30.72 | 0.79 | 4.65 | 35.36 | 3.86 | 117.08 |
| 2048 | Change | 13.16 | 10.23 | 2.93 | -1.43 | 8.80 | -4.36 | -37.31 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.56 | 30.76 | 0.79 | 4.64 | 35.40 | 3.84 | 116.86 |
| 2049 | Change | 13.18 | 10.22 | 2.96 | -1.56 | 8.66 | -4.52 | -40.54 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.61 | 30.83 | 0.78 | 4.63 | 35.46 | 3.85 | 116.69 |
| 2050 | Change | 13.20 | 10.24 | 2.96 | -1.69 | 8.55 | -4.65 | -43.79 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.68 | 30.95 | 0.73 | 4.63 | 35.58 | 3.90 | 116.59 |
| 2051 | Change | 13.22 | 10.28 | 2.94 | -1.82 | 8.46 | -4.76 | -47.05 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.75 | 31.07 | 0.67 | 4.63 | 35.71 | 3.96 | 116.56 |
| 2052 | Change | 13.23 | 10.31 | 2.92 | -1.95 | 8.35 | -4.88 | -50.32 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.80 | 31.13 | 0.67 | 4.63 | 35.76 | 3.96 | 116.55 |
| 2053 | Change | 13.24 | 10.34 | 2.90 | -2.09 | 8.25 | -4.99 | -53.59 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 31.88 | 31.24 | 0.64 | 4.64 | 35.87 | 4.00 | 116.59 |
| 2054 | Change | 13.25 | 10.36 | 2.89 | -2.22 | 8.14 | -5.11 | -56.88 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 31.92 | 31.32 | 0.60 | 4.64 | 35.96 | 4.04 | 116.66 |
| 2055 | Change | 13.26 | 10.38 | 2.88 | -2.35 | 8.03 | -5.23 | -60.18 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.09 | 31.41 | 0.68 | 4.65 | 36.05 | 3.96 | 116.66 |
| 2056 | Change | 13.38 | 10.41 | 2.97 | -2.49 | 7.92 | -5.46 | -63.59 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$259.5B** (positive here means a margin). The whole federal budget has the **$2,432.8B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `e9a955b7276551085b463cd1af2cbcca0928fb42594c6bdad1c3445afe560b6f`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
