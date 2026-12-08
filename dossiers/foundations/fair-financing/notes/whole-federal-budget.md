# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.87 trillion (3.46% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $2.03 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 110.0% of GDP in FY2040 and 95.3% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 115.1% and 107.9%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,579.9 | 6,901.9 |
| Primary spending | 10,806.3 | 16,132.5 | 5,326.2 |
| Primary balance (+ surplus) | -1,128.2 | 447.4 | 1,575.7 |
| Net interest | 2,772.2 | 2,321.7 | -450.6 |
| Total spending | 13,578.6 | 18,454.2 | 4,875.6 |
| Deficit (+ borrowing) | 3,900.5 | 1,874.2 | -2,026.3 |
| Public debt | 71,902.5 | 59,606.5 | -12,296.0 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,321.7B net interest − ($447.4B primary balance) = $1,874.2B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -615.8 |
| Add other primary effects and account reallocations (residual) | -959.9 |
| Add the change in net interest | -450.6 |
| Equals the plan’s overall deficit | 1,874.2 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 62.7 | -181.3 | 0.8 | 2,166.9 |
| 2031 | 2,375.4 | -33.7 | -772.6 | -17.1 | 1,552.0 |
| 2032 | 2,535.1 | -3.1 | -721.5 | -47.4 | 1,763.0 |
| 2033 | 2,882.7 | -128.8 | -690.3 | -79.3 | 1,984.3 |
| 2034 | 2,927.2 | -218.6 | -787.2 | -118.5 | 1,803.0 |
| 2035 | 2,894.9 | -248.3 | -693.5 | -161.8 | 1,791.3 |
| 2036 | 3,238.9 | 41.2 | -784.1 | -202.1 | 2,293.9 |
| 2037 | 3,380.2 | -302.5 | -818.1 | -253.5 | 2,006.1 |
| 2038 | 3,558.3 | -339.4 | -855.7 | -311.5 | 2,051.7 |
| 2039 | 3,729.9 | -403.6 | -904.8 | -375.6 | 2,045.9 |
| 2040 | 3,900.5 | -615.8 | -959.9 | -450.6 | 1,874.2 |
| 2041 | 4,102.4 | -677.3 | -1,008.4 | -537.1 | 1,879.5 |
| 2042 | 4,353.0 | -742.8 | -1,058.3 | -633.7 | 1,918.2 |
| 2043 | 4,580.3 | -812.3 | -1,173.1 | -740.3 | 1,854.6 |
| 2044 | 4,834.5 | -873.4 | -1,225.0 | -856.5 | 1,879.6 |
| 2045 | 5,090.3 | -937.7 | -1,297.5 | -982.9 | 1,872.2 |
| 2046 | 5,357.8 | -1,007.2 | -1,360.4 | -1,121.7 | 1,868.5 |
| 2047 | 5,651.7 | -1,076.8 | -1,485.3 | -1,272.1 | 1,817.6 |
| 2048 | 5,950.8 | -1,142.4 | -1,532.1 | -1,434.4 | 1,842.0 |
| 2049 | 6,278.2 | -1,209.6 | -1,590.6 | -1,607.7 | 1,870.2 |
| 2050 | 6,602.8 | -1,261.5 | -1,634.7 | -1,793.8 | 1,912.9 |
| 2051 | 6,967.2 | -1,305.3 | -1,680.8 | -1,992.6 | 1,988.4 |
| 2052 | 7,359.8 | -1,352.5 | -1,727.2 | -2,204.4 | 2,075.7 |
| 2053 | 7,719.2 | -1,402.9 | -1,773.1 | -2,427.2 | 2,116.0 |
| 2054 | 8,135.4 | -1,457.8 | -1,823.8 | -2,663.6 | 2,190.2 |
| 2055 | 8,573.0 | -1,509.8 | -1,878.2 | -2,915.0 | 2,270.1 |
| 2056 | 9,015.5 | -1,571.2 | -1,992.9 | -3,185.4 | 2,266.0 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 110.0% of GDP in FY2040 and 95.3% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 115.1% of GDP in FY2040 and 107.9% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 114.6% of GDP in FY2040 and 107.0% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.3 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.11 | 109.7 |
| 2031 | 109.2 | 176.5 | 107.4 | 400.3 | 404.7 | 110.3 | 4.74 | 110.3 |
| 2035 | 110.0 | 214.8 | -82.8 | 1,251.2 | 1,380.9 | 113.0 | 4.38 | 112.7 |
| 2040 | 110.0 | 221.3 | -0.0 | 2,233.4 | 2,741.2 | 115.1 | 4.05 | 114.6 |
| 2045 | 106.0 | 324.0 | -0.6 | 3,624.2 | 4,841.4 | 113.5 | 3.64 | 112.9 |
| 2050 | 100.8 | 333.7 | 40.1 | 5,529.8 | 7,977.7 | 111.1 | 3.33 | 110.2 |
| 2056 | 95.3 | 207.3 | 44.9 | 7,180.7 | 11,995.3 | 107.9 | 3.11 | 107.0 |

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
| 2031 | Booked plan | 8,782.2 | 8,776.7 | 5.5 | 1,557.5 | 10,334.2 | 1,552.0 | 42,401.6 |
| 2031 | Change | 1,976.2 | 1,169.9 | 806.3 | -17.1 | 1,152.8 | -823.4 | -861.7 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,321.1 | 9,431.4 | -110.2 | 1,652.8 | 11,084.2 | 1,763.0 | 44,119.4 |
| 2032 | Change | 2,257.4 | 1,532.7 | 724.6 | -47.4 | 1,485.3 | -772.0 | -1,633.7 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,228.6 | 10,474.2 | -245.6 | 1,738.6 | 12,212.8 | 1,984.3 | 46,044.6 |
| 2033 | Change | 2,905.5 | 2,086.4 | 819.1 | -79.3 | 2,007.1 | -898.4 | -2,532.2 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,349.9 | 11,329.8 | 20.1 | 1,823.1 | 13,152.9 | 1,803.0 | 47,778.7 |
| 2034 | Change | 3,751.9 | 2,746.1 | 1,005.8 | -118.5 | 2,627.7 | -1,124.3 | -3,656.4 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,757.7 | 12,649.4 | 108.3 | 1,899.6 | 14,549.0 | 1,791.3 | 49,500.4 |
| 2035 | Change | 4,859.5 | 3,917.6 | 941.9 | -161.8 | 3,755.9 | -1,103.6 | -4,760.1 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,571.5 | 13,876.1 | -304.6 | 1,989.3 | 15,865.4 | 2,293.9 | 51,728.0 |
| 2036 | Change | 5,347.2 | 4,604.3 | 742.9 | -202.1 | 4,402.2 | -945.0 | -5,705.0 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,526.8 | 14,461.2 | 65.6 | 2,071.8 | 16,533.0 | 2,006.1 | 53,684.9 |
| 2037 | Change | 5,960.9 | 4,840.3 | 1,120.6 | -253.5 | 4,586.8 | -1,374.1 | -7,079.1 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,161.1 | 15,057.2 | 103.9 | 2,155.6 | 17,212.8 | 2,051.7 | 55,704.1 |
| 2038 | Change | 6,240.6 | 5,045.6 | 1,195.1 | -311.5 | 4,734.0 | -1,506.6 | -8,585.7 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,831.6 | 15,638.2 | 193.5 | 2,239.4 | 17,877.6 | 2,045.9 | 57,732.5 |
| 2039 | Change | 6,537.6 | 5,229.3 | 1,308.4 | -375.6 | 4,853.7 | -1,684.0 | -10,269.7 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,579.9 | 16,132.5 | 447.4 | 2,321.7 | 18,454.2 | 1,874.2 | 59,606.5 |
| 2040 | Change | 6,901.9 | 5,326.2 | 1,575.7 | -450.6 | 4,875.6 | -2,026.3 | -12,296.0 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,295.0 | 16,770.4 | 524.5 | 2,404.0 | 19,174.4 | 1,879.5 | 61,487.6 |
| 2041 | Change | 7,210.7 | 5,525.0 | 1,685.8 | -537.1 | 4,987.9 | -2,222.9 | -14,518.9 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,032.3 | 17,459.4 | 573.0 | 2,491.2 | 19,950.5 | 1,918.2 | 63,405.5 |
| 2042 | Change | 7,530.6 | 5,729.6 | 1,801.0 | -633.7 | 5,095.9 | -2,434.8 | -16,953.6 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,855.8 | 18,134.6 | 721.2 | 2,575.8 | 20,710.4 | 1,854.6 | 65,260.8 |
| 2043 | Change | 7,917.8 | 5,932.4 | 1,985.4 | -740.3 | 5,192.1 | -2,725.7 | -19,679.3 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,632.1 | 18,856.9 | 775.3 | 2,654.8 | 21,511.7 | 1,879.6 | 67,139.9 |
| 2044 | Change | 8,256.3 | 6,157.8 | 2,098.5 | -856.5 | 5,301.3 | -2,955.0 | -22,634.3 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,436.7 | 19,575.4 | 861.3 | 2,733.5 | 22,308.8 | 1,872.2 | 69,011.7 |
| 2045 | Change | 8,606.0 | 6,370.7 | 2,235.2 | -982.9 | 5,387.9 | -3,218.1 | -25,852.4 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,268.1 | 20,321.1 | 947.0 | 2,815.5 | 23,136.6 | 1,868.5 | 70,880.6 |
| 2046 | Change | 8,959.4 | 6,591.8 | 2,367.6 | -1,121.7 | 5,470.1 | -3,489.3 | -29,341.7 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,158.6 | 21,084.0 | 1,074.6 | 2,892.2 | 23,976.2 | 1,817.6 | 72,699.6 |
| 2047 | Change | 9,370.4 | 6,808.3 | 2,562.1 | -1,272.1 | 5,536.2 | -3,834.2 | -33,175.8 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,010.8 | 21,886.2 | 1,124.6 | 2,966.6 | 24,852.8 | 1,842.0 | 74,542.4 |
| 2048 | Change | 9,723.3 | 7,048.9 | 2,674.5 | -1,434.4 | 5,614.5 | -4,108.8 | -37,284.7 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,875.6 | 22,704.9 | 1,170.7 | 3,040.9 | 25,745.7 | 1,870.2 | 76,413.1 |
| 2049 | Change | 10,089.6 | 7,289.3 | 2,800.3 | -1,607.7 | 5,681.6 | -4,408.0 | -41,692.7 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,769.2 | 23,563.9 | 1,205.3 | 3,118.2 | 26,682.0 | 1,912.9 | 78,326.1 |
| 2050 | Change | 10,464.0 | 7,567.8 | 2,896.1 | -1,793.8 | 5,774.0 | -4,689.9 | -46,382.6 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,705.2 | 24,494.8 | 1,210.4 | 3,198.8 | 27,693.6 | 1,988.4 | 80,313.8 |
| 2051 | Change | 10,849.6 | 7,863.5 | 2,986.1 | -1,992.6 | 5,870.9 | -4,978.7 | -51,361.3 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,671.7 | 25,463.8 | 1,207.8 | 3,283.6 | 28,747.4 | 2,075.7 | 82,389.1 |
| 2052 | Change | 11,242.6 | 8,162.8 | 3,079.7 | -2,204.4 | 5,958.4 | -5,284.1 | -56,645.5 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,661.0 | 26,407.4 | 1,253.6 | 3,369.6 | 29,777.1 | 2,116.0 | 84,507.2 |
| 2053 | Change | 11,647.8 | 8,471.8 | 3,176.0 | -2,427.2 | 6,044.6 | -5,603.2 | -62,248.7 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,699.5 | 27,433.0 | 1,266.5 | 3,456.7 | 30,889.7 | 2,190.2 | 86,698.8 |
| 2054 | Change | 12,069.6 | 8,788.0 | 3,281.6 | -2,663.6 | 6,124.4 | -5,945.2 | -68,193.8 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,750.7 | 28,473.8 | 1,276.9 | 3,547.0 | 32,020.8 | 2,270.1 | 88,968.1 |
| 2055 | Change | 12,503.1 | 9,115.1 | 3,387.9 | -2,915.0 | 6,200.1 | -6,303.0 | -74,496.8 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,932.7 | 29,555.9 | 1,376.8 | 3,642.8 | 33,198.7 | 2,266.0 | 91,234.5 |
| 2056 | Change | 13,023.2 | 9,459.1 | 3,564.1 | -3,185.4 | 6,273.7 | -6,749.5 | -81,246.3 |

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
| 2033 | Booked plan | 24.47 | 25.06 | -0.59 | 4.16 | 29.22 | 4.75 | 110.17 |
| 2033 | Change | 6.95 | 4.99 | 1.96 | -0.19 | 4.80 | -2.15 | -6.06 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.17 | 26.12 | 0.05 | 4.20 | 30.32 | 4.16 | 110.16 |
| 2034 | Change | 8.65 | 6.33 | 2.32 | -0.27 | 6.06 | -2.59 | -8.43 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.10 | 0.24 | 4.22 | 32.32 | 3.98 | 109.97 |
| 2035 | Change | 10.80 | 8.70 | 2.09 | -0.36 | 8.34 | -2.45 | -10.58 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.71 | -0.65 | 4.26 | 33.96 | 4.91 | 110.74 |
| 2036 | Change | 11.45 | 9.86 | 1.59 | -0.43 | 9.42 | -2.02 | -12.21 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.97 | 29.83 | 0.14 | 4.27 | 34.11 | 4.14 | 110.75 |
| 2037 | Change | 12.30 | 9.99 | 2.31 | -0.52 | 9.46 | -2.83 | -14.60 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 29.93 | 0.21 | 4.29 | 34.22 | 4.08 | 110.74 |
| 2038 | Change | 12.41 | 10.03 | 2.38 | -0.62 | 9.41 | -3.00 | -17.07 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 29.96 | 0.37 | 4.29 | 34.25 | 3.92 | 110.61 |
| 2039 | Change | 12.53 | 10.02 | 2.51 | -0.72 | 9.30 | -3.23 | -19.68 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.78 | 0.83 | 4.29 | 34.07 | 3.46 | 110.04 |
| 2040 | Change | 12.74 | 9.83 | 2.91 | -0.83 | 9.00 | -3.74 | -22.70 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.77 | 29.83 | 0.93 | 4.28 | 34.11 | 3.34 | 109.38 |
| 2041 | Change | 12.83 | 9.83 | 3.00 | -0.96 | 8.87 | -3.95 | -25.83 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.92 | 29.93 | 0.98 | 4.27 | 34.21 | 3.29 | 108.71 |
| 2042 | Change | 12.91 | 9.82 | 3.09 | -1.09 | 8.74 | -4.17 | -29.07 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 29.97 | 1.19 | 4.26 | 34.23 | 3.06 | 107.85 |
| 2043 | Change | 13.09 | 9.80 | 3.28 | -1.22 | 8.58 | -4.50 | -32.52 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.28 | 30.04 | 1.24 | 4.23 | 34.27 | 2.99 | 106.97 |
| 2044 | Change | 13.15 | 9.81 | 3.34 | -1.36 | 8.45 | -4.71 | -36.06 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.08 | 1.32 | 4.20 | 34.28 | 2.88 | 106.03 |
| 2045 | Change | 13.22 | 9.79 | 3.43 | -1.51 | 8.28 | -4.94 | -39.72 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.53 | 30.12 | 1.40 | 4.17 | 34.30 | 2.77 | 105.07 |
| 2046 | Change | 13.28 | 9.77 | 3.51 | -1.66 | 8.11 | -5.17 | -43.50 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.70 | 30.16 | 1.54 | 4.14 | 34.30 | 2.60 | 103.99 |
| 2047 | Change | 13.40 | 9.74 | 3.67 | -1.82 | 7.92 | -5.48 | -47.46 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.22 | 1.55 | 4.10 | 34.31 | 2.54 | 102.92 |
| 2048 | Change | 13.42 | 9.73 | 3.69 | -1.98 | 7.75 | -5.67 | -51.48 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.26 | 1.56 | 4.05 | 34.31 | 2.49 | 101.84 |
| 2049 | Change | 13.45 | 9.71 | 3.73 | -2.14 | 7.57 | -5.87 | -55.57 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.32 | 1.55 | 4.01 | 34.33 | 2.46 | 100.79 |
| 2050 | Change | 13.47 | 9.74 | 3.73 | -2.31 | 7.43 | -6.04 | -59.69 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.44 | 1.50 | 3.98 | 34.42 | 2.47 | 99.81 |
| 2051 | Change | 13.48 | 9.77 | 3.71 | -2.48 | 7.30 | -6.19 | -63.83 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.56 | 1.45 | 3.94 | 34.50 | 2.49 | 98.89 |
| 2052 | Change | 13.49 | 9.80 | 3.70 | -2.65 | 7.15 | -6.34 | -67.99 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.62 | 1.45 | 3.91 | 34.52 | 2.45 | 97.97 |
| 2053 | Change | 13.50 | 9.82 | 3.68 | -2.81 | 7.01 | -6.50 | -72.17 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.72 | 1.42 | 3.87 | 34.59 | 2.45 | 97.10 |
| 2054 | Change | 13.52 | 9.84 | 3.68 | -2.98 | 6.86 | -6.66 | -76.37 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.19 | 30.80 | 1.38 | 3.84 | 34.64 | 2.46 | 96.25 |
| 2055 | Change | 13.53 | 9.86 | 3.67 | -3.15 | 6.71 | -6.82 | -80.59 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.33 | 30.89 | 1.44 | 3.81 | 34.69 | 2.37 | 95.34 |
| 2056 | Change | 13.61 | 9.89 | 3.72 | -3.33 | 6.56 | -7.05 | -84.91 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$615.8B** (positive here means a margin). The whole federal budget has the **$1,874.2B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `d34228c1cea1a8ca9033d570e0115b676048948f899f9cdea461747d4847d464`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
