# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.88 trillion (3.46% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $2.02 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 110.1% of GDP in FY2040 and 95.4% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 115.1% and 107.9%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,579.9 | 6,901.9 |
| Primary spending | 10,806.3 | 16,133.6 | 5,327.3 |
| Primary balance (+ surplus) | -1,128.2 | 446.4 | 1,574.6 |
| Net interest | 2,772.2 | 2,321.9 | -450.4 |
| Total spending | 13,578.6 | 18,455.4 | 4,876.9 |
| Deficit (+ borrowing) | 3,900.5 | 1,875.5 | -2,025.0 |
| Public debt | 71,902.5 | 59,612.2 | -12,290.2 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,321.9B net interest − ($446.4B primary balance) = $1,875.5B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -614.7 |
| Add other primary effects and account reallocations (residual) | -959.9 |
| Add the change in net interest | -450.4 |
| Equals the plan’s overall deficit | 1,875.5 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 62.7 | -181.3 | 0.8 | 2,166.9 |
| 2031 | 2,375.4 | -33.6 | -772.6 | -17.1 | 1,552.1 |
| 2032 | 2,535.1 | -3.0 | -721.5 | -47.4 | 1,763.1 |
| 2033 | 2,882.7 | -128.6 | -690.3 | -79.3 | 1,984.5 |
| 2034 | 2,927.2 | -218.3 | -787.2 | -118.5 | 1,803.3 |
| 2035 | 2,894.9 | -247.9 | -693.5 | -161.7 | 1,791.7 |
| 2036 | 3,238.9 | 41.8 | -784.1 | -202.1 | 2,294.5 |
| 2037 | 3,380.2 | -301.8 | -818.1 | -253.4 | 2,006.9 |
| 2038 | 3,558.3 | -338.6 | -855.7 | -311.4 | 2,052.6 |
| 2039 | 3,729.9 | -402.7 | -904.8 | -375.4 | 2,047.0 |
| 2040 | 3,900.5 | -614.7 | -959.9 | -450.4 | 1,875.5 |
| 2041 | 4,102.4 | -676.2 | -1,008.4 | -536.9 | 1,880.8 |
| 2042 | 4,353.0 | -741.6 | -1,058.3 | -633.4 | 1,919.7 |
| 2043 | 4,580.3 | -811.1 | -1,173.1 | -739.9 | 1,856.2 |
| 2044 | 4,834.5 | -872.2 | -1,225.0 | -856.1 | 1,881.2 |
| 2045 | 5,090.3 | -936.4 | -1,297.5 | -982.3 | 1,874.0 |
| 2046 | 5,357.8 | -1,005.9 | -1,360.4 | -1,121.1 | 1,870.4 |
| 2047 | 5,651.7 | -1,075.5 | -1,485.3 | -1,271.4 | 1,819.6 |
| 2048 | 5,950.8 | -1,141.0 | -1,532.1 | -1,433.6 | 1,844.2 |
| 2049 | 6,278.2 | -1,208.1 | -1,590.6 | -1,606.9 | 1,872.5 |
| 2050 | 6,602.8 | -1,259.9 | -1,634.7 | -1,792.8 | 1,915.3 |
| 2051 | 6,967.2 | -1,303.7 | -1,680.8 | -1,991.5 | 1,991.1 |
| 2052 | 7,359.8 | -1,350.9 | -1,727.2 | -2,203.2 | 2,078.5 |
| 2053 | 7,719.2 | -1,401.2 | -1,773.1 | -2,425.9 | 2,119.0 |
| 2054 | 8,135.4 | -1,456.0 | -1,823.8 | -2,662.1 | 2,193.4 |
| 2055 | 8,573.0 | -1,508.0 | -1,878.2 | -2,913.5 | 2,273.5 |
| 2056 | 9,015.5 | -1,569.3 | -1,992.9 | -3,183.7 | 2,269.6 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 110.1% of GDP in FY2040 and 95.4% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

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
| 2040 | 110.1 | 221.3 | -0.0 | 2,233.4 | 2,741.2 | 115.1 | 4.05 | 114.6 |
| 2045 | 106.1 | 324.0 | -0.6 | 3,624.2 | 4,841.4 | 113.5 | 3.65 | 113.0 |
| 2050 | 100.8 | 333.7 | 40.1 | 5,529.8 | 7,977.7 | 111.1 | 3.33 | 110.3 |
| 2056 | 95.4 | 207.3 | 44.9 | 7,180.7 | 11,995.4 | 107.9 | 3.12 | 107.0 |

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
| 2031 | Booked plan | 8,782.2 | 8,776.7 | 5.4 | 1,557.5 | 10,334.3 | 1,552.1 | 42,401.7 |
| 2031 | Change | 1,976.2 | 1,169.9 | 806.2 | -17.1 | 1,152.8 | -823.4 | -861.7 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,321.1 | 9,431.5 | -110.4 | 1,652.8 | 11,084.3 | 1,763.1 | 44,119.6 |
| 2032 | Change | 2,257.4 | 1,532.9 | 724.5 | -47.4 | 1,485.4 | -771.9 | -1,633.6 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,228.6 | 10,474.4 | -245.8 | 1,738.6 | 12,213.0 | 1,984.5 | 46,045.0 |
| 2033 | Change | 2,905.5 | 2,086.6 | 818.9 | -79.3 | 2,007.3 | -898.2 | -2,531.8 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,349.9 | 11,330.1 | 19.8 | 1,823.1 | 13,153.2 | 1,803.3 | 47,779.4 |
| 2034 | Change | 3,751.9 | 2,746.4 | 1,005.5 | -118.5 | 2,628.0 | -1,124.0 | -3,655.8 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,757.7 | 12,649.8 | 107.9 | 1,899.6 | 14,549.4 | 1,791.7 | 49,501.5 |
| 2035 | Change | 4,859.5 | 3,918.0 | 941.5 | -161.7 | 3,756.3 | -1,103.2 | -4,758.9 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,571.5 | 13,876.7 | -305.2 | 1,989.3 | 15,866.0 | 2,294.5 | 51,729.8 |
| 2036 | Change | 5,347.2 | 4,604.9 | 742.3 | -202.1 | 4,402.8 | -944.4 | -5,703.3 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,526.8 | 14,461.9 | 65.0 | 2,071.9 | 16,533.7 | 2,006.9 | 53,687.4 |
| 2037 | Change | 5,960.9 | 4,841.0 | 1,119.9 | -253.4 | 4,587.5 | -1,373.3 | -7,076.7 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,161.1 | 15,058.0 | 103.1 | 2,155.8 | 17,213.7 | 2,052.6 | 55,707.5 |
| 2038 | Change | 6,240.6 | 5,046.4 | 1,194.3 | -311.4 | 4,735.0 | -1,505.7 | -8,582.4 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,831.6 | 15,639.1 | 192.5 | 2,239.5 | 17,878.7 | 2,047.0 | 57,737.0 |
| 2039 | Change | 6,537.6 | 5,230.2 | 1,307.4 | -375.4 | 4,854.7 | -1,682.9 | -10,265.2 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,579.9 | 16,133.6 | 446.4 | 2,321.9 | 18,455.4 | 1,875.5 | 59,612.2 |
| 2040 | Change | 6,901.9 | 5,327.3 | 1,574.6 | -450.4 | 4,876.9 | -2,025.0 | -12,290.2 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,295.0 | 16,771.5 | 523.4 | 2,404.3 | 19,175.8 | 1,880.8 | 61,494.7 |
| 2041 | Change | 7,210.7 | 5,526.1 | 1,684.7 | -536.9 | 4,989.2 | -2,221.5 | -14,511.8 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,032.3 | 17,460.5 | 571.8 | 2,491.5 | 19,952.0 | 1,919.7 | 63,414.1 |
| 2042 | Change | 7,530.6 | 5,730.8 | 1,799.9 | -633.4 | 5,097.3 | -2,433.3 | -16,945.1 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,855.8 | 18,135.8 | 720.0 | 2,576.1 | 20,712.0 | 1,856.2 | 65,270.9 |
| 2043 | Change | 7,917.8 | 5,933.6 | 1,984.2 | -739.9 | 5,193.7 | -2,724.1 | -19,669.2 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,632.1 | 18,858.1 | 774.0 | 2,655.3 | 21,513.3 | 1,881.2 | 67,151.7 |
| 2044 | Change | 8,256.3 | 6,159.1 | 2,097.2 | -856.1 | 5,303.0 | -2,953.3 | -22,622.5 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,436.7 | 19,576.6 | 860.0 | 2,734.0 | 22,310.6 | 1,874.0 | 69,025.3 |
| 2045 | Change | 8,606.0 | 6,372.0 | 2,234.0 | -982.3 | 5,389.7 | -3,216.3 | -25,838.8 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,268.1 | 20,322.4 | 945.7 | 2,816.1 | 23,138.5 | 1,870.4 | 70,896.1 |
| 2046 | Change | 8,959.4 | 6,593.1 | 2,366.2 | -1,121.1 | 5,472.0 | -3,487.4 | -29,326.2 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,158.6 | 21,085.4 | 1,073.2 | 2,892.9 | 23,978.2 | 1,819.6 | 72,717.2 |
| 2047 | Change | 9,370.4 | 6,809.7 | 2,560.7 | -1,271.4 | 5,538.3 | -3,832.1 | -33,158.3 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,010.8 | 21,887.6 | 1,123.2 | 2,967.4 | 24,854.9 | 1,844.2 | 74,562.2 |
| 2048 | Change | 9,723.3 | 7,050.3 | 2,673.0 | -1,433.6 | 5,616.7 | -4,106.6 | -37,264.9 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,875.6 | 22,706.4 | 1,169.2 | 3,041.7 | 25,748.1 | 1,872.5 | 76,435.2 |
| 2049 | Change | 10,089.6 | 7,290.8 | 2,798.8 | -1,606.9 | 5,683.9 | -4,405.7 | -41,670.6 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,769.2 | 23,565.4 | 1,203.8 | 3,119.1 | 26,684.5 | 1,915.3 | 78,350.6 |
| 2050 | Change | 10,464.0 | 7,569.4 | 2,894.6 | -1,792.8 | 5,776.5 | -4,687.5 | -46,358.1 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,705.2 | 24,496.4 | 1,208.8 | 3,199.8 | 27,696.2 | 1,991.1 | 80,341.0 |
| 2051 | Change | 10,849.6 | 7,865.1 | 2,984.6 | -1,991.5 | 5,873.5 | -4,976.1 | -51,334.1 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,671.7 | 25,465.5 | 1,206.2 | 3,284.7 | 28,750.2 | 2,078.5 | 82,419.1 |
| 2052 | Change | 11,242.6 | 8,164.5 | 3,078.1 | -2,203.2 | 5,961.2 | -5,281.3 | -56,615.5 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,661.0 | 26,409.1 | 1,251.9 | 3,370.9 | 29,780.0 | 2,119.0 | 84,540.2 |
| 2053 | Change | 11,647.8 | 8,473.5 | 3,174.3 | -2,425.9 | 6,047.6 | -5,600.2 | -62,215.7 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,699.5 | 27,434.8 | 1,264.7 | 3,458.1 | 30,892.9 | 2,193.4 | 86,734.9 |
| 2054 | Change | 12,069.6 | 8,789.7 | 3,279.9 | -2,662.1 | 6,127.6 | -5,942.0 | -68,157.7 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,750.7 | 28,475.6 | 1,275.1 | 3,548.6 | 32,024.2 | 2,273.5 | 89,007.6 |
| 2055 | Change | 12,503.1 | 9,117.0 | 3,386.1 | -2,913.5 | 6,203.5 | -6,299.6 | -74,457.3 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,932.7 | 29,557.8 | 1,374.9 | 3,644.5 | 33,202.3 | 2,269.6 | 91,277.6 |
| 2056 | Change | 13,023.2 | 9,461.0 | 3,562.2 | -3,183.7 | 6,277.3 | -6,745.9 | -81,203.2 |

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
| 2034 | Booked plan | 26.17 | 26.12 | 0.05 | 4.20 | 30.33 | 4.16 | 110.16 |
| 2034 | Change | 8.65 | 6.33 | 2.32 | -0.27 | 6.06 | -2.59 | -8.43 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.10 | 0.24 | 4.22 | 32.32 | 3.98 | 109.98 |
| 2035 | Change | 10.80 | 8.70 | 2.09 | -0.36 | 8.35 | -2.45 | -10.57 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.71 | -0.65 | 4.26 | 33.97 | 4.91 | 110.74 |
| 2036 | Change | 11.45 | 9.86 | 1.59 | -0.43 | 9.43 | -2.02 | -12.21 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.97 | 29.83 | 0.13 | 4.27 | 34.11 | 4.14 | 110.76 |
| 2037 | Change | 12.30 | 9.99 | 2.31 | -0.52 | 9.46 | -2.83 | -14.60 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 29.94 | 0.21 | 4.29 | 34.22 | 4.08 | 110.75 |
| 2038 | Change | 12.41 | 10.03 | 2.37 | -0.62 | 9.41 | -2.99 | -17.06 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 29.96 | 0.37 | 4.29 | 34.25 | 3.92 | 110.62 |
| 2039 | Change | 12.53 | 10.02 | 2.50 | -0.72 | 9.30 | -3.22 | -19.67 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.78 | 0.82 | 4.29 | 34.07 | 3.46 | 110.05 |
| 2040 | Change | 12.74 | 9.83 | 2.91 | -0.83 | 9.00 | -3.74 | -22.69 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.77 | 29.83 | 0.93 | 4.28 | 34.11 | 3.35 | 109.39 |
| 2041 | Change | 12.83 | 9.83 | 3.00 | -0.95 | 8.88 | -3.95 | -25.81 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.92 | 29.94 | 0.98 | 4.27 | 34.21 | 3.29 | 108.73 |
| 2042 | Change | 12.91 | 9.83 | 3.09 | -1.09 | 8.74 | -4.17 | -29.05 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 29.97 | 1.19 | 4.26 | 34.23 | 3.07 | 107.87 |
| 2043 | Change | 13.09 | 9.81 | 3.28 | -1.22 | 8.58 | -4.50 | -32.51 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.28 | 30.04 | 1.23 | 4.23 | 34.27 | 3.00 | 106.99 |
| 2044 | Change | 13.15 | 9.81 | 3.34 | -1.36 | 8.45 | -4.71 | -36.04 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.08 | 1.32 | 4.20 | 34.28 | 2.88 | 106.05 |
| 2045 | Change | 13.22 | 9.79 | 3.43 | -1.51 | 8.28 | -4.94 | -39.70 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.53 | 30.13 | 1.40 | 4.17 | 34.30 | 2.77 | 105.10 |
| 2046 | Change | 13.28 | 9.77 | 3.51 | -1.66 | 8.11 | -5.17 | -43.47 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.70 | 30.16 | 1.54 | 4.14 | 34.30 | 2.60 | 104.02 |
| 2047 | Change | 13.40 | 9.74 | 3.66 | -1.82 | 7.92 | -5.48 | -47.43 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.22 | 1.55 | 4.10 | 34.32 | 2.55 | 102.94 |
| 2048 | Change | 13.42 | 9.73 | 3.69 | -1.98 | 7.75 | -5.67 | -51.45 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.26 | 1.56 | 4.05 | 34.32 | 2.50 | 101.87 |
| 2049 | Change | 13.45 | 9.72 | 3.73 | -2.14 | 7.58 | -5.87 | -55.54 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.32 | 1.55 | 4.01 | 34.34 | 2.46 | 100.82 |
| 2050 | Change | 13.47 | 9.74 | 3.72 | -2.31 | 7.43 | -6.03 | -59.65 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.44 | 1.50 | 3.98 | 34.42 | 2.47 | 99.84 |
| 2051 | Change | 13.48 | 9.77 | 3.71 | -2.47 | 7.30 | -6.18 | -63.79 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.57 | 1.45 | 3.94 | 34.51 | 2.49 | 98.93 |
| 2052 | Change | 13.49 | 9.80 | 3.69 | -2.64 | 7.16 | -6.34 | -67.95 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.62 | 1.45 | 3.91 | 34.53 | 2.46 | 98.01 |
| 2053 | Change | 13.50 | 9.82 | 3.68 | -2.81 | 7.01 | -6.49 | -72.13 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.72 | 1.42 | 3.87 | 34.60 | 2.46 | 97.14 |
| 2054 | Change | 13.52 | 9.84 | 3.67 | -2.98 | 6.86 | -6.65 | -76.33 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.19 | 30.81 | 1.38 | 3.84 | 34.65 | 2.46 | 96.29 |
| 2055 | Change | 13.53 | 9.86 | 3.66 | -3.15 | 6.71 | -6.82 | -80.55 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.33 | 30.89 | 1.44 | 3.81 | 34.70 | 2.37 | 95.39 |
| 2056 | Change | 13.61 | 9.89 | 3.72 | -3.33 | 6.56 | -7.05 | -84.86 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$614.7B** (positive here means a margin). The whole federal budget has the **$1,875.5B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `05948a9f9c14a4919e6b5868aea56b143572c65b95e94dffadbef9a320cf66af`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
