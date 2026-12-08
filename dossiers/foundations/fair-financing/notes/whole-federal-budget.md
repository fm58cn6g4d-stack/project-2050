# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.41 trillion (4.45% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.49 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 116.6% of GDP in FY2040 and 115.6% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 122.6% and 131.9%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,436.5 | 6,758.4 |
| Primary spending | 10,806.3 | 16,393.7 | 5,587.4 |
| Primary balance (+ surplus) | -1,128.2 | 42.8 | 1,171.0 |
| Net interest | 2,772.2 | 2,453.6 | -318.6 |
| Total spending | 13,578.6 | 18,847.3 | 5,268.7 |
| Deficit (+ borrowing) | 3,900.5 | 2,410.8 | -1,489.6 |
| Public debt | 71,902.5 | 63,179.3 | -8,723.2 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,453.6B net interest − ($42.8B primary balance) = $2,410.8B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -259.4 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -318.6 |
| Equals the plan’s overall deficit | 2,410.8 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 74.8 | 0.0 | 1.4 | 2,174.7 |
| 2030 | 2,284.8 | 98.5 | -181.8 | 1.3 | 2,202.8 |
| 2031 | 2,375.4 | 45.8 | -744.8 | -13.8 | 1,662.8 |
| 2032 | 2,535.1 | 85.0 | -708.7 | -39.9 | 1,871.5 |
| 2033 | 2,882.7 | 7.2 | -679.8 | -66.7 | 2,143.4 |
| 2034 | 2,927.2 | -95.6 | -738.4 | -99.1 | 1,994.1 |
| 2035 | 2,894.9 | -5.8 | -695.0 | -133.4 | 2,060.7 |
| 2036 | 3,238.9 | 268.3 | -745.7 | -162.6 | 2,599.0 |
| 2037 | 3,380.2 | 171.4 | -776.5 | -195.5 | 2,579.7 |
| 2038 | 3,558.3 | 153.9 | -811.4 | -229.6 | 2,671.2 |
| 2039 | 3,729.9 | 109.2 | -858.6 | -267.9 | 2,712.6 |
| 2040 | 3,900.5 | -259.4 | -911.6 | -318.6 | 2,410.8 |
| 2041 | 4,102.4 | -306.9 | -957.9 | -382.5 | 2,455.1 |
| 2042 | 4,353.0 | -357.1 | -1,005.5 | -454.2 | 2,536.2 |
| 2043 | 4,580.3 | -411.2 | -1,117.9 | -534.3 | 2,516.9 |
| 2044 | 4,834.5 | -456.5 | -1,167.3 | -622.4 | 2,588.4 |
| 2045 | 5,090.3 | -504.1 | -1,236.8 | -718.7 | 2,630.7 |
| 2046 | 5,357.8 | -556.6 | -1,296.6 | -824.9 | 2,679.7 |
| 2047 | 5,651.7 | -608.5 | -1,418.2 | -940.8 | 2,684.2 |
| 2048 | 5,950.8 | -655.8 | -1,461.5 | -1,066.5 | 2,767.0 |
| 2049 | 6,278.2 | -703.9 | -1,516.5 | -1,200.9 | 2,856.8 |
| 2050 | 6,602.8 | -736.0 | -1,557.3 | -1,345.3 | 2,964.2 |
| 2051 | 6,967.2 | -759.2 | -1,600.2 | -1,499.4 | 3,108.4 |
| 2052 | 7,359.8 | -785.2 | -1,643.2 | -1,663.4 | 3,268.0 |
| 2053 | 7,719.2 | -813.9 | -1,685.6 | -1,835.8 | 3,383.9 |
| 2054 | 8,135.4 | -846.4 | -1,732.7 | -2,018.7 | 3,537.7 |
| 2055 | 8,573.0 | -875.0 | -1,783.2 | -2,213.1 | 3,701.8 |
| 2056 | 9,015.5 | -907.9 | -1,927.5 | -2,422.8 | 3,757.2 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 116.6% of GDP in FY2040 and 115.6% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 122.6% of GDP in FY2040 and 131.9% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 122.1% of GDP in FY2040 and 131.1% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.04 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.9 | 116.9 | 116.9 | 109.7 | 6.20 | 109.7 |
| 2031 | 109.6 | 176.5 | 106.5 | 399.9 | 404.3 | 110.7 | 5.02 | 110.7 |
| 2035 | 111.9 | 252.5 | -45.3 | 1,288.9 | 1,416.5 | 115.1 | 5.14 | 114.5 |
| 2040 | 116.6 | 311.8 | -0.0 | 2,692.1 | 3,241.5 | 122.6 | 5.24 | 122.1 |
| 2045 | 116.6 | 432.8 | -1.0 | 4,588.6 | 6,003.0 | 125.9 | 5.04 | 125.3 |
| 2050 | 115.6 | 463.7 | 37.4 | 7,090.9 | 10,051.2 | 128.6 | 4.94 | 127.8 |
| 2056 | 115.6 | 367.3 | 41.3 | 9,604.3 | 15,605.8 | 131.9 | 4.98 | 131.1 |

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
| 2032 | Booked plan | 9,279.2 | 9,490.4 | -211.2 | 1,660.3 | 11,150.7 | 1,871.5 | 44,371.1 |
| 2032 | Change | 2,215.4 | 1,591.8 | 623.7 | -39.9 | 1,551.8 | -663.6 | -1,382.0 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,185.4 | 10,577.5 | -392.2 | 1,751.2 | 12,328.8 | 2,143.4 | 46,455.5 |
| 2033 | Change | 2,862.2 | 2,189.7 | 672.5 | -66.7 | 2,123.0 | -739.2 | -2,121.2 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,305.1 | 11,456.8 | -151.7 | 1,842.5 | 13,299.2 | 1,994.1 | 48,380.8 |
| 2034 | Change | 3,707.2 | 2,873.1 | 834.0 | -99.1 | 2,774.0 | -933.1 | -3,054.3 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,711.2 | 12,844.0 | -132.8 | 1,927.9 | 14,771.9 | 2,060.7 | 50,371.8 |
| 2035 | Change | 4,813.0 | 4,112.2 | 700.8 | -133.4 | 3,978.7 | -834.3 | -3,888.6 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,523.4 | 14,093.5 | -570.1 | 2,028.8 | 16,122.3 | 2,599.0 | 52,904.6 |
| 2036 | Change | 5,299.0 | 4,821.7 | 477.4 | -162.6 | 4,659.1 | -639.9 | -4,528.5 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,242.0 | 14,691.8 | -449.8 | 2,129.8 | 16,821.6 | 2,579.7 | 55,434.9 |
| 2037 | Change | 5,676.0 | 5,070.9 | 605.1 | -195.5 | 4,875.4 | -800.6 | -5,329.1 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 14,865.4 | 15,299.1 | -433.6 | 2,237.6 | 17,536.6 | 2,671.2 | 58,073.6 |
| 2038 | Change | 5,945.0 | 5,287.5 | 657.5 | -229.6 | 5,057.9 | -887.1 | -6,216.2 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,524.8 | 15,890.4 | -365.5 | 2,347.1 | 18,237.4 | 2,712.6 | 60,768.6 |
| 2039 | Change | 6,230.8 | 5,481.4 | 749.4 | -267.9 | 5,213.5 | -1,017.3 | -7,233.6 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,436.5 | 16,393.7 | 42.8 | 2,453.6 | 18,847.3 | 2,410.8 | 63,179.3 |
| 2040 | Change | 6,758.4 | 5,587.4 | 1,171.0 | -318.6 | 5,268.7 | -1,489.6 | -8,723.2 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,146.0 | 17,042.5 | 103.5 | 2,558.7 | 19,601.2 | 2,455.1 | 65,636.0 |
| 2041 | Change | 7,061.8 | 5,797.0 | 1,264.8 | -382.5 | 5,414.6 | -1,647.3 | -10,370.5 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,877.9 | 17,743.3 | 134.5 | 2,670.7 | 20,414.0 | 2,536.2 | 68,171.9 |
| 2042 | Change | 7,376.1 | 6,013.6 | 1,362.6 | -454.2 | 5,559.4 | -1,816.8 | -12,187.2 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,695.5 | 18,430.6 | 264.9 | 2,781.8 | 21,212.4 | 2,516.9 | 70,689.5 |
| 2043 | Change | 7,757.5 | 6,228.4 | 1,529.1 | -534.3 | 5,694.1 | -2,063.4 | -14,250.6 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,465.9 | 19,165.3 | 300.6 | 2,888.9 | 22,054.2 | 2,588.4 | 73,277.4 |
| 2044 | Change | 8,090.1 | 6,466.3 | 1,623.8 | -622.4 | 5,843.9 | -2,246.2 | -16,496.8 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,264.3 | 19,897.3 | 367.0 | 2,997.7 | 22,895.0 | 2,630.7 | 75,907.8 |
| 2045 | Change | 8,433.6 | 6,692.7 | 1,740.9 | -718.7 | 5,974.0 | -2,459.6 | -18,956.4 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,089.4 | 20,656.8 | 432.7 | 3,112.3 | 23,769.1 | 2,679.7 | 78,587.8 |
| 2046 | Change | 8,780.7 | 6,927.5 | 1,853.2 | -824.9 | 6,102.6 | -2,678.1 | -21,634.5 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 21,973.4 | 21,434.2 | 539.3 | 3,223.5 | 24,657.6 | 2,684.2 | 81,273.4 |
| 2047 | Change | 9,185.2 | 7,158.5 | 2,026.7 | -940.8 | 6,217.7 | -2,967.5 | -24,602.0 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,818.9 | 22,251.4 | 567.5 | 3,334.5 | 25,585.9 | 2,767.0 | 84,041.3 |
| 2048 | Change | 9,531.5 | 7,414.2 | 2,117.3 | -1,066.5 | 6,347.7 | -3,183.8 | -27,785.8 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,676.8 | 23,085.9 | 590.9 | 3,447.7 | 26,533.6 | 2,856.8 | 86,898.6 |
| 2049 | Change | 9,890.9 | 7,670.4 | 2,220.4 | -1,200.9 | 6,469.5 | -3,421.4 | -31,207.2 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,563.3 | 23,960.9 | 602.5 | 3,566.7 | 27,527.6 | 2,964.2 | 89,862.9 |
| 2050 | Change | 10,258.1 | 7,964.8 | 2,293.3 | -1,345.3 | 6,619.6 | -3,638.6 | -34,845.7 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,492.0 | 24,908.5 | 583.6 | 3,692.0 | 28,600.4 | 3,108.4 | 92,970.7 |
| 2051 | Change | 10,636.5 | 8,277.1 | 2,359.4 | -1,499.4 | 6,777.7 | -3,858.7 | -38,704.5 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,451.0 | 25,894.4 | 556.5 | 3,824.5 | 29,719.0 | 3,268.0 | 96,238.2 |
| 2052 | Change | 11,021.9 | 8,593.4 | 2,428.4 | -1,663.4 | 6,930.0 | -4,091.8 | -42,796.3 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,432.5 | 26,855.5 | 577.1 | 3,961.0 | 30,816.5 | 3,383.9 | 99,624.2 |
| 2053 | Change | 11,419.3 | 8,919.8 | 2,499.5 | -1,835.8 | 7,084.0 | -4,335.3 | -47,131.6 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,463.0 | 27,899.1 | 563.9 | 4,101.6 | 32,000.7 | 3,537.7 | 103,163.2 |
| 2054 | Change | 11,833.1 | 9,254.0 | 2,579.0 | -2,018.7 | 7,235.4 | -4,597.7 | -51,729.4 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,505.9 | 28,958.8 | 547.1 | 4,249.0 | 33,207.7 | 3,701.8 | 106,864.3 |
| 2055 | Change | 12,258.2 | 9,600.1 | 2,658.1 | -2,213.1 | 7,387.0 | -4,871.2 | -56,600.6 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,708.7 | 30,060.5 | 648.1 | 4,405.4 | 34,465.9 | 3,757.2 | 110,622.0 |
| 2056 | Change | 12,799.1 | 9,963.7 | 2,835.4 | -2,422.8 | 7,540.9 | -5,258.3 | -61,858.8 |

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
| 2032 | Booked plan | 23.04 | 23.56 | -0.52 | 4.12 | 27.69 | 4.65 | 110.17 |
| 2032 | Change | 5.50 | 3.95 | 1.55 | -0.10 | 3.85 | -1.65 | -3.43 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.37 | 25.31 | -0.94 | 4.19 | 29.50 | 5.13 | 111.15 |
| 2033 | Change | 6.85 | 5.24 | 1.61 | -0.16 | 5.08 | -1.77 | -5.08 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.06 | 26.41 | -0.35 | 4.25 | 30.66 | 4.60 | 111.55 |
| 2034 | Change | 8.55 | 6.62 | 1.92 | -0.23 | 6.40 | -2.15 | -7.04 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.24 | 28.53 | -0.29 | 4.28 | 32.82 | 4.58 | 111.91 |
| 2035 | Change | 10.69 | 9.14 | 1.56 | -0.30 | 8.84 | -1.85 | -8.64 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.95 | 30.17 | -1.22 | 4.34 | 34.51 | 5.56 | 113.26 |
| 2036 | Change | 11.34 | 10.32 | 1.02 | -0.35 | 9.97 | -1.37 | -9.69 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.38 | 30.31 | -0.93 | 4.39 | 34.70 | 5.32 | 114.36 |
| 2037 | Change | 11.71 | 10.46 | 1.25 | -0.40 | 10.06 | -1.65 | -10.99 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 29.55 | 30.41 | -0.86 | 4.45 | 34.86 | 5.31 | 115.45 |
| 2038 | Change | 11.82 | 10.51 | 1.31 | -0.46 | 10.06 | -1.76 | -12.36 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 29.74 | 30.44 | -0.70 | 4.50 | 34.94 | 5.20 | 116.42 |
| 2039 | Change | 11.94 | 10.50 | 1.44 | -0.51 | 9.99 | -1.95 | -13.86 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.34 | 30.27 | 0.08 | 4.53 | 34.79 | 4.45 | 116.64 |
| 2040 | Change | 12.48 | 10.32 | 2.16 | -0.59 | 9.73 | -2.75 | -16.10 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.50 | 30.32 | 0.18 | 4.55 | 34.87 | 4.37 | 116.76 |
| 2041 | Change | 12.56 | 10.31 | 2.25 | -0.68 | 9.63 | -2.93 | -18.45 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.65 | 30.42 | 0.23 | 4.58 | 35.00 | 4.35 | 116.88 |
| 2042 | Change | 12.65 | 10.31 | 2.34 | -0.78 | 9.53 | -3.11 | -20.90 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 30.90 | 30.46 | 0.44 | 4.60 | 35.06 | 4.16 | 116.82 |
| 2043 | Change | 12.82 | 10.29 | 2.53 | -0.88 | 9.41 | -3.41 | -23.55 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.01 | 30.53 | 0.48 | 4.60 | 35.14 | 4.12 | 116.75 |
| 2044 | Change | 12.89 | 10.30 | 2.59 | -0.99 | 9.31 | -3.58 | -26.28 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.13 | 30.57 | 0.56 | 4.61 | 35.18 | 4.04 | 116.63 |
| 2045 | Change | 12.96 | 10.28 | 2.67 | -1.10 | 9.18 | -3.78 | -29.13 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.26 | 30.62 | 0.64 | 4.61 | 35.23 | 3.97 | 116.50 |
| 2046 | Change | 13.02 | 10.27 | 2.75 | -1.22 | 9.05 | -3.97 | -32.07 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.43 | 30.66 | 0.77 | 4.61 | 35.27 | 3.84 | 116.26 |
| 2047 | Change | 13.14 | 10.24 | 2.90 | -1.35 | 8.89 | -4.24 | -35.19 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.50 | 30.72 | 0.78 | 4.60 | 35.33 | 3.82 | 116.03 |
| 2048 | Change | 13.16 | 10.24 | 2.92 | -1.47 | 8.76 | -4.40 | -38.36 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.56 | 30.77 | 0.79 | 4.59 | 35.36 | 3.81 | 115.81 |
| 2049 | Change | 13.18 | 10.22 | 2.96 | -1.60 | 8.62 | -4.56 | -41.59 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.61 | 30.83 | 0.78 | 4.59 | 35.42 | 3.81 | 115.64 |
| 2050 | Change | 13.20 | 10.25 | 2.95 | -1.73 | 8.52 | -4.68 | -44.84 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.68 | 30.95 | 0.73 | 4.59 | 35.54 | 3.86 | 115.54 |
| 2051 | Change | 13.22 | 10.29 | 2.93 | -1.86 | 8.42 | -4.80 | -48.10 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.75 | 31.08 | 0.67 | 4.59 | 35.67 | 3.92 | 115.51 |
| 2052 | Change | 13.23 | 10.31 | 2.91 | -2.00 | 8.32 | -4.91 | -51.37 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 31.80 | 31.14 | 0.67 | 4.59 | 35.73 | 3.92 | 115.50 |
| 2053 | Change | 13.24 | 10.34 | 2.90 | -2.13 | 8.21 | -5.03 | -54.64 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 31.88 | 31.24 | 0.63 | 4.59 | 35.84 | 3.96 | 115.53 |
| 2054 | Change | 13.25 | 10.36 | 2.89 | -2.26 | 8.10 | -5.15 | -57.93 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 31.92 | 31.33 | 0.59 | 4.60 | 35.93 | 4.00 | 115.61 |
| 2055 | Change | 13.26 | 10.39 | 2.88 | -2.39 | 7.99 | -5.27 | -61.23 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.09 | 31.41 | 0.68 | 4.60 | 36.02 | 3.93 | 115.60 |
| 2056 | Change | 13.38 | 10.41 | 2.96 | -2.53 | 7.88 | -5.50 | -64.65 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$259.4B** (positive here means a margin). The whole federal budget has the **$2,410.8B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `44f19dfd023ecc1d581de1882623c07084adbb48d82105a29c347a90e0295135`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
