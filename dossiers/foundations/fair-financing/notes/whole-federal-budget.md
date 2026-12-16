# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.98 trillion (3.65% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.92 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.3% of GDP in FY2040 and 99.1% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 117.3% and 115.4%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,577.9 | 6,899.9 |
| Primary spending | 10,806.3 | 16,210.0 | 5,403.7 |
| Primary balance (+ surplus) | -1,128.2 | 368.0 | 1,496.2 |
| Net interest | 2,772.2 | 2,346.0 | -426.2 |
| Total spending | 13,578.6 | 18,556.0 | 4,977.4 |
| Deficit (+ borrowing) | 3,900.5 | 1,978.1 | -1,922.4 |
| Public debt | 71,902.5 | 60,268.7 | -11,633.7 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,346.0B net interest − ($368.0B primary balance) = $1,978.1B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -556.3 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -426.2 |
| Equals the plan’s overall deficit | 1,978.1 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 68.7 | -181.3 | 0.9 | 2,173.0 |
| 2031 | 2,375.4 | -12.7 | -772.6 | -16.5 | 1,573.7 |
| 2032 | 2,535.1 | 15.3 | -721.5 | -46.0 | 1,782.8 |
| 2033 | 2,882.7 | -88.2 | -690.3 | -76.7 | 2,027.5 |
| 2034 | 2,927.2 | -191.5 | -773.2 | -114.1 | 1,848.3 |
| 2035 | 2,894.9 | -196.5 | -679.1 | -155.1 | 1,864.2 |
| 2036 | 3,238.9 | 94.3 | -768.6 | -192.5 | 2,372.0 |
| 2037 | 3,380.2 | -247.9 | -801.6 | -240.4 | 2,090.2 |
| 2038 | 3,558.3 | -283.3 | -838.1 | -295.0 | 2,142.0 |
| 2039 | 3,729.9 | -345.9 | -886.0 | -355.3 | 2,142.8 |
| 2040 | 3,900.5 | -556.3 | -939.9 | -426.2 | 1,978.1 |
| 2041 | 4,102.4 | -616.3 | -987.6 | -508.4 | 1,990.1 |
| 2042 | 4,353.0 | -680.1 | -1,036.5 | -600.2 | 2,036.1 |
| 2043 | 4,580.3 | -747.9 | -1,150.5 | -701.7 | 1,980.1 |
| 2044 | 4,834.5 | -807.4 | -1,201.5 | -812.7 | 2,013.0 |
| 2045 | 5,090.3 | -869.8 | -1,273.0 | -933.4 | 2,014.1 |
| 2046 | 5,357.8 | -937.5 | -1,334.8 | -1,066.2 | 2,019.3 |
| 2047 | 5,651.7 | -1,005.3 | -1,458.7 | -1,210.1 | 1,977.7 |
| 2048 | 5,950.8 | -1,068.9 | -1,504.4 | -1,365.7 | 2,011.8 |
| 2049 | 6,278.2 | -1,134.1 | -1,561.9 | -1,531.9 | 2,050.2 |
| 2050 | 6,602.8 | -1,183.9 | -1,604.8 | -1,710.4 | 2,103.7 |
| 2051 | 6,967.2 | -1,224.9 | -1,649.8 | -1,901.1 | 2,191.4 |
| 2052 | 7,359.8 | -1,269.2 | -1,695.0 | -2,104.2 | 2,291.4 |
| 2053 | 7,719.2 | -1,316.7 | -1,739.6 | -2,317.9 | 2,345.0 |
| 2054 | 8,135.4 | -1,368.4 | -1,789.1 | -2,544.6 | 2,433.3 |
| 2055 | 8,573.0 | -1,417.2 | -1,842.1 | -2,785.8 | 2,528.0 |
| 2056 | 9,015.5 | -1,475.3 | -1,955.4 | -3,045.2 | 2,539.6 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.3% of GDP in FY2040 and 99.1% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 117.3% of GDP in FY2040 and 115.4% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 116.7% of GDP in FY2040 and 114.5% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.12 | 109.7 |
| 2031 | 109.3 | 176.5 | 107.4 | 400.3 | 404.7 | 110.4 | 4.80 | 110.4 |
| 2035 | 110.4 | 252.5 | -82.8 | 1,288.9 | 1,418.6 | 113.6 | 4.62 | 113.3 |
| 2040 | 111.3 | 311.8 | -0.0 | 2,692.1 | 3,242.4 | 117.3 | 4.44 | 116.7 |
| 2045 | 108.0 | 432.8 | -0.6 | 4,589.3 | 6,001.4 | 117.2 | 4.09 | 116.7 |
| 2050 | 103.5 | 463.7 | 40.1 | 7,101.0 | 10,052.0 | 116.5 | 3.84 | 115.7 |
| 2056 | 99.1 | 367.3 | 44.9 | 9,633.7 | 15,611.2 | 115.4 | 3.71 | 114.5 |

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
| 2030 | Booked plan | 7,378.9 | 8,096.3 | -717.3 | 1,455.7 | 9,551.9 | 2,173.0 | 40,892.7 |
| 2030 | Change | 845.1 | 732.5 | 112.6 | 0.9 | 733.4 | -111.7 | -32.2 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,780.2 | 8,795.7 | -15.5 | 1,558.2 | 10,353.9 | 1,573.7 | 42,429.4 |
| 2031 | Change | 1,974.2 | 1,188.9 | 785.3 | -16.5 | 1,172.4 | -801.8 | -834.0 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,319.1 | 9,447.8 | -128.6 | 1,654.2 | 11,102.0 | 1,782.8 | 44,166.9 |
| 2032 | Change | 2,255.4 | 1,549.1 | 706.2 | -46.0 | 1,503.1 | -752.2 | -1,586.2 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,226.6 | 10,512.9 | -286.3 | 1,741.3 | 12,254.1 | 2,027.5 | 46,135.4 |
| 2033 | Change | 2,903.5 | 2,125.0 | 778.5 | -76.7 | 2,048.4 | -855.1 | -2,441.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,347.9 | 11,368.9 | -20.9 | 1,827.4 | 13,196.3 | 1,848.3 | 47,914.9 |
| 2034 | Change | 3,749.9 | 2,785.2 | 964.8 | -114.1 | 2,671.0 | -1,078.9 | -3,520.2 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,755.7 | 12,713.7 | 42.0 | 1,906.2 | 14,619.9 | 1,864.2 | 49,709.5 |
| 2035 | Change | 4,857.5 | 3,981.9 | 875.6 | -155.1 | 3,826.8 | -1,030.7 | -4,550.9 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,569.5 | 13,942.6 | -373.1 | 1,998.9 | 15,941.5 | 2,372.0 | 52,015.3 |
| 2036 | Change | 5,345.2 | 4,670.8 | 674.4 | -192.5 | 4,478.3 | -866.9 | -5,417.8 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,524.8 | 14,530.2 | -5.4 | 2,084.8 | 16,615.1 | 2,090.2 | 54,056.2 |
| 2037 | Change | 5,958.9 | 4,909.3 | 1,049.6 | -240.4 | 4,668.9 | -1,290.0 | -6,707.8 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,159.1 | 15,128.9 | 30.2 | 2,172.2 | 17,301.1 | 2,142.0 | 56,165.7 |
| 2038 | Change | 6,238.6 | 5,117.3 | 1,121.4 | -295.0 | 4,822.3 | -1,416.3 | -8,124.2 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,829.6 | 15,712.7 | 116.9 | 2,259.7 | 17,972.4 | 2,142.8 | 58,290.9 |
| 2039 | Change | 6,535.6 | 5,303.8 | 1,231.9 | -355.3 | 4,948.5 | -1,587.2 | -9,711.3 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,577.9 | 16,210.0 | 368.0 | 2,346.0 | 18,556.0 | 1,978.1 | 60,268.7 |
| 2040 | Change | 6,899.9 | 5,403.7 | 1,496.2 | -426.2 | 4,977.4 | -1,922.4 | -11,633.7 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,293.0 | 16,850.3 | 442.6 | 2,432.8 | 19,283.1 | 1,990.1 | 62,260.5 |
| 2041 | Change | 7,208.7 | 5,604.9 | 1,603.9 | -508.4 | 5,096.5 | -2,112.3 | -13,746.0 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,030.3 | 17,541.7 | 488.6 | 2,524.7 | 20,066.4 | 2,036.1 | 64,296.3 |
| 2042 | Change | 7,528.6 | 5,812.0 | 1,716.7 | -600.2 | 5,211.8 | -2,316.9 | -16,062.9 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,853.8 | 18,219.6 | 634.2 | 2,614.3 | 20,833.9 | 1,980.1 | 66,277.1 |
| 2043 | Change | 7,915.8 | 6,017.4 | 1,898.4 | -701.7 | 5,315.6 | -2,600.2 | -18,663.1 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,630.1 | 18,944.5 | 685.6 | 2,698.7 | 21,643.2 | 2,013.0 | 68,289.6 |
| 2044 | Change | 8,254.3 | 6,245.5 | 2,008.8 | -812.7 | 5,432.8 | -2,821.5 | -21,484.5 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,434.7 | 19,665.8 | 768.9 | 2,783.0 | 22,448.7 | 2,014.1 | 70,303.4 |
| 2045 | Change | 8,604.0 | 6,461.1 | 2,142.8 | -933.4 | 5,527.8 | -3,076.2 | -24,560.8 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,266.1 | 20,414.3 | 851.8 | 2,871.1 | 23,285.4 | 2,019.3 | 72,323.0 |
| 2046 | Change | 8,957.4 | 6,685.0 | 2,272.3 | -1,066.2 | 5,618.9 | -3,338.5 | -27,899.3 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,156.6 | 21,180.1 | 976.5 | 2,954.2 | 24,134.3 | 1,977.7 | 74,302.1 |
| 2047 | Change | 9,368.4 | 6,904.4 | 2,464.0 | -1,210.1 | 5,694.3 | -3,674.1 | -31,573.3 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,008.8 | 21,985.3 | 1,023.5 | 3,035.3 | 25,020.6 | 2,011.8 | 76,314.8 |
| 2048 | Change | 9,721.3 | 7,148.0 | 2,573.3 | -1,365.7 | 5,782.3 | -3,939.0 | -35,512.3 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,873.6 | 22,807.1 | 1,066.5 | 3,116.7 | 25,923.8 | 2,050.2 | 78,365.5 |
| 2049 | Change | 10,087.6 | 7,391.6 | 2,696.0 | -1,531.9 | 5,859.7 | -4,227.9 | -39,740.3 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,767.2 | 23,669.3 | 1,097.9 | 3,201.6 | 26,870.9 | 2,103.7 | 80,469.3 |
| 2050 | Change | 10,462.0 | 7,673.3 | 2,788.7 | -1,710.4 | 5,962.9 | -4,499.1 | -44,239.3 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,703.1 | 24,604.2 | 1,098.9 | 3,290.3 | 27,894.5 | 2,191.4 | 82,660.0 |
| 2051 | Change | 10,847.6 | 7,972.8 | 2,874.7 | -1,901.1 | 6,071.8 | -4,775.8 | -49,015.1 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,669.5 | 25,577.2 | 1,092.3 | 3,383.7 | 28,960.9 | 2,291.4 | 84,951.0 |
| 2052 | Change | 11,240.4 | 8,276.2 | 2,964.2 | -2,104.2 | 6,172.0 | -5,068.4 | -54,083.6 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,658.8 | 26,524.9 | 1,133.9 | 3,478.9 | 30,003.8 | 2,345.0 | 87,298.1 |
| 2053 | Change | 11,645.6 | 8,589.3 | 3,056.3 | -2,317.9 | 6,271.4 | -5,374.2 | -59,457.8 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,697.2 | 27,554.8 | 1,142.4 | 3,575.6 | 31,130.5 | 2,433.3 | 89,732.7 |
| 2054 | Change | 12,067.3 | 8,909.8 | 3,157.5 | -2,544.6 | 6,365.2 | -5,702.1 | -65,159.9 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,748.3 | 28,600.1 | 1,148.3 | 3,676.2 | 32,276.3 | 2,528.0 | 92,259.9 |
| 2055 | Change | 12,500.7 | 9,241.4 | 3,259.3 | -2,785.8 | 6,455.6 | -6,045.1 | -71,205.0 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,930.3 | 29,686.8 | 1,243.5 | 3,783.0 | 33,469.9 | 2,539.6 | 94,800.0 |
| 2056 | Change | 13,020.7 | 9,590.0 | 3,430.7 | -3,045.2 | 6,544.9 | -6,475.9 | -77,680.8 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.73 | 21.65 | -1.92 | 3.89 | 25.55 | 5.81 | 109.37 |
| 2030 | Change | 2.26 | 1.96 | 0.30 | 0.00 | 1.96 | -0.30 | -0.09 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.62 | 22.66 | -0.04 | 4.01 | 26.68 | 4.05 | 109.32 |
| 2031 | Change | 5.09 | 3.06 | 2.02 | -0.04 | 3.02 | -2.07 | -2.15 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.14 | 23.46 | -0.32 | 4.11 | 27.56 | 4.43 | 109.66 |
| 2032 | Change | 5.60 | 3.85 | 1.75 | -0.11 | 3.73 | -1.87 | -3.94 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.47 | 25.15 | -0.68 | 4.17 | 29.32 | 4.85 | 110.38 |
| 2033 | Change | 6.95 | 5.08 | 1.86 | -0.18 | 4.90 | -2.05 | -5.84 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.16 | 26.21 | -0.05 | 4.21 | 30.42 | 4.26 | 110.47 |
| 2034 | Change | 8.65 | 6.42 | 2.22 | -0.26 | 6.16 | -2.49 | -8.12 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.25 | 0.09 | 4.23 | 32.48 | 4.14 | 110.44 |
| 2035 | Change | 10.79 | 8.85 | 1.95 | -0.34 | 8.50 | -2.29 | -10.11 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.85 | -0.80 | 4.28 | 34.13 | 5.08 | 111.35 |
| 2036 | Change | 11.44 | 10.00 | 1.44 | -0.41 | 9.59 | -1.86 | -11.60 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.96 | 29.98 | -0.01 | 4.30 | 34.28 | 4.31 | 111.52 |
| 2037 | Change | 12.29 | 10.13 | 2.17 | -0.50 | 9.63 | -2.66 | -13.84 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 30.08 | 0.06 | 4.32 | 34.39 | 4.26 | 111.66 |
| 2038 | Change | 12.40 | 10.17 | 2.23 | -0.59 | 9.59 | -2.82 | -16.15 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 30.10 | 0.22 | 4.33 | 34.43 | 4.11 | 111.68 |
| 2039 | Change | 12.52 | 10.16 | 2.36 | -0.68 | 9.48 | -3.04 | -18.61 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.93 | 0.68 | 4.33 | 34.26 | 3.65 | 111.26 |
| 2040 | Change | 12.74 | 9.98 | 2.76 | -0.79 | 9.19 | -3.55 | -21.48 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.76 | 29.97 | 0.79 | 4.33 | 34.30 | 3.54 | 110.75 |
| 2041 | Change | 12.82 | 9.97 | 2.85 | -0.90 | 9.07 | -3.76 | -24.45 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.91 | 30.08 | 0.84 | 4.33 | 34.40 | 3.49 | 110.24 |
| 2042 | Change | 12.91 | 9.96 | 2.94 | -1.03 | 8.94 | -3.97 | -27.54 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 30.11 | 1.05 | 4.32 | 34.43 | 3.27 | 109.53 |
| 2043 | Change | 13.08 | 9.94 | 3.14 | -1.16 | 8.78 | -4.30 | -30.84 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.27 | 30.18 | 1.09 | 4.30 | 34.48 | 3.21 | 108.80 |
| 2044 | Change | 13.15 | 9.95 | 3.20 | -1.29 | 8.66 | -4.50 | -34.23 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.22 | 1.18 | 4.28 | 34.49 | 3.09 | 108.02 |
| 2045 | Change | 13.22 | 9.93 | 3.29 | -1.43 | 8.49 | -4.73 | -37.74 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.52 | 30.26 | 1.26 | 4.26 | 34.52 | 2.99 | 107.21 |
| 2046 | Change | 13.28 | 9.91 | 3.37 | -1.58 | 8.33 | -4.95 | -41.36 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.69 | 30.30 | 1.40 | 4.23 | 34.52 | 2.83 | 106.29 |
| 2047 | Change | 13.40 | 9.88 | 3.52 | -1.73 | 8.15 | -5.26 | -45.16 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.35 | 1.41 | 4.19 | 34.54 | 2.78 | 105.36 |
| 2048 | Change | 13.42 | 9.87 | 3.55 | -1.89 | 7.98 | -5.44 | -49.03 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.40 | 1.42 | 4.15 | 34.55 | 2.73 | 104.44 |
| 2049 | Change | 13.44 | 9.85 | 3.59 | -2.04 | 7.81 | -5.63 | -52.96 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.46 | 1.41 | 4.12 | 34.58 | 2.71 | 103.55 |
| 2050 | Change | 13.46 | 9.87 | 3.59 | -2.20 | 7.67 | -5.79 | -56.93 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.58 | 1.37 | 4.09 | 34.66 | 2.72 | 102.72 |
| 2051 | Change | 13.48 | 9.91 | 3.57 | -2.36 | 7.55 | -5.93 | -60.91 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.70 | 1.31 | 4.06 | 34.76 | 2.75 | 101.96 |
| 2052 | Change | 13.49 | 9.93 | 3.56 | -2.53 | 7.41 | -6.08 | -64.92 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.75 | 1.31 | 4.03 | 34.79 | 2.72 | 101.21 |
| 2053 | Change | 13.50 | 9.96 | 3.54 | -2.69 | 7.27 | -6.23 | -68.93 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.86 | 1.28 | 4.00 | 34.86 | 2.73 | 100.49 |
| 2054 | Change | 13.51 | 9.98 | 3.54 | -2.85 | 7.13 | -6.39 | -72.97 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.18 | 30.94 | 1.24 | 3.98 | 34.92 | 2.73 | 99.81 |
| 2055 | Change | 13.52 | 10.00 | 3.53 | -3.01 | 6.98 | -6.54 | -77.03 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.32 | 31.02 | 1.30 | 3.95 | 34.98 | 2.65 | 99.07 |
| 2056 | Change | 13.61 | 10.02 | 3.59 | -3.18 | 6.84 | -6.77 | -81.18 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$556.3B** (positive here means a margin). The whole federal budget has the **$1,978.1B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `7c085e0e58b96087e6792aebfc29e10af53223aa34beb3e19ef4ef06c480a138`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
