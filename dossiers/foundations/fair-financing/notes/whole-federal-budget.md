# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.96 trillion (3.62% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.94 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.0% of GDP in FY2040 and 98.7% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 116.0% and 111.2%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,579.9 | 6,901.9 |
| Primary spending | 10,806.3 | 16,202.5 | 5,396.2 |
| Primary balance (+ surplus) | -1,128.2 | 377.4 | 1,505.6 |
| Net interest | 2,772.2 | 2,339.8 | -432.5 |
| Total spending | 13,578.6 | 18,542.3 | 4,963.8 |
| Deficit (+ borrowing) | 3,900.5 | 1,962.4 | -1,938.1 |
| Public debt | 71,902.5 | 60,104.8 | -11,797.7 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,339.8B net interest − ($377.4B primary balance) = $1,962.4B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -594.0 |
| Add other primary effects and account reallocations (residual) | -911.6 |
| Add the change in net interest | -432.5 |
| Equals the plan’s overall deficit | 1,962.4 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 62.7 | -181.3 | 0.8 | 2,166.9 |
| 2031 | 2,375.4 | -33.6 | -772.6 | -17.1 | 1,552.1 |
| 2032 | 2,535.1 | -2.9 | -721.5 | -47.4 | 1,763.2 |
| 2033 | 2,882.7 | -99.7 | -690.3 | -78.7 | 2,013.9 |
| 2034 | 2,927.2 | -204.0 | -761.5 | -116.5 | 1,845.1 |
| 2035 | 2,894.9 | -233.9 | -661.0 | -158.0 | 1,842.0 |
| 2036 | 3,238.9 | 58.2 | -745.7 | -196.2 | 2,355.2 |
| 2037 | 3,380.2 | -284.0 | -776.5 | -244.8 | 2,074.9 |
| 2038 | 3,558.3 | -319.6 | -811.4 | -300.0 | 2,127.3 |
| 2039 | 3,729.9 | -382.9 | -858.6 | -360.9 | 2,127.6 |
| 2040 | 3,900.5 | -594.0 | -911.6 | -432.5 | 1,962.4 |
| 2041 | 4,102.4 | -654.6 | -958.0 | -515.3 | 1,974.5 |
| 2042 | 4,353.0 | -719.0 | -1,005.5 | -607.8 | 2,020.7 |
| 2043 | 4,580.3 | -787.4 | -1,118.0 | -709.9 | 1,964.9 |
| 2044 | 4,834.5 | -847.5 | -1,167.4 | -821.5 | 1,998.2 |
| 2045 | 5,090.3 | -910.6 | -1,237.2 | -942.8 | 1,999.7 |
| 2046 | 5,357.8 | -978.9 | -1,297.5 | -1,076.2 | 2,005.3 |
| 2047 | 5,651.7 | -1,047.3 | -1,419.6 | -1,220.7 | 1,964.2 |
| 2048 | 5,950.8 | -1,111.6 | -1,463.5 | -1,376.8 | 1,999.0 |
| 2049 | 6,278.2 | -1,177.4 | -1,519.0 | -1,543.5 | 2,038.2 |
| 2050 | 6,602.8 | -1,228.0 | -1,560.0 | -1,722.5 | 2,092.3 |
| 2051 | 6,967.2 | -1,270.4 | -1,603.1 | -1,913.7 | 2,180.0 |
| 2052 | 7,359.8 | -1,316.1 | -1,646.2 | -2,117.3 | 2,280.2 |
| 2053 | 7,719.2 | -1,365.1 | -1,688.7 | -2,331.4 | 2,334.0 |
| 2054 | 8,135.4 | -1,418.4 | -1,735.9 | -2,558.6 | 2,422.5 |
| 2055 | 8,573.0 | -1,468.7 | -1,786.6 | -2,800.2 | 2,517.5 |
| 2056 | 9,015.5 | -1,528.5 | -1,897.5 | -3,060.0 | 2,529.5 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.0% of GDP in FY2040 and 98.7% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 116.0% of GDP in FY2040 and 111.2% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 115.5% of GDP in FY2040 and 110.4% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.3 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.11 | 109.7 |
| 2031 | 109.2 | 176.5 | 107.4 | 400.3 | 404.7 | 110.3 | 4.74 | 110.3 |
| 2035 | 110.2 | 214.8 | -82.8 | 1,251.2 | 1,381.0 | 113.3 | 4.49 | 113.0 |
| 2040 | 111.0 | 221.3 | -0.0 | 2,233.4 | 2,741.5 | 116.0 | 4.21 | 115.5 |
| 2045 | 107.6 | 324.0 | -0.6 | 3,624.2 | 4,842.4 | 115.1 | 3.84 | 114.6 |
| 2050 | 103.2 | 333.7 | 40.1 | 5,529.8 | 7,980.3 | 113.4 | 3.56 | 112.6 |
| 2056 | 98.7 | 207.3 | 44.9 | 7,180.7 | 12,001.9 | 111.2 | 3.39 | 110.4 |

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
| 2030 | Booked plan | 7,380.9 | 8,092.3 | -711.4 | 1,455.6 | 9,547.9 | 2,166.9 | 40,886.6 |
| 2030 | Change | 847.1 | 728.5 | 118.6 | 0.8 | 729.3 | -117.8 | -38.3 |
| 2031 | Current law | 6,806.0 | 7,606.8 | -800.8 | 1,574.6 | 9,181.5 | 2,375.4 | 43,263.3 |
| 2031 | Booked plan | 8,782.2 | 8,776.8 | 5.4 | 1,557.5 | 10,334.3 | 1,552.1 | 42,401.7 |
| 2031 | Change | 1,976.2 | 1,169.9 | 806.2 | -17.1 | 1,152.8 | -823.3 | -861.6 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,321.1 | 9,431.5 | -110.4 | 1,652.8 | 11,084.3 | 1,763.2 | 44,119.6 |
| 2032 | Change | 2,257.4 | 1,532.9 | 724.5 | -47.4 | 1,485.4 | -771.9 | -1,633.5 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,228.6 | 10,503.3 | -274.7 | 1,739.2 | 12,242.5 | 2,013.9 | 46,074.5 |
| 2033 | Change | 2,905.5 | 2,115.5 | 790.0 | -78.7 | 2,036.8 | -868.7 | -2,502.3 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,349.9 | 11,370.0 | -20.1 | 1,825.0 | 13,195.1 | 1,845.1 | 47,850.8 |
| 2034 | Change | 3,751.9 | 2,786.4 | 965.6 | -116.5 | 2,669.8 | -1,082.1 | -3,584.4 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,757.7 | 12,696.4 | 61.3 | 1,903.3 | 14,599.7 | 1,842.0 | 49,623.1 |
| 2035 | Change | 4,859.5 | 3,964.5 | 894.9 | -158.0 | 3,806.5 | -1,052.9 | -4,637.3 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,571.5 | 13,931.5 | -360.0 | 1,995.2 | 15,926.8 | 2,355.2 | 51,912.1 |
| 2036 | Change | 5,347.2 | 4,659.7 | 687.5 | -196.2 | 4,463.5 | -883.7 | -5,521.0 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,526.8 | 14,521.3 | 5.5 | 2,080.4 | 16,601.8 | 2,074.9 | 53,937.8 |
| 2037 | Change | 5,960.9 | 4,900.4 | 1,060.5 | -244.8 | 4,655.6 | -1,305.3 | -6,826.3 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,161.1 | 15,121.2 | 39.9 | 2,167.2 | 17,288.4 | 2,127.3 | 56,032.5 |
| 2038 | Change | 6,240.6 | 5,109.6 | 1,131.1 | -300.0 | 4,809.6 | -1,431.0 | -8,257.3 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,831.6 | 15,705.1 | 126.5 | 2,254.1 | 17,959.2 | 2,127.6 | 58,142.6 |
| 2039 | Change | 6,537.6 | 5,296.2 | 1,241.4 | -360.9 | 4,935.3 | -1,602.3 | -9,859.6 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,579.9 | 16,202.5 | 377.4 | 2,339.8 | 18,542.3 | 1,962.4 | 60,104.8 |
| 2040 | Change | 6,901.9 | 5,396.2 | 1,505.6 | -432.5 | 4,963.8 | -1,938.1 | -11,797.7 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,295.0 | 16,843.6 | 451.3 | 2,425.9 | 19,269.5 | 1,974.5 | 62,080.9 |
| 2041 | Change | 7,210.7 | 5,598.2 | 1,612.6 | -515.3 | 5,082.9 | -2,127.8 | -13,925.5 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,032.3 | 17,535.9 | 496.5 | 2,517.1 | 20,053.0 | 2,020.7 | 64,101.3 |
| 2042 | Change | 7,530.6 | 5,806.1 | 1,724.5 | -607.8 | 5,198.4 | -2,332.3 | -16,257.8 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,855.8 | 18,214.6 | 641.2 | 2,606.1 | 20,820.8 | 1,964.9 | 66,067.0 |
| 2043 | Change | 7,917.8 | 6,012.4 | 1,905.4 | -709.9 | 5,302.5 | -2,615.3 | -18,873.1 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,632.1 | 18,940.5 | 691.6 | 2,689.8 | 21,630.3 | 1,998.2 | 68,064.7 |
| 2044 | Change | 8,256.3 | 6,241.5 | 2,014.9 | -821.5 | 5,420.0 | -2,836.3 | -21,709.5 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,436.7 | 19,662.8 | 773.9 | 2,773.6 | 22,436.3 | 1,999.7 | 70,064.1 |
| 2045 | Change | 8,606.0 | 6,458.1 | 2,147.8 | -942.8 | 5,515.4 | -3,090.6 | -24,800.1 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,268.1 | 20,412.3 | 855.8 | 2,861.1 | 23,273.4 | 2,005.3 | 72,069.7 |
| 2046 | Change | 8,959.4 | 6,683.0 | 2,276.4 | -1,076.2 | 5,606.9 | -3,352.5 | -28,152.6 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,158.6 | 21,179.2 | 979.4 | 2,943.6 | 24,122.8 | 1,964.2 | 74,035.3 |
| 2047 | Change | 9,370.4 | 6,903.5 | 2,466.9 | -1,220.7 | 5,682.8 | -3,687.6 | -31,840.2 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,010.8 | 21,985.6 | 1,025.2 | 3,024.2 | 25,009.7 | 1,999.0 | 76,035.1 |
| 2048 | Change | 9,723.3 | 7,148.3 | 2,575.1 | -1,376.8 | 5,771.5 | -3,951.8 | -35,792.0 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,875.6 | 22,808.7 | 1,066.9 | 3,105.1 | 25,913.8 | 2,038.2 | 78,073.8 |
| 2049 | Change | 10,089.6 | 7,393.2 | 2,696.4 | -1,543.5 | 5,849.6 | -4,240.0 | -40,032.0 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,769.2 | 23,672.0 | 1,097.2 | 3,189.5 | 26,861.5 | 2,092.3 | 80,166.2 |
| 2050 | Change | 10,464.0 | 7,676.0 | 2,788.0 | -1,722.5 | 5,953.5 | -4,510.5 | -44,542.5 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,705.2 | 24,607.5 | 1,097.7 | 3,277.7 | 27,885.2 | 2,180.0 | 82,345.5 |
| 2051 | Change | 10,849.6 | 7,976.1 | 2,873.5 | -1,913.7 | 6,062.5 | -4,787.1 | -49,329.6 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,671.7 | 25,581.2 | 1,090.5 | 3,370.7 | 28,951.8 | 2,280.2 | 84,625.3 |
| 2052 | Change | 11,242.6 | 8,280.2 | 2,962.4 | -2,117.3 | 6,162.9 | -5,079.7 | -54,409.3 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,661.0 | 26,529.7 | 1,131.4 | 3,465.4 | 29,995.1 | 2,334.0 | 86,961.4 |
| 2053 | Change | 11,647.8 | 8,594.0 | 3,053.8 | -2,331.4 | 6,262.6 | -5,385.2 | -59,794.4 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,699.5 | 27,560.4 | 1,139.2 | 3,561.7 | 31,122.0 | 2,422.5 | 89,385.3 |
| 2054 | Change | 12,069.6 | 8,915.3 | 3,154.3 | -2,558.6 | 6,356.7 | -5,712.9 | -65,507.3 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,750.7 | 28,606.4 | 1,144.3 | 3,661.8 | 32,268.3 | 2,517.5 | 91,902.1 |
| 2055 | Change | 12,503.1 | 9,247.8 | 3,255.3 | -2,800.2 | 6,447.6 | -6,055.5 | -71,562.8 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,932.7 | 29,694.1 | 1,238.7 | 3,768.2 | 33,462.3 | 2,529.5 | 94,432.0 |
| 2056 | Change | 13,023.2 | 9,597.2 | 3,426.0 | -3,060.0 | 6,537.2 | -6,486.0 | -78,048.8 |

## Every year, percent of GDP (change rows: percentage points)

| FY | Case | Revenue | Primary spending | Primary balance (+ surplus) | Net interest | Total spending | Deficit (+ borrowing) | Public debt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | Current law | 17.39 | 19.48 | -2.09 | 3.73 | 23.21 | 5.83 | 107.37 |
| 2029 | Booked plan | 17.94 | 20.26 | -2.31 | 3.74 | 23.99 | 6.05 | 107.59 |
| 2029 | Change | 0.56 | 0.77 | -0.22 | 0.00 | 0.78 | 0.22 | 0.22 |
| 2030 | Current law | 17.47 | 19.69 | -2.22 | 3.89 | 23.58 | 6.11 | 109.45 |
| 2030 | Booked plan | 19.74 | 21.64 | -1.90 | 3.89 | 25.54 | 5.80 | 109.35 |
| 2030 | Change | 2.27 | 1.95 | 0.32 | 0.00 | 1.95 | -0.32 | -0.10 |
| 2031 | Current law | 17.54 | 19.60 | -2.06 | 4.06 | 23.66 | 6.12 | 111.47 |
| 2031 | Booked plan | 22.63 | 22.61 | 0.01 | 4.01 | 26.63 | 4.00 | 109.25 |
| 2031 | Change | 5.09 | 3.01 | 2.08 | -0.04 | 2.97 | -2.12 | -2.22 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.14 | 23.42 | -0.27 | 4.10 | 27.52 | 4.38 | 109.54 |
| 2032 | Change | 5.60 | 3.81 | 1.80 | -0.12 | 3.69 | -1.92 | -4.06 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.47 | 25.13 | -0.66 | 4.16 | 29.29 | 4.82 | 110.24 |
| 2033 | Change | 6.95 | 5.06 | 1.89 | -0.19 | 4.87 | -2.08 | -5.99 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.17 | 26.21 | -0.05 | 4.21 | 30.42 | 4.25 | 110.32 |
| 2034 | Change | 8.65 | 6.42 | 2.23 | -0.27 | 6.16 | -2.49 | -8.26 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.21 | 0.14 | 4.23 | 32.44 | 4.09 | 110.25 |
| 2035 | Change | 10.80 | 8.81 | 1.99 | -0.35 | 8.46 | -2.34 | -10.30 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.82 | -0.77 | 4.27 | 34.10 | 5.04 | 111.13 |
| 2036 | Change | 11.45 | 9.98 | 1.47 | -0.42 | 9.56 | -1.89 | -11.82 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.97 | 29.96 | 0.01 | 4.29 | 34.25 | 4.28 | 111.27 |
| 2037 | Change | 12.30 | 10.11 | 2.19 | -0.51 | 9.60 | -2.69 | -14.08 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 30.06 | 0.08 | 4.31 | 34.37 | 4.23 | 111.39 |
| 2038 | Change | 12.41 | 10.16 | 2.25 | -0.60 | 9.56 | -2.84 | -16.42 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 30.09 | 0.24 | 4.32 | 34.41 | 4.08 | 111.39 |
| 2039 | Change | 12.53 | 10.15 | 2.38 | -0.69 | 9.46 | -3.07 | -18.89 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.91 | 0.70 | 4.32 | 34.23 | 3.62 | 110.96 |
| 2040 | Change | 12.74 | 9.96 | 2.78 | -0.80 | 9.16 | -3.58 | -21.78 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.77 | 29.96 | 0.80 | 4.32 | 34.28 | 3.51 | 110.43 |
| 2041 | Change | 12.83 | 9.96 | 2.87 | -0.92 | 9.04 | -3.79 | -24.77 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.92 | 30.07 | 0.85 | 4.32 | 34.38 | 3.46 | 109.90 |
| 2042 | Change | 12.91 | 9.95 | 2.96 | -1.04 | 8.91 | -4.00 | -27.87 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 30.10 | 1.06 | 4.31 | 34.41 | 3.25 | 109.19 |
| 2043 | Change | 13.09 | 9.94 | 3.15 | -1.17 | 8.76 | -4.32 | -31.19 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.28 | 30.18 | 1.10 | 4.29 | 34.46 | 3.18 | 108.44 |
| 2044 | Change | 13.15 | 9.94 | 3.21 | -1.31 | 8.64 | -4.52 | -34.59 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.21 | 1.19 | 4.26 | 34.47 | 3.07 | 107.65 |
| 2045 | Change | 13.22 | 9.92 | 3.30 | -1.45 | 8.47 | -4.75 | -38.10 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.53 | 30.26 | 1.27 | 4.24 | 34.50 | 2.97 | 106.83 |
| 2046 | Change | 13.28 | 9.91 | 3.37 | -1.60 | 8.31 | -4.97 | -41.73 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.70 | 30.30 | 1.40 | 4.21 | 34.51 | 2.81 | 105.91 |
| 2047 | Change | 13.40 | 9.88 | 3.53 | -1.75 | 8.13 | -5.27 | -45.55 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.35 | 1.42 | 4.18 | 34.53 | 2.76 | 104.98 |
| 2048 | Change | 13.42 | 9.87 | 3.56 | -1.90 | 7.97 | -5.46 | -49.42 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.40 | 1.42 | 4.14 | 34.54 | 2.72 | 104.05 |
| 2049 | Change | 13.45 | 9.85 | 3.59 | -2.06 | 7.80 | -5.65 | -53.35 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.46 | 1.41 | 4.10 | 34.57 | 2.69 | 103.16 |
| 2050 | Change | 13.47 | 9.88 | 3.59 | -2.22 | 7.66 | -5.80 | -57.32 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.58 | 1.36 | 4.07 | 34.65 | 2.71 | 102.33 |
| 2051 | Change | 13.48 | 9.91 | 3.57 | -2.38 | 7.53 | -5.95 | -61.30 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.70 | 1.31 | 4.05 | 34.75 | 2.74 | 101.57 |
| 2052 | Change | 13.49 | 9.94 | 3.56 | -2.54 | 7.40 | -6.10 | -65.31 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.76 | 1.31 | 4.02 | 34.78 | 2.71 | 100.82 |
| 2053 | Change | 13.50 | 9.96 | 3.54 | -2.70 | 7.26 | -6.24 | -69.32 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.87 | 1.28 | 3.99 | 34.85 | 2.71 | 100.10 |
| 2054 | Change | 13.52 | 9.98 | 3.53 | -2.87 | 7.12 | -6.40 | -73.36 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.19 | 30.95 | 1.24 | 3.96 | 34.91 | 2.72 | 99.42 |
| 2055 | Change | 13.53 | 10.00 | 3.52 | -3.03 | 6.98 | -6.55 | -77.42 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.33 | 31.03 | 1.29 | 3.94 | 34.97 | 2.64 | 98.69 |
| 2056 | Change | 13.61 | 10.03 | 3.58 | -3.20 | 6.83 | -6.78 | -81.56 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$594.0B** (positive here means a margin). The whole federal budget has the **$1,962.4B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `2d9e4af55a54cf9db582797826510527d88c58b2ffaf93fd42232b39ce078c56`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
