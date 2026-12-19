# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.01 trillion (3.70% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.89 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 112.0% of GDP in FY2040 and 100.2% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 118.0% and 116.5%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,563.4 | 6,885.3 |
| Primary spending | 10,806.3 | 16,208.8 | 5,402.5 |
| Primary balance (+ surplus) | -1,128.2 | 354.6 | 1,482.8 |
| Net interest | 2,772.2 | 2,361.3 | -410.9 |
| Total spending | 13,578.6 | 18,570.1 | 4,991.5 |
| Deficit (+ borrowing) | 3,900.5 | 2,006.7 | -1,893.7 |
| Public debt | 71,902.5 | 60,665.7 | -11,236.7 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,361.3B net interest − ($354.6B primary balance) = $2,006.7B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -542.9 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -410.9 |
| Equals the plan’s overall deficit | 2,006.7 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 99.9 | -181.3 | 1.5 | 2,204.9 |
| 2031 | 2,375.4 | 24.4 | -772.6 | -14.5 | 1,612.8 |
| 2032 | 2,535.1 | 52.3 | -721.5 | -42.5 | 1,823.3 |
| 2033 | 2,882.7 | -51.9 | -690.3 | -71.6 | 2,068.9 |
| 2034 | 2,927.2 | -155.6 | -773.2 | -107.5 | 1,890.9 |
| 2035 | 2,894.9 | -160.9 | -679.1 | -146.8 | 1,908.1 |
| 2036 | 3,238.9 | 129.6 | -768.6 | -182.4 | 2,417.4 |
| 2037 | 3,380.2 | -232.3 | -801.6 | -228.6 | 2,117.7 |
| 2038 | 3,558.3 | -268.3 | -838.1 | -282.0 | 2,169.9 |
| 2039 | 3,729.9 | -331.6 | -886.0 | -341.2 | 2,171.1 |
| 2040 | 3,900.5 | -542.9 | -939.9 | -410.9 | 2,006.7 |
| 2041 | 4,102.4 | -602.7 | -987.6 | -491.9 | 2,020.3 |
| 2042 | 4,353.0 | -666.2 | -1,036.5 | -582.4 | 2,067.8 |
| 2043 | 4,580.3 | -733.8 | -1,150.5 | -682.5 | 2,013.5 |
| 2044 | 4,834.5 | -792.9 | -1,201.5 | -792.0 | 2,048.1 |
| 2045 | 5,090.3 | -856.4 | -1,273.0 | -911.3 | 2,049.6 |
| 2046 | 5,357.8 | -923.9 | -1,334.8 | -1,042.5 | 2,056.6 |
| 2047 | 5,651.7 | -991.4 | -1,458.7 | -1,184.9 | 2,016.7 |
| 2048 | 5,950.8 | -1,054.8 | -1,504.4 | -1,338.8 | 2,052.8 |
| 2049 | 6,278.2 | -1,119.8 | -1,561.9 | -1,503.3 | 2,093.1 |
| 2050 | 6,602.8 | -1,169.4 | -1,604.8 | -1,680.0 | 2,148.5 |
| 2051 | 6,967.2 | -1,210.3 | -1,649.8 | -1,868.8 | 2,238.2 |
| 2052 | 7,359.8 | -1,254.5 | -1,695.0 | -2,070.0 | 2,340.4 |
| 2053 | 7,719.2 | -1,301.8 | -1,739.6 | -2,281.6 | 2,396.2 |
| 2054 | 8,135.4 | -1,353.5 | -1,789.1 | -2,506.2 | 2,486.7 |
| 2055 | 8,573.0 | -1,402.2 | -1,842.1 | -2,745.1 | 2,583.7 |
| 2056 | 9,015.5 | -1,460.2 | -1,955.4 | -3,002.1 | 2,597.8 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 112.0% of GDP in FY2040 and 100.2% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 118.0% of GDP in FY2040 and 116.5% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.4% of GDP in FY2040 and 115.6% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.5 | -354.2 | 116.4 | 116.4 | 116.4 | 109.8 | 6.21 | 109.8 |
| 2031 | 109.5 | 176.5 | 107.4 | 400.3 | 404.7 | 110.5 | 4.90 | 110.5 |
| 2035 | 111.0 | 252.5 | -82.8 | 1,288.9 | 1,418.6 | 114.1 | 4.72 | 113.8 |
| 2040 | 112.0 | 311.8 | -0.0 | 2,692.1 | 3,242.5 | 118.0 | 4.49 | 117.4 |
| 2045 | 108.9 | 432.8 | -0.6 | 4,589.3 | 6,001.8 | 118.1 | 4.15 | 117.6 |
| 2050 | 104.5 | 463.7 | 40.1 | 7,101.0 | 10,052.9 | 117.5 | 3.90 | 116.7 |
| 2056 | 100.2 | 367.3 | 44.9 | 9,633.7 | 15,613.2 | 116.5 | 3.77 | 115.6 |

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
| 2030 | Booked plan | 7,345.8 | 8,094.4 | -748.6 | 1,456.3 | 9,550.7 | 2,204.9 | 40,924.5 |
| 2030 | Change | 812.0 | 730.6 | 81.4 | 1.5 | 732.1 | -79.9 | -0.4 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,741.4 | 8,794.0 | -52.6 | 1,560.1 | 10,354.1 | 1,612.8 | 42,500.3 |
| 2031 | Change | 1,935.4 | 1,187.2 | 748.2 | -14.5 | 1,172.7 | -762.7 | -763.1 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,282.2 | 9,447.8 | -165.6 | 1,657.7 | 11,105.5 | 1,823.3 | 44,278.3 |
| 2032 | Change | 2,218.4 | 1,549.1 | 669.3 | -42.5 | 1,506.6 | -711.8 | -1,474.9 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,190.2 | 10,512.8 | -322.6 | 1,746.3 | 12,259.1 | 2,068.9 | 46,288.1 |
| 2033 | Change | 2,867.1 | 2,125.0 | 742.2 | -71.6 | 2,053.3 | -813.8 | -2,288.7 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,312.0 | 11,368.8 | -56.8 | 1,834.1 | 13,202.9 | 1,890.9 | 48,110.1 |
| 2034 | Change | 3,714.0 | 2,785.1 | 928.9 | -107.5 | 2,677.6 | -1,036.4 | -3,325.0 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,720.0 | 12,713.6 | 6.4 | 1,914.6 | 14,628.2 | 1,908.1 | 49,948.6 |
| 2035 | Change | 4,821.8 | 3,981.8 | 840.0 | -146.8 | 3,835.0 | -986.8 | -4,311.8 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,534.0 | 13,942.4 | -408.4 | 2,009.0 | 15,951.4 | 2,417.4 | 52,299.8 |
| 2036 | Change | 5,309.7 | 4,670.6 | 639.0 | -182.4 | 4,488.2 | -821.5 | -5,133.3 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,508.9 | 14,530.0 | -21.0 | 2,096.7 | 16,626.6 | 2,117.7 | 54,368.3 |
| 2037 | Change | 5,943.0 | 4,909.1 | 1,033.9 | -228.6 | 4,680.5 | -1,262.5 | -6,395.8 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,143.9 | 15,128.6 | 15.3 | 2,185.2 | 17,313.7 | 2,169.9 | 56,505.6 |
| 2038 | Change | 6,223.4 | 5,117.0 | 1,106.4 | -282.0 | 4,835.0 | -1,388.4 | -7,784.2 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,815.0 | 15,712.3 | 102.7 | 2,273.8 | 17,986.2 | 2,171.1 | 58,659.2 |
| 2039 | Change | 6,521.0 | 5,303.4 | 1,217.6 | -341.2 | 4,962.2 | -1,558.8 | -9,343.0 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,563.4 | 16,208.8 | 354.6 | 2,361.3 | 18,570.1 | 2,006.7 | 60,665.7 |
| 2040 | Change | 6,885.3 | 5,402.5 | 1,482.8 | -410.9 | 4,991.5 | -1,893.7 | -11,236.7 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,278.0 | 16,849.0 | 429.0 | 2,449.3 | 19,298.3 | 2,020.3 | 62,687.6 |
| 2041 | Change | 7,193.8 | 5,603.6 | 1,590.2 | -491.9 | 5,111.7 | -2,082.1 | -13,318.8 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,015.1 | 17,540.4 | 474.7 | 2,542.5 | 20,082.9 | 2,067.8 | 64,755.2 |
| 2042 | Change | 7,513.4 | 5,810.7 | 1,702.7 | -582.4 | 5,228.3 | -2,285.1 | -15,603.9 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,838.2 | 18,218.2 | 620.0 | 2,633.5 | 20,851.7 | 2,013.5 | 66,769.4 |
| 2043 | Change | 7,900.2 | 6,016.0 | 1,884.3 | -682.5 | 5,333.4 | -2,566.8 | -18,170.7 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,614.2 | 18,943.0 | 671.2 | 2,719.3 | 21,662.3 | 2,048.1 | 68,817.0 |
| 2044 | Change | 8,238.4 | 6,244.0 | 1,994.4 | -792.0 | 5,452.0 | -2,786.4 | -20,957.1 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,418.4 | 19,662.9 | 755.5 | 2,805.1 | 22,468.0 | 2,049.6 | 70,866.3 |
| 2045 | Change | 8,587.7 | 6,458.3 | 2,129.4 | -911.3 | 5,547.0 | -3,040.7 | -23,997.8 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,249.5 | 20,411.3 | 838.2 | 2,894.7 | 23,306.1 | 2,056.6 | 72,923.2 |
| 2046 | Change | 8,940.8 | 6,682.1 | 2,258.7 | -1,042.5 | 5,639.5 | -3,301.2 | -27,299.1 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,139.7 | 21,177.1 | 962.6 | 2,979.4 | 24,156.4 | 2,016.7 | 74,941.4 |
| 2047 | Change | 9,351.5 | 6,901.4 | 2,450.1 | -1,184.9 | 5,716.5 | -3,635.0 | -30,934.1 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,991.5 | 21,982.1 | 1,009.4 | 3,062.2 | 25,044.3 | 2,052.8 | 76,995.0 |
| 2048 | Change | 9,704.1 | 7,144.8 | 2,559.3 | -1,338.8 | 5,806.0 | -3,898.1 | -34,832.1 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,856.0 | 22,803.8 | 1,052.2 | 3,145.3 | 25,949.1 | 2,093.1 | 79,088.5 |
| 2049 | Change | 10,070.1 | 7,388.3 | 2,681.8 | -1,503.3 | 5,885.0 | -4,185.1 | -39,017.2 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,749.3 | 23,665.9 | 1,083.4 | 3,232.0 | 26,897.9 | 2,148.5 | 81,237.2 |
| 2050 | Change | 10,444.1 | 7,669.9 | 2,774.2 | -1,680.0 | 5,989.9 | -4,454.3 | -43,471.5 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,685.0 | 24,600.6 | 1,084.3 | 3,322.6 | 27,923.2 | 2,238.2 | 83,474.7 |
| 2051 | Change | 10,829.4 | 7,969.3 | 2,860.1 | -1,868.8 | 6,100.5 | -4,728.9 | -48,200.4 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,651.1 | 25,573.5 | 1,077.6 | 3,418.0 | 28,991.5 | 2,340.4 | 85,814.7 |
| 2052 | Change | 11,222.0 | 8,272.6 | 2,949.5 | -2,070.0 | 6,202.6 | -5,019.4 | -53,219.8 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,640.2 | 26,521.2 | 1,119.0 | 3,515.2 | 30,036.4 | 2,396.2 | 88,213.0 |
| 2053 | Change | 11,626.9 | 8,585.5 | 3,041.4 | -2,281.6 | 6,303.9 | -5,323.0 | -58,542.8 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,678.4 | 27,550.9 | 1,127.4 | 3,614.1 | 31,165.1 | 2,486.7 | 90,701.1 |
| 2054 | Change | 12,048.4 | 8,905.9 | 3,142.5 | -2,506.2 | 6,399.7 | -5,648.7 | -64,191.5 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,729.2 | 28,596.0 | 1,133.2 | 3,716.9 | 32,313.0 | 2,583.7 | 93,284.1 |
| 2055 | Change | 12,481.6 | 9,237.4 | 3,244.2 | -2,745.1 | 6,492.3 | -5,989.3 | -70,180.8 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,911.0 | 29,682.6 | 1,228.3 | 3,826.1 | 33,508.8 | 2,597.8 | 95,882.3 |
| 2056 | Change | 13,001.4 | 9,585.8 | 3,415.6 | -3,002.1 | 6,583.8 | -6,417.7 | -76,598.5 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.65 | 21.65 | -2.00 | 3.89 | 25.54 | 5.90 | 109.45 |
| 2030 | Change | 2.17 | 1.95 | 0.22 | 0.00 | 1.96 | -0.21 | -0.00 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.52 | 22.66 | -0.14 | 4.02 | 26.68 | 4.16 | 109.50 |
| 2031 | Change | 4.99 | 3.06 | 1.93 | -0.04 | 3.02 | -1.97 | -1.97 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.05 | 23.46 | -0.41 | 4.12 | 27.57 | 4.53 | 109.94 |
| 2032 | Change | 5.51 | 3.85 | 1.66 | -0.11 | 3.74 | -1.77 | -3.66 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.38 | 25.15 | -0.77 | 4.18 | 29.33 | 4.95 | 110.75 |
| 2033 | Change | 6.86 | 5.08 | 1.78 | -0.17 | 4.91 | -1.95 | -5.48 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.08 | 26.21 | -0.13 | 4.23 | 30.44 | 4.36 | 110.92 |
| 2034 | Change | 8.56 | 6.42 | 2.14 | -0.25 | 6.17 | -2.39 | -7.67 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.26 | 28.25 | 0.01 | 4.25 | 32.50 | 4.24 | 110.97 |
| 2035 | Change | 10.71 | 8.85 | 1.87 | -0.33 | 8.52 | -2.19 | -9.58 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.97 | 29.85 | -0.87 | 4.30 | 34.15 | 5.18 | 111.96 |
| 2036 | Change | 11.37 | 10.00 | 1.37 | -0.39 | 9.61 | -1.76 | -10.99 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.93 | 29.98 | -0.04 | 4.33 | 34.30 | 4.37 | 112.16 |
| 2037 | Change | 12.26 | 10.13 | 2.13 | -0.47 | 9.66 | -2.60 | -13.19 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.11 | 30.08 | 0.03 | 4.34 | 34.42 | 4.31 | 112.33 |
| 2038 | Change | 12.37 | 10.17 | 2.20 | -0.56 | 9.61 | -2.76 | -15.48 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.30 | 30.10 | 0.20 | 4.36 | 34.46 | 4.16 | 112.38 |
| 2039 | Change | 12.49 | 10.16 | 2.33 | -0.65 | 9.51 | -2.99 | -17.90 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.58 | 29.92 | 0.65 | 4.36 | 34.28 | 3.70 | 112.00 |
| 2040 | Change | 12.71 | 9.97 | 2.74 | -0.76 | 9.22 | -3.50 | -20.74 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.74 | 29.97 | 0.76 | 4.36 | 34.33 | 3.59 | 111.51 |
| 2041 | Change | 12.80 | 9.97 | 2.83 | -0.87 | 9.09 | -3.70 | -23.69 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.89 | 30.07 | 0.81 | 4.36 | 34.43 | 3.55 | 111.02 |
| 2042 | Change | 12.88 | 9.96 | 2.92 | -1.00 | 8.96 | -3.92 | -26.75 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.13 | 30.11 | 1.02 | 4.35 | 34.46 | 3.33 | 110.35 |
| 2043 | Change | 13.06 | 9.94 | 3.11 | -1.13 | 8.81 | -4.24 | -30.03 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.18 | 1.07 | 4.33 | 34.51 | 3.26 | 109.64 |
| 2044 | Change | 13.13 | 9.95 | 3.18 | -1.26 | 8.69 | -4.44 | -33.39 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.37 | 30.21 | 1.16 | 4.31 | 34.52 | 3.15 | 108.88 |
| 2045 | Change | 13.19 | 9.92 | 3.27 | -1.40 | 8.52 | -4.67 | -36.87 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.26 | 1.24 | 4.29 | 34.55 | 3.05 | 108.10 |
| 2046 | Change | 13.25 | 9.91 | 3.35 | -1.55 | 8.36 | -4.89 | -40.47 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.67 | 30.29 | 1.38 | 4.26 | 34.56 | 2.88 | 107.20 |
| 2047 | Change | 13.38 | 9.87 | 3.50 | -1.69 | 8.18 | -5.20 | -44.25 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.74 | 30.35 | 1.39 | 4.23 | 34.58 | 2.83 | 106.30 |
| 2048 | Change | 13.40 | 9.86 | 3.53 | -1.85 | 8.02 | -5.38 | -48.09 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.79 | 30.39 | 1.40 | 4.19 | 34.58 | 2.79 | 105.41 |
| 2049 | Change | 13.42 | 9.85 | 3.57 | -2.00 | 7.84 | -5.58 | -52.00 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.85 | 30.45 | 1.39 | 4.16 | 34.61 | 2.76 | 104.54 |
| 2050 | Change | 13.44 | 9.87 | 3.57 | -2.16 | 7.71 | -5.73 | -55.94 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.92 | 30.57 | 1.35 | 4.13 | 34.70 | 2.78 | 103.74 |
| 2051 | Change | 13.46 | 9.90 | 3.55 | -2.32 | 7.58 | -5.88 | -59.90 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.99 | 30.70 | 1.29 | 4.10 | 34.80 | 2.81 | 103.00 |
| 2052 | Change | 13.47 | 9.93 | 3.54 | -2.48 | 7.44 | -6.02 | -63.88 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.05 | 30.75 | 1.30 | 4.08 | 34.82 | 2.78 | 102.27 |
| 2053 | Change | 13.48 | 9.95 | 3.53 | -2.65 | 7.31 | -6.17 | -67.87 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.12 | 30.85 | 1.26 | 4.05 | 34.90 | 2.78 | 101.58 |
| 2054 | Change | 13.49 | 9.97 | 3.52 | -2.81 | 7.17 | -6.33 | -71.89 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.16 | 30.94 | 1.23 | 4.02 | 34.96 | 2.80 | 100.92 |
| 2055 | Change | 13.50 | 9.99 | 3.51 | -2.97 | 7.02 | -6.48 | -75.92 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.30 | 31.02 | 1.28 | 4.00 | 35.02 | 2.71 | 100.20 |
| 2056 | Change | 13.59 | 10.02 | 3.57 | -3.14 | 6.88 | -6.71 | -80.05 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$542.9B** (positive here means a margin). The whole federal budget has the **$2,006.7B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `bd185d45a4752235763d9a823659fbd6a02eec3ed24e7812754d2c33faa1a25c`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
