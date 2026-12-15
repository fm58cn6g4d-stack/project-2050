# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.99 trillion (3.68% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.91 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 111.5% of GDP in FY2040 and 99.6% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 117.5% and 116.0%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,577.9 | 6,899.9 |
| Primary spending | 10,806.3 | 16,221.0 | 5,414.7 |
| Primary balance (+ surplus) | -1,128.2 | 356.9 | 1,485.1 |
| Net interest | 2,772.2 | 2,350.3 | -422.0 |
| Total spending | 13,578.6 | 18,571.3 | 4,992.7 |
| Deficit (+ borrowing) | 3,900.5 | 1,993.4 | -1,907.1 |
| Public debt | 71,902.5 | 60,382.6 | -11,519.9 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,350.3B net interest − ($356.9B primary balance) = $1,993.4B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -545.3 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -422.0 |
| Equals the plan’s overall deficit | 1,993.4 |

Negative changes reduce borrowing; positive changes increase it. The other-primary row is the difference between the unified primary change and the incremental general-fund change; it does not independently rescore individual funds or treat transfers as new resources.

The deficit is the net budget financing requirement, not gross Treasury issuance including debt rollovers. Annual public-debt growth also includes the current-law stock-flow adjustment retained from CBO (for example, financial transactions and cash balances). The bridge CSV checks that debt growth equals the plan deficit plus that adjustment; it does not subtract the primary surplus a second time.

| Annual bridge, nominal $B | Current-law deficit | GF primary change | Other primary residual | Interest change | Plan deficit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 78.0 | 0.0 | 1.5 | 2,178.0 |
| 2030 | 2,284.8 | 68.7 | -181.3 | 0.9 | 2,173.0 |
| 2031 | 2,375.4 | -4.8 | -772.6 | -16.3 | 1,581.8 |
| 2032 | 2,535.1 | 23.5 | -721.5 | -45.5 | 1,791.5 |
| 2033 | 2,882.7 | -79.6 | -690.3 | -75.9 | 2,036.9 |
| 2034 | 2,927.2 | -182.7 | -773.2 | -112.9 | 1,858.4 |
| 2035 | 2,894.9 | -187.3 | -679.1 | -153.5 | 1,875.0 |
| 2036 | 3,238.9 | 103.8 | -768.6 | -190.5 | 2,383.5 |
| 2037 | 3,380.2 | -238.1 | -801.6 | -237.9 | 2,102.7 |
| 2038 | 3,558.3 | -273.0 | -838.1 | -291.9 | 2,155.3 |
| 2039 | 3,729.9 | -335.2 | -886.0 | -351.6 | 2,157.0 |
| 2040 | 3,900.5 | -545.3 | -939.9 | -422.0 | 1,993.4 |
| 2041 | 4,102.4 | -604.9 | -987.6 | -503.5 | 2,006.5 |
| 2042 | 4,353.0 | -668.2 | -1,036.5 | -594.6 | 2,053.6 |
| 2043 | 4,580.3 | -735.6 | -1,150.5 | -695.4 | 1,998.8 |
| 2044 | 4,834.5 | -794.6 | -1,201.5 | -805.5 | 2,033.0 |
| 2045 | 5,090.3 | -856.6 | -1,273.0 | -925.4 | 2,035.3 |
| 2046 | 5,357.8 | -923.7 | -1,334.8 | -1,057.3 | 2,042.0 |
| 2047 | 5,651.7 | -991.0 | -1,458.7 | -1,200.3 | 2,001.8 |
| 2048 | 5,950.8 | -1,054.1 | -1,504.4 | -1,354.8 | 2,037.5 |
| 2049 | 6,278.2 | -1,118.8 | -1,561.9 | -1,520.0 | 2,077.5 |
| 2050 | 6,602.8 | -1,168.0 | -1,604.8 | -1,697.3 | 2,132.7 |
| 2051 | 6,967.2 | -1,208.5 | -1,649.8 | -1,886.7 | 2,222.1 |
| 2052 | 7,359.8 | -1,252.2 | -1,695.0 | -2,088.6 | 2,324.0 |
| 2053 | 7,719.2 | -1,299.1 | -1,739.6 | -2,300.9 | 2,379.7 |
| 2054 | 8,135.4 | -1,350.2 | -1,789.1 | -2,526.1 | 2,470.0 |
| 2055 | 8,573.0 | -1,398.4 | -1,842.1 | -2,765.8 | 2,566.9 |
| 2056 | 9,015.5 | -1,455.8 | -1,955.4 | -3,023.5 | 2,580.8 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 111.5% of GDP in FY2040 and 99.6% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 117.5% of GDP in FY2040 and 116.0% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 116.9% of GDP in FY2040 and 115.1% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.4 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.12 | 109.7 |
| 2031 | 109.3 | 176.5 | 107.4 | 400.3 | 404.7 | 110.4 | 4.82 | 110.4 |
| 2035 | 110.5 | 252.5 | -82.8 | 1,288.9 | 1,418.6 | 113.7 | 4.65 | 113.4 |
| 2040 | 111.5 | 311.8 | -0.0 | 2,692.1 | 3,242.4 | 117.5 | 4.47 | 116.9 |
| 2045 | 108.3 | 432.8 | -0.6 | 4,589.3 | 6,001.6 | 117.6 | 4.13 | 117.0 |
| 2050 | 104.0 | 463.7 | 40.1 | 7,101.0 | 10,052.5 | 116.9 | 3.88 | 116.1 |
| 2056 | 99.6 | 367.3 | 44.9 | 9,633.7 | 15,612.4 | 116.0 | 3.75 | 115.1 |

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
| 2031 | Booked plan | 8,780.2 | 8,803.6 | -23.4 | 1,558.3 | 10,361.9 | 1,581.8 | 42,437.4 |
| 2031 | Change | 1,974.2 | 1,196.8 | 777.4 | -16.3 | 1,180.5 | -793.7 | -825.9 |
| 2032 | Current law | 7,063.8 | 7,898.7 | -834.9 | 1,700.2 | 9,598.9 | 2,535.1 | 45,753.1 |
| 2032 | Booked plan | 9,319.1 | 9,456.0 | -136.9 | 1,654.7 | 11,110.7 | 1,791.5 | 44,183.7 |
| 2032 | Change | 2,255.4 | 1,557.4 | 698.0 | -45.5 | 1,511.8 | -743.5 | -1,569.4 |
| 2033 | Current law | 7,323.1 | 8,387.8 | -1,064.7 | 1,817.9 | 10,205.8 | 2,882.7 | 48,576.8 |
| 2033 | Booked plan | 10,226.6 | 10,521.4 | -294.8 | 1,742.1 | 12,263.5 | 2,036.9 | 46,161.5 |
| 2033 | Change | 2,903.5 | 2,133.5 | 769.9 | -75.9 | 2,057.7 | -845.8 | -2,415.2 |
| 2034 | Current law | 7,598.0 | 8,583.7 | -985.7 | 1,941.5 | 10,525.2 | 2,927.2 | 51,435.2 |
| 2034 | Booked plan | 11,347.9 | 11,377.7 | -29.8 | 1,828.6 | 13,206.3 | 1,858.4 | 47,951.1 |
| 2034 | Change | 3,749.9 | 2,794.0 | 955.9 | -112.9 | 2,681.1 | -1,068.9 | -3,484.1 |
| 2035 | Current law | 7,898.2 | 8,731.8 | -833.6 | 2,061.3 | 10,793.1 | 2,894.9 | 54,260.4 |
| 2035 | Booked plan | 12,755.7 | 12,722.9 | 32.8 | 1,907.8 | 14,630.7 | 1,875.0 | 49,756.4 |
| 2035 | Change | 4,857.5 | 3,991.1 | 866.4 | -153.5 | 3,837.6 | -1,019.9 | -4,504.0 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,569.5 | 13,952.1 | -382.6 | 2,000.9 | 15,953.1 | 2,383.5 | 52,073.7 |
| 2036 | Change | 5,345.2 | 4,680.3 | 664.8 | -190.5 | 4,489.8 | -855.3 | -5,359.3 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,524.8 | 14,540.1 | -15.3 | 2,087.4 | 16,627.5 | 2,102.7 | 54,127.2 |
| 2037 | Change | 5,958.9 | 4,919.2 | 1,039.7 | -237.9 | 4,681.3 | -1,277.6 | -6,636.9 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,159.1 | 15,139.1 | 20.0 | 2,175.3 | 17,314.4 | 2,155.3 | 56,249.9 |
| 2038 | Change | 6,238.6 | 5,127.5 | 1,111.1 | -291.9 | 4,835.7 | -1,403.0 | -8,039.9 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,829.6 | 15,723.3 | 106.3 | 2,263.3 | 17,986.7 | 2,157.0 | 58,389.4 |
| 2039 | Change | 6,535.6 | 5,314.4 | 1,221.2 | -351.6 | 4,962.8 | -1,572.9 | -9,612.8 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,577.9 | 16,221.0 | 356.9 | 2,350.3 | 18,571.3 | 1,993.4 | 60,382.6 |
| 2040 | Change | 6,899.9 | 5,414.7 | 1,485.1 | -422.0 | 4,992.7 | -1,907.1 | -11,519.9 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,293.0 | 16,861.8 | 431.2 | 2,437.6 | 19,299.4 | 2,006.5 | 62,390.7 |
| 2041 | Change | 7,208.7 | 5,616.3 | 1,592.4 | -503.5 | 5,112.8 | -2,095.9 | -13,615.8 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,030.3 | 17,553.6 | 476.7 | 2,530.3 | 20,083.9 | 2,053.6 | 64,444.0 |
| 2042 | Change | 7,528.6 | 5,823.9 | 1,704.8 | -594.6 | 5,229.2 | -2,299.4 | -15,915.2 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,853.8 | 18,232.0 | 621.9 | 2,620.6 | 20,852.6 | 1,998.8 | 66,443.5 |
| 2043 | Change | 7,915.8 | 6,029.7 | 1,886.1 | -695.4 | 5,334.3 | -2,581.5 | -18,496.7 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,630.1 | 18,957.3 | 672.8 | 2,705.8 | 21,663.1 | 2,033.0 | 68,475.9 |
| 2044 | Change | 8,254.3 | 6,258.3 | 1,996.0 | -805.5 | 5,452.8 | -2,801.5 | -21,298.2 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,434.7 | 19,679.0 | 755.6 | 2,791.0 | 22,470.0 | 2,035.3 | 70,511.0 |
| 2045 | Change | 8,604.0 | 6,474.4 | 2,129.6 | -925.4 | 5,549.0 | -3,054.9 | -24,353.2 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,266.1 | 20,428.1 | 838.0 | 2,880.0 | 23,308.1 | 2,042.0 | 72,553.3 |
| 2046 | Change | 8,957.4 | 6,698.8 | 2,258.6 | -1,057.3 | 5,641.5 | -3,315.9 | -27,669.0 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,156.6 | 21,194.4 | 962.2 | 2,964.0 | 24,158.4 | 2,001.8 | 74,556.5 |
| 2047 | Change | 9,368.4 | 6,918.7 | 2,449.7 | -1,200.3 | 5,718.4 | -3,650.0 | -31,319.0 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,008.8 | 22,000.1 | 1,008.7 | 3,046.2 | 25,046.3 | 2,037.5 | 76,594.8 |
| 2048 | Change | 9,721.3 | 7,162.8 | 2,558.5 | -1,354.8 | 5,808.0 | -3,913.3 | -35,232.3 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,873.6 | 22,822.4 | 1,051.2 | 3,128.6 | 25,951.1 | 2,077.5 | 78,672.8 |
| 2049 | Change | 10,087.6 | 7,406.9 | 2,680.7 | -1,520.0 | 5,886.9 | -4,200.7 | -39,433.0 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,767.2 | 23,685.2 | 1,082.0 | 3,214.7 | 26,899.9 | 2,132.7 | 80,805.6 |
| 2050 | Change | 10,462.0 | 7,689.1 | 2,772.8 | -1,697.3 | 5,991.8 | -4,470.1 | -43,903.1 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,703.1 | 24,620.6 | 1,082.5 | 3,304.6 | 27,925.2 | 2,222.1 | 83,027.0 |
| 2051 | Change | 10,847.6 | 7,989.2 | 2,858.3 | -1,886.7 | 6,102.5 | -4,745.0 | -48,648.1 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,669.5 | 25,594.2 | 1,075.3 | 3,399.4 | 28,993.5 | 2,324.0 | 85,350.6 |
| 2052 | Change | 11,240.4 | 8,293.2 | 2,947.2 | -2,088.6 | 6,204.6 | -5,035.8 | -53,683.9 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,658.8 | 26,542.5 | 1,116.3 | 3,495.9 | 30,038.5 | 2,379.7 | 87,732.4 |
| 2053 | Change | 11,645.6 | 8,606.9 | 3,038.7 | -2,300.9 | 6,306.0 | -5,339.6 | -59,023.5 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,697.2 | 27,573.1 | 1,124.2 | 3,594.1 | 31,167.2 | 2,470.0 | 90,203.7 |
| 2054 | Change | 12,067.3 | 8,928.0 | 3,139.3 | -2,526.1 | 6,401.9 | -5,665.4 | -64,688.9 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,748.3 | 28,618.9 | 1,129.4 | 3,696.3 | 32,315.2 | 2,566.9 | 92,769.8 |
| 2055 | Change | 12,500.7 | 9,260.3 | 3,240.4 | -2,765.8 | 6,494.5 | -6,006.2 | -70,695.1 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,930.3 | 29,706.3 | 1,223.9 | 3,804.7 | 33,511.1 | 2,580.8 | 95,351.0 |
| 2056 | Change | 13,020.7 | 9,609.5 | 3,411.2 | -3,023.5 | 6,586.1 | -6,434.7 | -77,129.8 |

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
| 2031 | Booked plan | 22.62 | 22.68 | -0.06 | 4.01 | 26.70 | 4.08 | 109.34 |
| 2031 | Change | 5.09 | 3.08 | 2.00 | -0.04 | 3.04 | -2.04 | -2.13 |
| 2032 | Current law | 17.54 | 19.61 | -2.07 | 4.22 | 23.83 | 6.29 | 113.60 |
| 2032 | Booked plan | 23.14 | 23.48 | -0.34 | 4.11 | 27.59 | 4.45 | 109.70 |
| 2032 | Change | 5.60 | 3.87 | 1.73 | -0.11 | 3.75 | -1.85 | -3.90 |
| 2033 | Current law | 17.52 | 20.07 | -2.55 | 4.35 | 24.42 | 6.90 | 116.22 |
| 2033 | Booked plan | 24.47 | 25.17 | -0.71 | 4.17 | 29.34 | 4.87 | 110.45 |
| 2033 | Change | 6.95 | 5.10 | 1.84 | -0.18 | 4.92 | -2.02 | -5.78 |
| 2034 | Current law | 17.52 | 19.79 | -2.27 | 4.48 | 24.27 | 6.75 | 118.59 |
| 2034 | Booked plan | 26.16 | 26.23 | -0.07 | 4.22 | 30.45 | 4.28 | 110.55 |
| 2034 | Change | 8.65 | 6.44 | 2.20 | -0.26 | 6.18 | -2.46 | -8.03 |
| 2035 | Current law | 17.55 | 19.40 | -1.85 | 4.58 | 23.98 | 6.43 | 120.55 |
| 2035 | Booked plan | 28.34 | 28.27 | 0.07 | 4.24 | 32.50 | 4.17 | 110.54 |
| 2035 | Change | 10.79 | 8.87 | 1.92 | -0.34 | 8.53 | -2.27 | -10.01 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.87 | -0.82 | 4.28 | 34.15 | 5.10 | 111.48 |
| 2036 | Change | 11.44 | 10.02 | 1.42 | -0.41 | 9.61 | -1.83 | -11.47 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.96 | 30.00 | -0.03 | 4.31 | 34.30 | 4.34 | 111.66 |
| 2037 | Change | 12.29 | 10.15 | 2.14 | -0.49 | 9.66 | -2.64 | -13.69 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 30.10 | 0.04 | 4.32 | 34.42 | 4.28 | 111.82 |
| 2038 | Change | 12.40 | 10.19 | 2.21 | -0.58 | 9.61 | -2.79 | -15.98 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 30.12 | 0.20 | 4.34 | 34.46 | 4.13 | 111.87 |
| 2039 | Change | 12.52 | 10.18 | 2.34 | -0.67 | 9.51 | -3.01 | -18.42 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.95 | 0.66 | 4.34 | 34.29 | 3.68 | 111.47 |
| 2040 | Change | 12.74 | 10.00 | 2.74 | -0.78 | 9.22 | -3.52 | -21.27 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.76 | 29.99 | 0.77 | 4.34 | 34.33 | 3.57 | 110.98 |
| 2041 | Change | 12.82 | 9.99 | 2.83 | -0.90 | 9.09 | -3.73 | -24.22 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.91 | 30.10 | 0.82 | 4.34 | 34.43 | 3.52 | 110.49 |
| 2042 | Change | 12.91 | 9.99 | 2.92 | -1.02 | 8.97 | -3.94 | -27.29 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 30.13 | 1.03 | 4.33 | 34.46 | 3.30 | 109.81 |
| 2043 | Change | 13.08 | 9.96 | 3.12 | -1.15 | 8.82 | -4.27 | -30.57 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.27 | 30.20 | 1.07 | 4.31 | 34.51 | 3.24 | 109.10 |
| 2044 | Change | 13.15 | 9.97 | 3.18 | -1.28 | 8.69 | -4.46 | -33.93 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.24 | 1.16 | 4.29 | 34.52 | 3.13 | 108.34 |
| 2045 | Change | 13.22 | 9.95 | 3.27 | -1.42 | 8.53 | -4.69 | -37.42 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.52 | 30.28 | 1.24 | 4.27 | 34.55 | 3.03 | 107.55 |
| 2046 | Change | 13.28 | 9.93 | 3.35 | -1.57 | 8.36 | -4.92 | -41.02 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.69 | 30.32 | 1.38 | 4.24 | 34.56 | 2.86 | 106.65 |
| 2047 | Change | 13.40 | 9.90 | 3.50 | -1.72 | 8.18 | -5.22 | -44.80 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.37 | 1.39 | 4.21 | 34.58 | 2.81 | 105.75 |
| 2048 | Change | 13.42 | 9.89 | 3.53 | -1.87 | 8.02 | -5.40 | -48.64 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.42 | 1.40 | 4.17 | 34.59 | 2.77 | 104.85 |
| 2049 | Change | 13.44 | 9.87 | 3.57 | -2.03 | 7.85 | -5.60 | -52.55 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.48 | 1.39 | 4.14 | 34.62 | 2.74 | 103.98 |
| 2050 | Change | 13.46 | 9.89 | 3.57 | -2.18 | 7.71 | -5.75 | -56.50 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.60 | 1.35 | 4.11 | 34.70 | 2.76 | 103.18 |
| 2051 | Change | 13.48 | 9.93 | 3.55 | -2.34 | 7.58 | -5.90 | -60.46 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.72 | 1.29 | 4.08 | 34.80 | 2.79 | 102.44 |
| 2052 | Change | 13.49 | 9.95 | 3.54 | -2.51 | 7.45 | -6.04 | -64.44 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.77 | 1.29 | 4.05 | 34.83 | 2.76 | 101.71 |
| 2053 | Change | 13.50 | 9.98 | 3.52 | -2.67 | 7.31 | -6.19 | -68.43 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.88 | 1.26 | 4.03 | 34.90 | 2.77 | 101.02 |
| 2054 | Change | 13.51 | 10.00 | 3.52 | -2.83 | 7.17 | -6.34 | -72.45 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.18 | 30.96 | 1.22 | 4.00 | 34.96 | 2.78 | 100.36 |
| 2055 | Change | 13.52 | 10.02 | 3.51 | -2.99 | 7.03 | -6.50 | -76.48 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.32 | 31.04 | 1.28 | 3.98 | 35.02 | 2.70 | 99.65 |
| 2056 | Change | 13.61 | 10.04 | 3.56 | -3.16 | 6.88 | -6.72 | -80.60 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$545.3B** (positive here means a margin). The whole federal budget has the **$1,993.4B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `3f88a5ad876cde07c77308e8960751f799a444f8a515afad38f0e55d4da2b2d7`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
