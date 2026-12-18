# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $2.03 trillion (3.75% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.87 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 112.2% of GDP in FY2040 and 101.1% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 118.1% and 117.4%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,541.5 | 6,863.4 |
| Primary spending | 10,806.3 | 16,208.8 | 5,402.5 |
| Primary balance (+ surplus) | -1,128.2 | 332.7 | 1,460.9 |
| Net interest | 2,772.2 | 2,364.4 | -407.9 |
| Total spending | 13,578.6 | 18,573.2 | 4,994.6 |
| Deficit (+ borrowing) | 3,900.5 | 2,031.7 | -1,868.8 |
| Public debt | 71,902.5 | 60,755.4 | -11,147.1 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,364.4B net interest − ($332.7B primary balance) = $2,031.7B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -521.0 |
| Add other primary effects and account reallocations (residual) | -939.9 |
| Add the change in net interest | -407.9 |
| Equals the plan’s overall deficit | 2,031.7 |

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
| 2037 | 3,380.2 | -212.7 | -801.6 | -228.2 | 2,137.7 |
| 2038 | 3,558.3 | -248.0 | -838.1 | -280.8 | 2,191.4 |
| 2039 | 3,729.9 | -310.5 | -886.0 | -339.1 | 2,194.3 |
| 2040 | 3,900.5 | -521.0 | -939.9 | -407.9 | 2,031.7 |
| 2041 | 4,102.4 | -580.0 | -987.6 | -487.7 | 2,047.1 |
| 2042 | 4,353.0 | -642.6 | -1,036.5 | -577.1 | 2,096.7 |
| 2043 | 4,580.3 | -709.3 | -1,150.5 | -676.0 | 2,044.4 |
| 2044 | 4,834.5 | -767.6 | -1,201.5 | -784.2 | 2,081.3 |
| 2045 | 5,090.3 | -830.2 | -1,273.0 | -902.1 | 2,085.1 |
| 2046 | 5,357.8 | -896.6 | -1,334.8 | -1,031.8 | 2,094.5 |
| 2047 | 5,651.7 | -963.2 | -1,458.7 | -1,172.6 | 2,057.3 |
| 2048 | 5,950.8 | -1,025.6 | -1,504.4 | -1,324.8 | 2,096.1 |
| 2049 | 6,278.2 | -1,089.5 | -1,561.9 | -1,487.5 | 2,139.2 |
| 2050 | 6,602.8 | -1,138.0 | -1,604.8 | -1,662.2 | 2,197.8 |
| 2051 | 6,967.2 | -1,177.8 | -1,649.8 | -1,848.9 | 2,290.6 |
| 2052 | 7,359.8 | -1,220.8 | -1,695.0 | -2,047.8 | 2,396.2 |
| 2053 | 7,719.2 | -1,267.0 | -1,739.6 | -2,257.1 | 2,455.6 |
| 2054 | 8,135.4 | -1,317.4 | -1,789.1 | -2,479.2 | 2,549.8 |
| 2055 | 8,573.0 | -1,364.8 | -1,842.1 | -2,715.4 | 2,650.7 |
| 2056 | 9,015.5 | -1,421.6 | -1,955.4 | -2,969.5 | 2,669.0 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 112.2% of GDP in FY2040 and 101.1% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 118.1% of GDP in FY2040 and 117.4% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 117.6% of GDP in FY2040 and 116.5% in FY2056. Both readings are in the table and the CSV.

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
| 2040 | 112.2 | 311.8 | -0.0 | 2,692.1 | 3,242.6 | 118.1 | 4.54 | 117.6 |
| 2045 | 109.3 | 432.8 | -0.6 | 4,589.3 | 6,002.1 | 118.5 | 4.20 | 117.9 |
| 2050 | 105.1 | 463.7 | 40.1 | 7,101.0 | 10,053.7 | 118.1 | 3.96 | 117.2 |
| 2056 | 101.1 | 367.3 | 44.9 | 9,633.7 | 15,615.3 | 117.4 | 3.85 | 116.5 |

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
| 2037 | Booked plan | 14,489.4 | 14,530.0 | -40.6 | 2,097.1 | 16,627.0 | 2,137.7 | 54,388.2 |
| 2037 | Change | 5,923.4 | 4,909.1 | 1,014.3 | -228.2 | 4,680.9 | -1,242.6 | -6,375.8 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,123.5 | 15,128.6 | -5.0 | 2,186.4 | 17,315.0 | 2,191.4 | 56,547.1 |
| 2038 | Change | 6,203.1 | 5,117.0 | 1,086.1 | -280.8 | 4,836.2 | -1,366.9 | -7,742.7 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,793.9 | 15,712.3 | 81.6 | 2,275.9 | 17,988.3 | 2,194.3 | 58,723.9 |
| 2039 | Change | 6,499.9 | 5,303.4 | 1,196.5 | -339.1 | 4,964.4 | -1,535.6 | -9,278.3 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,541.5 | 16,208.8 | 332.7 | 2,364.4 | 18,573.2 | 2,031.7 | 60,755.4 |
| 2040 | Change | 6,863.4 | 5,402.5 | 1,460.9 | -407.9 | 4,994.6 | -1,868.8 | -11,147.1 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,255.3 | 16,849.0 | 406.3 | 2,453.4 | 19,302.4 | 2,047.1 | 62,804.1 |
| 2041 | Change | 7,171.1 | 5,603.6 | 1,567.5 | -487.7 | 5,115.9 | -2,055.3 | -13,202.3 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 17,991.5 | 17,540.4 | 451.1 | 2,547.8 | 20,088.2 | 2,096.7 | 64,900.5 |
| 2042 | Change | 7,489.8 | 5,810.7 | 1,679.2 | -577.1 | 5,233.5 | -2,256.3 | -15,458.6 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,813.8 | 18,218.2 | 595.6 | 2,640.0 | 20,858.2 | 2,044.4 | 66,945.7 |
| 2043 | Change | 7,875.8 | 6,016.0 | 1,859.8 | -676.0 | 5,339.9 | -2,535.8 | -17,994.5 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,588.8 | 18,943.0 | 645.8 | 2,727.1 | 21,670.1 | 2,081.3 | 69,026.4 |
| 2044 | Change | 8,213.0 | 6,244.0 | 1,969.0 | -784.2 | 5,459.8 | -2,753.3 | -20,747.7 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,392.1 | 19,662.9 | 729.2 | 2,814.3 | 22,477.2 | 2,085.1 | 71,111.2 |
| 2045 | Change | 8,561.4 | 6,458.3 | 2,103.1 | -902.1 | 5,556.2 | -3,005.2 | -23,752.9 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,222.3 | 20,411.3 | 810.9 | 2,905.5 | 23,316.8 | 2,094.5 | 73,206.1 |
| 2046 | Change | 8,913.5 | 6,682.1 | 2,231.5 | -1,031.8 | 5,650.3 | -3,263.3 | -27,016.2 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,111.5 | 21,177.1 | 934.4 | 2,991.7 | 24,168.8 | 2,057.3 | 75,264.8 |
| 2047 | Change | 9,323.2 | 6,901.4 | 2,421.9 | -1,172.6 | 5,728.8 | -3,594.4 | -30,610.6 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 22,962.3 | 21,982.1 | 980.2 | 3,076.2 | 25,058.3 | 2,096.1 | 77,361.7 |
| 2048 | Change | 9,674.9 | 7,144.8 | 2,530.0 | -1,324.8 | 5,820.1 | -3,854.8 | -34,465.4 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,825.7 | 22,803.8 | 1,021.9 | 3,161.1 | 25,965.0 | 2,139.2 | 79,501.4 |
| 2049 | Change | 10,039.8 | 7,388.3 | 2,651.5 | -1,487.5 | 5,900.8 | -4,138.9 | -38,604.3 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,717.9 | 23,665.9 | 1,052.0 | 3,249.8 | 26,915.7 | 2,197.8 | 81,699.3 |
| 2050 | Change | 10,412.7 | 7,669.9 | 2,742.9 | -1,662.2 | 6,007.7 | -4,405.1 | -43,009.4 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,652.5 | 24,600.6 | 1,051.8 | 3,342.5 | 27,943.1 | 2,290.6 | 83,989.3 |
| 2051 | Change | 10,796.9 | 7,969.3 | 2,827.6 | -1,848.9 | 6,120.4 | -4,676.5 | -47,685.9 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,617.5 | 25,573.5 | 1,043.9 | 3,440.1 | 29,013.7 | 2,396.2 | 86,385.0 |
| 2052 | Change | 11,188.4 | 8,272.6 | 2,915.8 | -2,047.8 | 6,224.7 | -4,963.7 | -52,649.5 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,605.3 | 26,521.2 | 1,084.2 | 3,539.7 | 30,060.9 | 2,455.6 | 88,842.7 |
| 2053 | Change | 11,592.1 | 8,585.5 | 3,006.6 | -2,257.1 | 6,328.4 | -5,263.7 | -57,913.2 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,642.3 | 27,550.9 | 1,091.3 | 3,641.1 | 31,192.1 | 2,549.8 | 91,393.8 |
| 2054 | Change | 12,012.4 | 8,905.9 | 3,106.5 | -2,479.2 | 6,426.7 | -5,585.6 | -63,498.8 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,691.9 | 28,596.0 | 1,095.9 | 3,746.6 | 32,342.7 | 2,650.7 | 94,043.8 |
| 2055 | Change | 12,444.3 | 9,237.4 | 3,206.9 | -2,715.4 | 6,522.0 | -5,922.3 | -69,421.1 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,872.3 | 29,682.6 | 1,189.7 | 3,858.7 | 33,541.3 | 2,669.0 | 96,713.2 |
| 2056 | Change | 12,962.8 | 9,585.8 | 3,377.0 | -2,969.5 | 6,616.3 | -6,346.5 | -75,767.6 |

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
| 2037 | Booked plan | 29.89 | 29.98 | -0.08 | 4.33 | 34.30 | 4.41 | 112.20 |
| 2037 | Change | 12.22 | 10.13 | 2.09 | -0.47 | 9.66 | -2.56 | -13.15 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.07 | 30.08 | -0.01 | 4.35 | 34.42 | 4.36 | 112.42 |
| 2038 | Change | 12.33 | 10.17 | 2.16 | -0.56 | 9.61 | -2.72 | -15.39 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.26 | 30.10 | 0.16 | 4.36 | 34.46 | 4.20 | 112.51 |
| 2039 | Change | 12.45 | 10.16 | 2.29 | -0.65 | 9.51 | -2.94 | -17.78 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.54 | 29.92 | 0.61 | 4.37 | 34.29 | 3.75 | 112.16 |
| 2040 | Change | 12.67 | 9.97 | 2.70 | -0.75 | 9.22 | -3.45 | -20.58 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.69 | 29.97 | 0.72 | 4.36 | 34.34 | 3.64 | 111.72 |
| 2041 | Change | 12.76 | 9.97 | 2.79 | -0.87 | 9.10 | -3.66 | -23.49 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.85 | 30.07 | 0.77 | 4.37 | 34.44 | 3.59 | 111.27 |
| 2042 | Change | 12.84 | 9.96 | 2.88 | -0.99 | 8.97 | -3.87 | -26.50 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.09 | 30.11 | 0.98 | 4.36 | 34.47 | 3.38 | 110.64 |
| 2043 | Change | 13.02 | 9.94 | 3.07 | -1.12 | 8.83 | -4.19 | -29.74 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.21 | 30.18 | 1.03 | 4.34 | 34.52 | 3.32 | 109.97 |
| 2044 | Change | 13.08 | 9.95 | 3.14 | -1.25 | 8.70 | -4.39 | -33.06 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.33 | 30.21 | 1.12 | 4.32 | 34.53 | 3.20 | 109.26 |
| 2045 | Change | 13.15 | 9.92 | 3.23 | -1.39 | 8.54 | -4.62 | -36.49 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.46 | 30.26 | 1.20 | 4.31 | 34.56 | 3.10 | 108.52 |
| 2046 | Change | 13.21 | 9.91 | 3.31 | -1.53 | 8.38 | -4.84 | -40.05 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.63 | 30.29 | 1.34 | 4.28 | 34.57 | 2.94 | 107.66 |
| 2047 | Change | 13.34 | 9.87 | 3.46 | -1.68 | 8.19 | -5.14 | -43.79 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.70 | 30.35 | 1.35 | 4.25 | 34.60 | 2.89 | 106.81 |
| 2048 | Change | 13.36 | 9.86 | 3.49 | -1.83 | 8.04 | -5.32 | -47.58 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.75 | 30.39 | 1.36 | 4.21 | 34.60 | 2.85 | 105.96 |
| 2049 | Change | 13.38 | 9.85 | 3.53 | -1.98 | 7.86 | -5.52 | -51.45 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.81 | 30.45 | 1.35 | 4.18 | 34.64 | 2.83 | 105.13 |
| 2050 | Change | 13.40 | 9.87 | 3.53 | -2.14 | 7.73 | -5.67 | -55.35 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.88 | 30.57 | 1.31 | 4.15 | 34.73 | 2.85 | 104.37 |
| 2051 | Change | 13.42 | 9.90 | 3.51 | -2.30 | 7.61 | -5.81 | -59.26 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 31.95 | 30.70 | 1.25 | 4.13 | 34.82 | 2.88 | 103.69 |
| 2052 | Change | 13.43 | 9.93 | 3.50 | -2.46 | 7.47 | -5.96 | -63.19 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.00 | 30.75 | 1.26 | 4.10 | 34.85 | 2.85 | 103.00 |
| 2053 | Change | 13.44 | 9.95 | 3.49 | -2.62 | 7.34 | -6.10 | -67.14 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.08 | 30.85 | 1.22 | 4.08 | 34.93 | 2.86 | 102.35 |
| 2054 | Change | 13.45 | 9.97 | 3.48 | -2.78 | 7.20 | -6.26 | -71.11 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.12 | 30.94 | 1.19 | 4.05 | 34.99 | 2.87 | 101.74 |
| 2055 | Change | 13.46 | 9.99 | 3.47 | -2.94 | 7.06 | -6.41 | -75.10 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.26 | 31.02 | 1.24 | 4.03 | 35.05 | 2.79 | 101.07 |
| 2056 | Change | 13.55 | 10.02 | 3.53 | -3.10 | 6.91 | -6.63 | -79.18 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$521.0B** (positive here means a margin). The whole federal budget has the **$2,031.7B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `20a79d64bd2ea18015c7aa93e5c71e658424191a674049e0427ed831290cd135`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
