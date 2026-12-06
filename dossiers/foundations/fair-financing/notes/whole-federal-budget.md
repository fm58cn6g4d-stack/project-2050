# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.43 trillion (4.49% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.47 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 117.6% of GDP in FY2040 and 116.6% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 123.6% and 132.9%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,436.5 | 6,758.4 |
| Primary spending | 10,806.3 | 16,393.6 | 5,587.3 |
| Primary balance (+ surplus) | -1,128.2 | 42.9 | 1,171.1 |
| Net interest | 2,772.2 | 2,475.0 | -297.3 |
| Total spending | 13,578.6 | 18,868.6 | 5,290.0 |
| Deficit (+ borrowing) | 3,900.5 | 2,432.1 | -1,468.4 |
| Public debt | 71,902.5 | 63,724.5 | -8,178.0 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,475.0B net interest − ($42.9B primary balance) = $2,432.1B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -259.5 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -297.3 |
| Equals the plan’s overall deficit | 2,432.1 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 74.8 | 0.0 | 1.4 | 2,174.7 |
| 2030 | 2,284.8 | 98.4 | -181.8 | 1.3 | 2,202.8 |
| 2031 | 2,375.4 | 45.8 | -744.7 | -13.8 | 1,662.8 |
| 2032 | 2,535.1 | 115.4 | -708.6 | -39.3 | 1,902.5 |
| 2033 | 2,882.7 | 59.8 | -679.7 | -64.5 | 2,198.3 |
| 2034 | 2,927.2 | -33.7 | -738.4 | -94.5 | 2,060.7 |
| 2035 | 2,894.9 | 99.3 | -667.1 | -124.8 | 2,202.3 |
| 2036 | 3,238.9 | 325.9 | -725.6 | -149.5 | 2,689.8 |
| 2037 | 3,380.2 | 215.5 | -768.0 | -178.8 | 2,648.9 |
| 2038 | 3,558.3 | 179.8 | -811.4 | -210.6 | 2,716.1 |
| 2039 | 3,729.9 | 113.7 | -858.6 | -247.5 | 2,737.5 |
| 2040 | 3,900.5 | -259.5 | -911.6 | -297.3 | 2,432.1 |
| 2041 | 4,102.4 | -307.3 | -957.9 | -360.2 | 2,476.9 |
| 2042 | 4,353.0 | -358.0 | -1,005.5 | -430.9 | 2,558.5 |
| 2043 | 4,580.3 | -412.6 | -1,117.9 | -510.0 | 2,539.8 |
| 2044 | 4,834.5 | -458.3 | -1,167.3 | -597.1 | 2,611.8 |
| 2045 | 5,090.3 | -506.4 | -1,236.8 | -692.4 | 2,654.7 |
| 2046 | 5,357.8 | -559.4 | -1,296.6 | -797.6 | 2,704.2 |
| 2047 | 5,651.7 | -611.8 | -1,418.2 | -912.4 | 2,709.3 |
| 2048 | 5,950.8 | -659.5 | -1,461.6 | -1,037.1 | 2,792.7 |
| 2049 | 6,278.2 | -708.2 | -1,516.5 | -1,170.5 | 2,883.0 |
| 2050 | 6,602.8 | -740.8 | -1,557.3 | -1,313.7 | 2,991.0 |
| 2051 | 6,967.2 | -764.1 | -1,600.2 | -1,466.7 | 3,136.2 |
| 2052 | 7,359.8 | -790.2 | -1,643.2 | -1,629.5 | 3,296.9 |
| 2053 | 7,719.2 | -819.0 | -1,685.6 | -1,800.7 | 3,413.9 |
| 2054 | 8,135.4 | -851.6 | -1,732.7 | -1,982.3 | 3,568.8 |
| 2055 | 8,573.0 | -880.3 | -1,783.2 | -2,175.4 | 3,734.1 |
| 2056 | 9,015.5 | -913.4 | -1,927.6 | -2,383.8 | 3,790.8 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 117.6% of GDP in FY2040 and 116.6% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 123.6% of GDP in FY2040 and 132.9% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 123.1% of GDP in FY2040 and 132.1% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.04 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.9 | 116.9 | 116.9 | 109.7 | 6.20 | 109.7 |
| 2031 | 109.6 | 176.5 | 106.5 | 399.8 | 404.3 | 110.7 | 5.02 | 110.7 |
| 2035 | 112.6 | 252.5 | -45.1 | 1,288.9 | 1,416.6 | 115.7 | 5.46 | 115.2 |
| 2040 | 117.6 | 311.8 | 0.0 | 2,692.1 | 3,241.7 | 123.6 | 5.28 | 123.1 |
| 2045 | 117.6 | 432.8 | -1.0 | 4,588.6 | 6,003.4 | 126.9 | 5.08 | 126.3 |
| 2050 | 116.7 | 463.7 | 37.4 | 7,090.9 | 10,051.8 | 129.6 | 4.98 | 128.8 |
| 2056 | 116.6 | 367.3 | 41.3 | 9,604.4 | 15,607.0 | 132.9 | 5.02 | 132.1 |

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
| 2029 | Booked plan | 6,461.8 | 7,290.7 | -828.9 | 1,345.8 | 8,636.5 | 2,174.7 | 38,740.1 |
| 2029 | Change | 200.9 | 275.7 | -74.8 | 1.4 | 277.2 | 76.3 | 76.3 |
| 2030 | Current law | 6,533.8 | 7,363.8 | -830.0 | 1,454.8 | 8,818.6 | 2,284.8 | 40,924.9 |
| 2030 | Booked plan | 7,381.0 | 8,127.7 | -746.7 | 1,456.1 | 9,583.8 | 2,202.8 | 40,919.2 |
| 2030 | Change | 847.2 | 763.9 | 83.3 | 1.3 | 765.2 | -82.0 | -5.7 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,740.6 | 8,842.5 | -101.9 | 1,560.9 | 10,403.3 | 1,662.8 | 42,544.9 |
| 2031 | Change | 1,934.6 | 1,235.7 | 698.9 | -13.8 | 1,221.9 | -712.7 | -718.4 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,279.2 | 9,520.9 | -241.6 | 1,660.9 | 11,181.7 | 1,902.5 | 44,402.2 |
| 2032 | Change | 2,215.4 | 1,622.2 | 593.2 | -39.3 | 1,582.9 | -632.6 | -1,351.0 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,185.4 | 10,630.2 | -444.9 | 1,753.5 | 12,383.7 | 2,198.3 | 46,541.5 |
| 2033 | Change | 2,862.2 | 2,242.4 | 619.9 | -64.5 | 2,177.9 | -684.3 | -2,035.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,305.1 | 11,518.8 | -213.7 | 1,847.0 | 13,365.8 | 2,060.7 | 48,533.3 |
| 2034 | Change | 3,707.2 | 2,935.1 | 772.0 | -94.5 | 2,840.6 | -866.5 | -2,901.8 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,711.2 | 12,977.0 | -265.8 | 1,936.5 | 14,913.5 | 2,202.3 | 50,665.9 |
| 2035 | Change | 4,813.0 | 4,245.2 | 567.8 | -124.8 | 4,120.3 | -692.6 | -3,594.5 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,523.4 | 14,171.2 | -647.8 | 2,042.0 | 16,213.2 | 2,689.8 | 53,289.5 |
| 2036 | Change | 5,299.0 | 4,899.4 | 399.6 | -149.5 | 4,750.0 | -549.1 | -4,143.5 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,242.0 | 14,744.4 | -502.4 | 2,146.4 | 16,890.9 | 2,648.9 | 55,889.2 |
| 2037 | Change | 5,676.0 | 5,123.5 | 552.5 | -178.8 | 4,944.7 | -731.3 | -4,874.9 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,865.4 | 15,325.0 | -459.5 | 2,256.5 | 17,581.5 | 2,716.1 | 58,572.7 |
| 2038 | Change | 5,945.0 | 5,313.4 | 631.6 | -210.6 | 5,102.7 | -842.3 | -5,717.2 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,524.8 | 15,894.8 | -370.0 | 2,367.4 | 18,262.3 | 2,737.5 | 61,292.6 |
| 2039 | Change | 6,230.8 | 5,485.9 | 744.9 | -247.5 | 5,238.4 | -992.4 | -6,709.6 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,436.5 | 16,393.6 | 42.9 | 2,475.0 | 18,868.6 | 2,432.1 | 63,724.5 |
| 2040 | Change | 6,758.4 | 5,587.3 | 1,171.1 | -297.3 | 5,290.0 | -1,468.4 | -8,178.0 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,146.0 | 17,042.0 | 104.0 | 2,580.9 | 19,623.0 | 2,476.9 | 66,203.0 |
| 2041 | Change | 7,061.8 | 5,796.6 | 1,265.3 | -360.2 | 5,436.4 | -1,625.5 | -9,803.4 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,877.9 | 17,742.4 | 135.4 | 2,694.0 | 20,436.4 | 2,558.5 | 68,761.3 |
| 2042 | Change | 7,376.1 | 6,012.7 | 1,363.5 | -430.9 | 5,581.7 | -1,794.4 | -11,597.8 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,695.5 | 18,429.3 | 266.3 | 2,806.1 | 21,235.3 | 2,539.8 | 71,301.8 |
| 2043 | Change | 7,757.5 | 6,227.0 | 1,530.5 | -510.0 | 5,717.1 | -2,040.5 | -13,638.3 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,465.9 | 19,163.5 | 302.4 | 2,914.2 | 22,077.7 | 2,611.8 | 73,913.1 |
| 2044 | Change | 8,090.1 | 6,464.5 | 1,625.6 | -597.1 | 5,867.3 | -2,222.7 | -15,861.0 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,264.3 | 19,895.0 | 369.3 | 3,023.9 | 22,918.9 | 2,654.7 | 76,567.5 |
| 2045 | Change | 8,433.6 | 6,690.4 | 1,743.2 | -692.4 | 5,998.0 | -2,435.6 | -18,296.6 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,089.4 | 20,654.0 | 435.4 | 3,139.6 | 23,793.6 | 2,704.2 | 79,272.1 |
| 2046 | Change | 8,780.7 | 6,924.7 | 1,856.0 | -797.6 | 6,127.1 | -2,653.6 | -20,950.2 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 21,973.4 | 21,430.9 | 542.5 | 3,251.8 | 24,682.7 | 2,709.3 | 81,982.8 |
| 2047 | Change | 9,185.2 | 7,155.2 | 2,030.0 | -912.4 | 6,242.8 | -2,942.4 | -23,892.7 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,818.9 | 22,247.7 | 571.2 | 3,363.9 | 25,611.6 | 2,792.7 | 84,776.3 |
| 2048 | Change | 9,531.5 | 7,410.4 | 2,121.1 | -1,037.1 | 6,373.3 | -3,158.1 | -27,050.8 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,676.8 | 23,081.7 | 595.2 | 3,478.1 | 26,559.8 | 2,883.0 | 87,659.8 |
| 2049 | Change | 9,890.9 | 7,666.1 | 2,224.7 | -1,170.5 | 6,495.7 | -3,395.2 | -30,446.0 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,563.3 | 23,956.1 | 607.3 | 3,598.3 | 27,554.3 | 2,991.0 | 90,650.9 |
| 2050 | Change | 10,258.1 | 7,960.0 | 2,298.1 | -1,313.7 | 6,646.3 | -3,611.8 | -34,057.8 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,492.0 | 24,903.5 | 588.5 | 3,724.7 | 28,628.2 | 3,136.2 | 93,786.4 |
| 2051 | Change | 10,636.5 | 8,272.2 | 2,364.3 | -1,466.7 | 6,805.5 | -3,830.9 | -37,888.7 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,451.0 | 25,889.4 | 561.6 | 3,858.4 | 29,747.8 | 3,296.9 | 97,082.9 |
| 2052 | Change | 11,021.9 | 8,588.4 | 2,433.5 | -1,629.5 | 6,958.9 | -4,063.0 | -41,951.7 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,432.5 | 26,850.4 | 582.2 | 3,996.1 | 30,846.4 | 3,413.9 | 100,498.8 |
| 2053 | Change | 11,419.3 | 8,914.7 | 2,504.6 | -1,800.7 | 7,114.0 | -4,305.4 | -46,257.1 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,463.0 | 27,893.8 | 569.2 | 4,137.9 | 32,031.8 | 3,568.8 | 104,068.9 |
| 2054 | Change | 11,833.1 | 9,248.8 | 2,584.3 | -1,982.3 | 7,266.4 | -4,566.6 | -50,823.7 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,505.9 | 28,953.4 | 552.5 | 4,286.6 | 33,240.0 | 3,734.1 | 107,802.3 |
| 2055 | Change | 12,258.2 | 9,594.7 | 2,663.5 | -2,175.4 | 7,419.3 | -4,838.9 | -55,662.6 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,708.7 | 30,055.0 | 653.6 | 4,444.4 | 34,499.5 | 3,790.8 | 111,593.5 |
| 2056 | Change | 12,799.1 | 9,958.2 | 2,840.9 | -2,383.8 | 7,574.4 | -5,224.7 | -60,887.3 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.25 | -2.30 | 3.74 | 23.98 | 6.04 | 107.58 |
| 2029 | Change | 0.56 | 0.77 | -0.21 | 0.00 | 0.77 | 0.21 | 0.21 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.74 | 21.74 | -2.00 | 3.89 | 25.63 | 5.89 | 109.44 |
| 2030 | Change | 2.27 | 2.04 | 0.22 | 0.00 | 2.05 | -0.22 | -0.02 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.78 | -0.26 | 4.02 | 26.80 | 4.28 | 109.62 |
| 2031 | Change | 4.98 | 3.18 | 1.80 | -0.04 | 3.15 | -1.84 | -1.85 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.64 | -0.60 | 4.12 | 27.76 | 4.72 | 110.24 |
| 2032 | Change | 5.50 | 4.03 | 1.47 | -0.10 | 3.93 | -1.57 | -3.35 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.37 | 25.43 | -1.06 | 4.20 | 29.63 | 5.26 | 111.35 |
| 2033 | Change | 6.85 | 5.37 | 1.48 | -0.15 | 5.21 | -1.64 | -4.87 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.06 | 26.56 | -0.49 | 4.26 | 30.82 | 4.75 | 111.90 |
| 2034 | Change | 8.55 | 6.77 | 1.78 | -0.22 | 6.55 | -2.00 | -6.69 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.24 | 28.83 | -0.59 | 4.30 | 33.13 | 4.89 | 112.56 |
| 2035 | Change | 10.69 | 9.43 | 1.26 | -0.28 | 9.15 | -1.54 | -7.99 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.95 | 30.34 | -1.39 | 4.37 | 34.71 | 5.76 | 114.08 |
| 2036 | Change | 11.34 | 10.49 | 0.86 | -0.32 | 10.17 | -1.18 | -8.87 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.38 | 30.42 | -1.04 | 4.43 | 34.85 | 5.46 | 115.30 |
| 2037 | Change | 11.71 | 10.57 | 1.14 | -0.37 | 10.20 | -1.51 | -10.06 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.55 | 30.47 | -0.91 | 4.49 | 34.95 | 5.40 | 116.44 |
| 2038 | Change | 11.82 | 10.56 | 1.26 | -0.42 | 10.14 | -1.67 | -11.37 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.74 | 30.45 | -0.71 | 4.54 | 34.99 | 5.24 | 117.43 |
| 2039 | Change | 11.94 | 10.51 | 1.43 | -0.47 | 10.04 | -1.90 | -12.85 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.34 | 30.26 | 0.08 | 4.57 | 34.83 | 4.49 | 117.64 |
| 2040 | Change | 12.48 | 10.31 | 2.16 | -0.55 | 9.77 | -2.71 | -15.10 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.50 | 30.32 | 0.19 | 4.59 | 34.91 | 4.41 | 117.77 |
| 2041 | Change | 12.56 | 10.31 | 2.25 | -0.64 | 9.67 | -2.89 | -17.44 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.65 | 30.42 | 0.23 | 4.62 | 35.04 | 4.39 | 117.89 |
| 2042 | Change | 12.65 | 10.31 | 2.34 | -0.74 | 9.57 | -3.08 | -19.88 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.90 | 30.46 | 0.44 | 4.64 | 35.09 | 4.20 | 117.84 |
| 2043 | Change | 12.82 | 10.29 | 2.53 | -0.84 | 9.45 | -3.37 | -22.54 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.01 | 30.53 | 0.48 | 4.64 | 35.17 | 4.16 | 117.76 |
| 2044 | Change | 12.89 | 10.30 | 2.59 | -0.95 | 9.35 | -3.54 | -25.27 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.13 | 30.57 | 0.57 | 4.65 | 35.21 | 4.08 | 117.64 |
| 2045 | Change | 12.96 | 10.28 | 2.68 | -1.06 | 9.22 | -3.74 | -28.11 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.26 | 30.62 | 0.65 | 4.65 | 35.27 | 4.01 | 117.51 |
| 2046 | Change | 13.02 | 10.27 | 2.75 | -1.18 | 9.08 | -3.93 | -31.06 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.43 | 30.66 | 0.78 | 4.65 | 35.31 | 3.88 | 117.27 |
| 2047 | Change | 13.14 | 10.24 | 2.90 | -1.31 | 8.93 | -4.21 | -34.18 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.50 | 30.72 | 0.79 | 4.64 | 35.36 | 3.86 | 117.05 |
| 2048 | Change | 13.16 | 10.23 | 2.93 | -1.43 | 8.80 | -4.36 | -37.35 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.56 | 30.76 | 0.79 | 4.64 | 35.40 | 3.84 | 116.83 |
| 2049 | Change | 13.18 | 10.22 | 2.96 | -1.56 | 8.66 | -4.52 | -40.58 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.61 | 30.83 | 0.78 | 4.63 | 35.46 | 3.85 | 116.65 |
| 2050 | Change | 13.20 | 10.24 | 2.96 | -1.69 | 8.55 | -4.65 | -43.83 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.68 | 30.95 | 0.73 | 4.63 | 35.58 | 3.90 | 116.55 |
| 2051 | Change | 13.22 | 10.28 | 2.94 | -1.82 | 8.46 | -4.76 | -47.08 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.75 | 31.07 | 0.67 | 4.63 | 35.71 | 3.96 | 116.53 |
| 2052 | Change | 13.23 | 10.31 | 2.92 | -1.96 | 8.35 | -4.88 | -50.35 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.80 | 31.13 | 0.67 | 4.63 | 35.76 | 3.96 | 116.51 |
| 2053 | Change | 13.24 | 10.34 | 2.90 | -2.09 | 8.25 | -4.99 | -53.63 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 31.88 | 31.24 | 0.64 | 4.63 | 35.87 | 4.00 | 116.55 |
| 2054 | Change | 13.25 | 10.36 | 2.89 | -2.22 | 8.14 | -5.11 | -56.92 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 31.92 | 31.32 | 0.60 | 4.64 | 35.96 | 4.04 | 116.62 |
| 2055 | Change | 13.26 | 10.38 | 2.88 | -2.35 | 8.03 | -5.23 | -60.22 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.09 | 31.41 | 0.68 | 4.64 | 36.05 | 3.96 | 116.62 |
| 2056 | Change | 13.38 | 10.41 | 2.97 | -2.49 | 7.92 | -5.46 | -63.63 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$259.5B** (positive here means a margin). The whole federal budget has the **$2,432.1B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `8e95c944db19b7451be8bcfc1d3f8b8eb8d22a9efbb11bb446d38555dfeafefc`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
