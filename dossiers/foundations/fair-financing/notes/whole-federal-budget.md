# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.01 trillion (3.71% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.89 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 112.0% of GDP in FY2040 and 100.1% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 118.0% and 116.4%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,562.5 | 6,884.4 |
| Primary spending | 10,806.3 | 16,208.8 | 5,402.5 |
| Primary balance (+ surplus) | -1,128.2 | 353.7 | 1,481.9 |
| Net interest | 2,772.2 | 2,361.6 | -410.6 |
| Total spending | 13,578.6 | 18,570.4 | 4,991.8 |
| Deficit (+ borrowing) | 3,900.5 | 2,007.9 | -1,892.6 |
| Public debt | 71,902.5 | 60,674.0 | -11,228.4 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,361.6B net interest − ($353.7B primary balance) = $2,007.9B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -542.0 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -410.6 |
| Equals the plan’s overall deficit | 2,007.9 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 100.1 | -181.3 | 1.5 | 2,205.0 |
| 2031 | 2,375.4 | 24.9 | -772.6 | -14.5 | 1,613.2 |
| 2032 | 2,535.1 | 52.8 | -721.5 | -42.5 | 1,823.8 |
| 2033 | 2,882.7 | -51.3 | -690.3 | -71.6 | 2,069.5 |
| 2034 | 2,927.2 | -155.0 | -773.2 | -107.4 | 1,891.6 |
| 2035 | 2,894.9 | -160.3 | -679.1 | -146.7 | 1,908.9 |
| 2036 | 3,238.9 | 130.3 | -768.6 | -182.3 | 2,418.3 |
| 2037 | 3,380.2 | -231.6 | -801.6 | -228.4 | 2,118.6 |
| 2038 | 3,558.3 | -267.6 | -838.1 | -281.8 | 2,170.9 |
| 2039 | 3,729.9 | -330.8 | -886.0 | -340.9 | 2,172.2 |
| 2040 | 3,900.5 | -542.0 | -939.9 | -410.6 | 2,007.9 |
| 2041 | 4,102.4 | -602.6 | -987.6 | -491.5 | 2,020.7 |
| 2042 | 4,353.0 | -666.9 | -1,036.5 | -582.1 | 2,067.5 |
| 2043 | 4,580.3 | -735.2 | -1,150.5 | -682.2 | 2,012.4 |
| 2044 | 4,834.5 | -795.0 | -1,201.5 | -791.8 | 2,046.3 |
| 2045 | 5,090.3 | -859.1 | -1,273.0 | -911.1 | 2,047.1 |
| 2046 | 5,357.8 | -927.1 | -1,334.8 | -1,042.5 | 2,053.4 |
| 2047 | 5,651.7 | -995.2 | -1,458.7 | -1,185.0 | 2,012.8 |
| 2048 | 5,950.8 | -1,059.2 | -1,504.4 | -1,339.1 | 2,048.1 |
| 2049 | 6,278.2 | -1,124.7 | -1,561.9 | -1,503.8 | 2,087.7 |
| 2050 | 6,602.8 | -1,174.8 | -1,604.8 | -1,680.7 | 2,142.5 |
| 2051 | 6,967.2 | -1,216.2 | -1,649.8 | -1,869.8 | 2,231.4 |
| 2052 | 7,359.8 | -1,260.8 | -1,695.0 | -2,071.2 | 2,332.8 |
| 2053 | 7,719.2 | -1,308.6 | -1,739.6 | -2,283.2 | 2,387.8 |
| 2054 | 8,135.4 | -1,360.7 | -1,789.1 | -2,508.1 | 2,477.5 |
| 2055 | 8,573.0 | -1,409.8 | -1,842.1 | -2,747.4 | 2,573.7 |
| 2056 | 9,015.5 | -1,468.3 | -1,955.4 | -3,004.8 | 2,586.9 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 112.0% of GDP in FY2040 and 100.1% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 118.0% of GDP in FY2040 and 116.4% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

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
| 2045 | 108.9 | 432.8 | -0.6 | 4,589.3 | 6,001.8 | 118.1 | 4.14 | 117.6 |
| 2050 | 104.5 | 463.7 | 40.1 | 7,101.0 | 10,052.8 | 117.4 | 3.89 | 116.6 |
| 2056 | 100.1 | 367.3 | 44.9 | 9,633.7 | 15,612.9 | 116.4 | 3.76 | 115.6 |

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
| 2030 | Booked plan | 7,345.6 | 8,094.4 | -748.7 | 1,456.3 | 9,550.7 | 2,205.0 | 40,924.7 |
| 2030 | Change | 811.8 | 730.6 | 81.2 | 1.5 | 732.1 | -79.7 | -0.2 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,740.9 | 8,794.0 | -53.1 | 1,560.1 | 10,354.1 | 1,613.2 | 42,500.9 |
| 2031 | Change | 1,934.9 | 1,187.2 | 747.7 | -14.5 | 1,172.7 | -762.2 | -762.4 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,281.7 | 9,447.8 | -166.1 | 1,657.7 | 11,105.5 | 1,823.8 | 44,279.5 |
| 2032 | Change | 2,217.9 | 1,549.1 | 668.7 | -42.5 | 1,506.6 | -711.2 | -1,473.7 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,189.7 | 10,512.8 | -323.1 | 1,746.3 | 12,259.2 | 2,069.5 | 46,289.9 |
| 2033 | Change | 2,866.6 | 2,125.0 | 741.6 | -71.6 | 2,053.4 | -813.2 | -2,286.8 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,311.4 | 11,368.8 | -57.4 | 1,834.1 | 13,202.9 | 1,891.6 | 48,112.7 |
| 2034 | Change | 3,713.4 | 2,785.1 | 928.3 | -107.4 | 2,677.7 | -1,035.7 | -3,322.5 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,719.4 | 12,713.6 | 5.8 | 1,914.7 | 14,628.3 | 1,908.9 | 49,951.9 |
| 2035 | Change | 4,821.2 | 3,981.8 | 839.4 | -146.7 | 3,835.1 | -986.0 | -4,308.5 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,533.3 | 13,942.4 | -409.1 | 2,009.1 | 15,951.6 | 2,418.3 | 52,303.9 |
| 2036 | Change | 5,309.0 | 4,670.6 | 638.3 | -182.3 | 4,488.3 | -820.6 | -5,129.2 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,508.2 | 14,530.0 | -21.8 | 2,096.8 | 16,626.8 | 2,118.6 | 54,373.3 |
| 2037 | Change | 5,942.3 | 4,909.1 | 1,033.2 | -228.4 | 4,680.6 | -1,261.6 | -6,390.8 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,143.1 | 15,128.6 | 14.5 | 2,185.4 | 17,314.0 | 2,170.9 | 56,511.6 |
| 2038 | Change | 6,222.6 | 5,117.0 | 1,105.7 | -281.8 | 4,835.2 | -1,387.4 | -7,778.2 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,814.2 | 15,712.3 | 101.8 | 2,274.1 | 17,986.4 | 2,172.2 | 58,666.3 |
| 2039 | Change | 6,520.2 | 5,303.4 | 1,216.8 | -340.9 | 4,962.5 | -1,557.7 | -9,335.9 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,562.5 | 16,208.8 | 353.7 | 2,361.6 | 18,570.4 | 2,007.9 | 60,674.0 |
| 2040 | Change | 6,884.4 | 5,402.5 | 1,481.9 | -410.6 | 4,991.8 | -1,892.6 | -11,228.4 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,278.0 | 16,849.0 | 428.9 | 2,449.6 | 19,298.6 | 2,020.7 | 62,696.3 |
| 2041 | Change | 7,193.8 | 5,603.6 | 1,590.2 | -491.5 | 5,112.1 | -2,081.7 | -13,310.1 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,015.8 | 17,540.4 | 475.4 | 2,542.9 | 20,083.3 | 2,067.5 | 64,763.6 |
| 2042 | Change | 7,514.1 | 5,810.7 | 1,703.4 | -582.1 | 5,228.6 | -2,285.5 | -15,595.6 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,839.6 | 18,218.2 | 621.4 | 2,633.8 | 20,852.0 | 2,012.4 | 66,776.7 |
| 2043 | Change | 7,901.6 | 6,016.0 | 1,885.6 | -682.2 | 5,333.7 | -2,567.9 | -18,163.4 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,616.2 | 18,943.0 | 673.2 | 2,719.6 | 21,662.6 | 2,046.3 | 68,822.5 |
| 2044 | Change | 8,240.4 | 6,244.0 | 1,996.4 | -791.8 | 5,452.2 | -2,788.2 | -20,951.6 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,421.1 | 19,662.9 | 758.2 | 2,805.2 | 22,468.1 | 2,047.1 | 70,869.3 |
| 2045 | Change | 8,590.4 | 6,458.3 | 2,132.1 | -911.1 | 5,547.2 | -3,043.2 | -23,994.9 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,252.8 | 20,411.3 | 841.4 | 2,894.8 | 23,306.1 | 2,053.4 | 72,923.0 |
| 2046 | Change | 8,944.1 | 6,682.1 | 2,262.0 | -1,042.5 | 5,639.6 | -3,304.5 | -27,299.3 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,143.5 | 21,177.1 | 966.5 | 2,979.3 | 24,156.3 | 2,012.8 | 74,937.2 |
| 2047 | Change | 9,355.3 | 6,901.4 | 2,453.9 | -1,185.0 | 5,716.4 | -3,638.9 | -30,938.2 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,995.9 | 21,982.1 | 1,013.8 | 3,061.9 | 25,044.0 | 2,048.1 | 76,986.2 |
| 2048 | Change | 9,708.5 | 7,144.8 | 2,563.6 | -1,339.1 | 5,805.8 | -3,902.7 | -34,840.9 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,860.9 | 22,803.8 | 1,057.1 | 3,144.8 | 25,948.6 | 2,087.7 | 79,074.4 |
| 2049 | Change | 10,075.0 | 7,388.3 | 2,686.6 | -1,503.8 | 5,884.5 | -4,190.5 | -39,031.4 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,754.7 | 23,665.9 | 1,088.8 | 3,231.3 | 26,897.2 | 2,142.5 | 81,216.9 |
| 2050 | Change | 10,449.5 | 7,669.9 | 2,779.6 | -1,680.7 | 5,989.2 | -4,460.3 | -43,491.8 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,690.9 | 24,600.6 | 1,090.2 | 3,321.6 | 27,922.2 | 2,231.4 | 83,447.6 |
| 2051 | Change | 10,835.3 | 7,969.3 | 2,866.0 | -1,869.8 | 6,099.5 | -4,735.8 | -48,227.5 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,657.5 | 25,573.5 | 1,083.9 | 3,416.7 | 28,990.3 | 2,332.8 | 85,780.0 |
| 2052 | Change | 11,228.4 | 8,272.6 | 2,955.8 | -2,071.2 | 6,201.3 | -5,027.0 | -53,254.6 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,647.0 | 26,521.2 | 1,125.8 | 3,513.6 | 30,034.8 | 2,387.8 | 88,169.9 |
| 2053 | Change | 11,633.7 | 8,585.5 | 3,048.2 | -2,283.2 | 6,302.3 | -5,331.4 | -58,585.9 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,685.6 | 27,550.9 | 1,134.6 | 3,612.2 | 31,163.1 | 2,477.5 | 90,648.8 |
| 2054 | Change | 12,055.7 | 8,905.9 | 3,149.8 | -2,508.1 | 6,397.8 | -5,657.9 | -64,243.8 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,736.9 | 28,596.0 | 1,140.9 | 3,714.6 | 32,310.6 | 2,573.7 | 93,221.8 |
| 2055 | Change | 12,489.3 | 9,237.4 | 3,251.9 | -2,747.4 | 6,490.0 | -5,999.3 | -70,243.1 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,919.1 | 29,682.6 | 1,236.5 | 3,823.4 | 33,506.0 | 2,586.9 | 95,809.1 |
| 2056 | Change | 13,009.6 | 9,585.8 | 3,423.7 | -3,004.8 | 6,581.0 | -6,428.6 | -76,671.7 |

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
| 2031 | Change | 4.99 | 3.06 | 1.93 | -0.04 | 3.02 | -1.96 | -1.96 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.04 | 23.46 | -0.41 | 4.12 | 27.57 | 4.53 | 109.94 |
| 2032 | Change | 5.51 | 3.85 | 1.66 | -0.11 | 3.74 | -1.77 | -3.66 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.38 | 25.15 | -0.77 | 4.18 | 29.33 | 4.95 | 110.75 |
| 2033 | Change | 6.86 | 5.08 | 1.77 | -0.17 | 4.91 | -1.95 | -5.47 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.08 | 26.21 | -0.13 | 4.23 | 30.44 | 4.36 | 110.93 |
| 2034 | Change | 8.56 | 6.42 | 2.14 | -0.25 | 6.17 | -2.39 | -7.66 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.26 | 28.25 | 0.01 | 4.25 | 32.50 | 4.24 | 110.98 |
| 2035 | Change | 10.71 | 8.85 | 1.86 | -0.33 | 8.52 | -2.19 | -9.57 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 28.97 | 29.85 | -0.88 | 4.30 | 34.15 | 5.18 | 111.97 |
| 2036 | Change | 11.37 | 10.00 | 1.37 | -0.39 | 9.61 | -1.76 | -10.98 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.93 | 29.98 | -0.04 | 4.33 | 34.30 | 4.37 | 112.17 |
| 2037 | Change | 12.26 | 10.13 | 2.13 | -0.47 | 9.66 | -2.60 | -13.18 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.10 | 30.08 | 0.03 | 4.34 | 34.42 | 4.32 | 112.34 |
| 2038 | Change | 12.37 | 10.17 | 2.20 | -0.56 | 9.61 | -2.76 | -15.46 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.30 | 30.10 | 0.20 | 4.36 | 34.46 | 4.16 | 112.40 |
| 2039 | Change | 12.49 | 10.16 | 2.33 | -0.65 | 9.51 | -2.98 | -17.89 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.58 | 29.92 | 0.65 | 4.36 | 34.28 | 3.71 | 112.01 |
| 2040 | Change | 12.71 | 9.97 | 2.74 | -0.76 | 9.22 | -3.49 | -20.73 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.73 | 29.97 | 0.76 | 4.36 | 34.33 | 3.59 | 111.53 |
| 2041 | Change | 12.80 | 9.97 | 2.83 | -0.87 | 9.09 | -3.70 | -23.68 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.89 | 30.07 | 0.82 | 4.36 | 34.43 | 3.54 | 111.04 |
| 2042 | Change | 12.88 | 9.96 | 2.92 | -1.00 | 8.96 | -3.92 | -26.74 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.14 | 30.11 | 1.03 | 4.35 | 34.46 | 3.33 | 110.36 |
| 2043 | Change | 13.06 | 9.94 | 3.12 | -1.13 | 8.81 | -4.24 | -30.02 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.25 | 30.18 | 1.07 | 4.33 | 34.51 | 3.26 | 109.65 |
| 2044 | Change | 13.13 | 9.95 | 3.18 | -1.26 | 8.69 | -4.44 | -33.38 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.38 | 30.21 | 1.16 | 4.31 | 34.52 | 3.15 | 108.89 |
| 2045 | Change | 13.20 | 9.92 | 3.28 | -1.40 | 8.52 | -4.68 | -36.87 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.50 | 30.26 | 1.25 | 4.29 | 34.55 | 3.04 | 108.10 |
| 2046 | Change | 13.26 | 9.91 | 3.35 | -1.55 | 8.36 | -4.90 | -40.47 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.68 | 30.29 | 1.38 | 4.26 | 34.55 | 2.88 | 107.20 |
| 2047 | Change | 13.38 | 9.87 | 3.51 | -1.70 | 8.18 | -5.21 | -44.26 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.75 | 30.35 | 1.40 | 4.23 | 34.58 | 2.83 | 106.29 |
| 2048 | Change | 13.40 | 9.86 | 3.54 | -1.85 | 8.02 | -5.39 | -48.10 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.80 | 30.39 | 1.41 | 4.19 | 34.58 | 2.78 | 105.39 |
| 2049 | Change | 13.43 | 9.85 | 3.58 | -2.00 | 7.84 | -5.58 | -52.02 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.85 | 30.45 | 1.40 | 4.16 | 34.61 | 2.76 | 104.51 |
| 2050 | Change | 13.45 | 9.87 | 3.58 | -2.16 | 7.71 | -5.74 | -55.97 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.93 | 30.57 | 1.35 | 4.13 | 34.70 | 2.77 | 103.70 |
| 2051 | Change | 13.47 | 9.90 | 3.56 | -2.32 | 7.58 | -5.89 | -59.93 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.00 | 30.70 | 1.30 | 4.10 | 34.80 | 2.80 | 102.96 |
| 2052 | Change | 13.48 | 9.93 | 3.55 | -2.49 | 7.44 | -6.03 | -63.92 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.05 | 30.75 | 1.31 | 4.07 | 34.82 | 2.77 | 102.22 |
| 2053 | Change | 13.49 | 9.95 | 3.53 | -2.65 | 7.31 | -6.18 | -67.92 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.13 | 30.85 | 1.27 | 4.05 | 34.90 | 2.77 | 101.52 |
| 2054 | Change | 13.50 | 9.97 | 3.53 | -2.81 | 7.17 | -6.34 | -71.95 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.17 | 30.94 | 1.23 | 4.02 | 34.95 | 2.78 | 100.85 |
| 2055 | Change | 13.51 | 9.99 | 3.52 | -2.97 | 7.02 | -6.49 | -75.99 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.31 | 31.02 | 1.29 | 4.00 | 35.02 | 2.70 | 100.12 |
| 2056 | Change | 13.60 | 10.02 | 3.58 | -3.14 | 6.88 | -6.72 | -80.13 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$542.0B** (positive here means a margin). The whole federal budget has the **$2,007.9B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `48a80204a1f4dda12b80e32090b05262503c9219c032aaeb64772f8691ea668a`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
