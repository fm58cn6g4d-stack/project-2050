# The whole federal budget: current law and Project 2050

Role: the annual whole-federal-budget report for policy decisions. Status: generated from the booked `mixed` case, without changing any model input or result. Project arithmetic on exploratory models, not an official score. Dollar tables use nominal $B by federal fiscal year.

**FY2040: the federal government runs an overall deficit of $1.91 trillion (3.53% of GDP), compared with an overall deficit of $3.90 trillion under current law.** The plan reduces the annual deficit by $1.99 trillion. The primary balance below excludes interest; the overall deficit includes it.

Debt held by the public is 110.4% of GDP in FY2040 and 96.6% in FY2056, counting the trust funds’ surpluses as invested in Treasury bonds, which lowers what the Treasury borrows from the public. A what-if below shows what those surpluses carry: without them, 116.4% and 112.9%.

**First-year coverage is incomplete.** FY2029 currently adds only the booked $5B capacity advance. It does not yet include all cash for the passage-effective 2029 child credit, enhanced ACA premium credits and Medicaid restoration, or a complete package of new existing-program appropriations. These omissions are unpriced, not zero; the tables are the booked case, not the completed cost of the latest timing instructions. See the [FY2029 coverage review](fy2029-coverage-review.md).

| FY2040, nominal $B | Current law | Booked plan | Plan minus current law |
| --- | ---: | ---: | ---: |
| Revenue | 9,678.1 | 16,579.9 | 6,901.9 |
| Primary spending | 10,806.3 | 16,162.0 | 5,355.7 |
| Primary balance (+ surplus) | -1,128.2 | 418.0 | 1,546.2 |
| Net interest | 2,772.2 | 2,328.2 | -444.1 |
| Total spending | 13,578.6 | 18,490.2 | 4,911.6 |
| Deficit (+ borrowing) | 3,900.5 | 1,910.2 | -1,990.3 |
| Public debt | 71,902.5 | 59,788.1 | -12,114.4 |

## How the primary balance reduces borrowing

**A primary surplus reduces the annual deficit once.** The whole-government identity is net interest minus the primary balance = the overall deficit. A negative primary balance is a primary deficit and adds to borrowing. The agenda’s incremental general-fund margin is already part of the plan’s primary change; subtracting that margin again would double-count the saving.

In FY2040: $2,328.2B net interest − ($418.0B primary balance) = $1,910.2B overall deficit.

| FY2040 bridge from current law, nominal $B | Amount |
| --- | ---: |
| Current-law overall deficit | 3,900.5 |
| Add the agenda’s general-fund primary change | -586.3 |
| Add other primary effects and account reallocations (residual) | -959.9 |
| Add the change in net interest | -444.1 |
| Equals the plan’s overall deficit | 1,910.2 |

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
| 2035 | 2,894.9 | -223.8 | -693.5 | -161.3 | 1,816.3 |
| 2036 | 3,238.9 | 66.6 | -784.1 | -200.6 | 2,320.8 |
| 2037 | 3,380.2 | -276.1 | -818.1 | -250.9 | 2,035.1 |
| 2038 | 3,558.3 | -312.0 | -855.7 | -307.7 | 2,082.9 |
| 2039 | 3,729.9 | -375.2 | -904.8 | -370.5 | 2,079.5 |
| 2040 | 3,900.5 | -586.3 | -959.9 | -444.1 | 1,910.2 |
| 2041 | 4,102.4 | -646.8 | -1,008.4 | -529.1 | 1,918.1 |
| 2042 | 4,353.0 | -711.0 | -1,058.3 | -624.0 | 1,959.6 |
| 2043 | 4,580.3 | -779.4 | -1,173.1 | -728.8 | 1,899.0 |
| 2044 | 4,834.5 | -839.3 | -1,225.0 | -843.2 | 1,927.0 |
| 2045 | 5,090.3 | -902.3 | -1,297.5 | -967.5 | 1,923.0 |
| 2046 | 5,357.8 | -970.5 | -1,360.4 | -1,104.2 | 1,922.8 |
| 2047 | 5,651.7 | -1,038.8 | -1,485.3 | -1,252.2 | 1,875.4 |
| 2048 | 5,950.8 | -1,103.0 | -1,532.1 | -1,412.1 | 1,903.7 |
| 2049 | 6,278.2 | -1,168.8 | -1,590.6 | -1,582.9 | 1,935.9 |
| 2050 | 6,602.8 | -1,219.2 | -1,634.7 | -1,766.1 | 1,982.8 |
| 2051 | 6,967.2 | -1,261.6 | -1,680.8 | -1,962.0 | 2,062.8 |
| 2052 | 7,359.8 | -1,307.2 | -1,727.2 | -2,170.6 | 2,154.8 |
| 2053 | 7,719.2 | -1,356.0 | -1,773.1 | -2,390.1 | 2,200.1 |
| 2054 | 8,135.4 | -1,409.2 | -1,823.8 | -2,622.9 | 2,279.5 |
| 2055 | 8,573.0 | -1,459.5 | -1,878.2 | -2,870.6 | 2,364.8 |
| 2056 | 9,015.5 | -1,519.2 | -1,992.9 | -3,136.9 | 2,366.5 |

## What if the trust funds only broke even: how much their surpluses lower public debt

**The plan’s debt path is the booked one: 110.4% of GDP in FY2040 and 96.6% in FY2056.** It counts Social Security’s and the health fund’s surpluses as invested in Treasury bonds, as trust fund reserves are, so the Treasury borrows that much less from the public.

This section is a what-if beside that figure, not an alternative to it. It asks how much the trust funds’ surpluses lower public debt: if Social Security and the health fund each only broke even, debt held by the public would be 116.4% of GDP in FY2040 and 112.9% in FY2056. The difference is the part of the debt path the trust funds’ surpluses carry.

The health fund can be read two ways. Its reserve grows partly on the general fund’s transfer, which is itself borrowed; counting only the fund’s own surpluses (its sources less its spending, which run short from FY2035), the what-if is 115.8% of GDP in FY2040 and 112.1% in FY2056. Both readings are in the table and the CSV.

- **Social Security:** the plan’s income less its cost, before interest, read from the fund’s own path in the booked output. Its FY2029-30 shortfall, which draws on the reserve the fund already holds under current law, stays as booked.
- **The health fund:** the yearly change in its reserve (its sources less its spending, plus the general fund’s transfer). A later draw first uses up what it set aside earlier.
- **Interest:** the extra debt carries the booked path’s own average interest rate (net interest over the previous year’s debt).
- The other dedicated funds (paid leave, education, Medicare’s Hospital Insurance) are left as booked. This is a reporting view: no booked figure moves.

| FY | Booked debt, % of GDP | Social Security balance, $B | Health fund reserve change, $B | Surpluses to date, $B | Their effect on debt with interest, $B | What-if: debt if the funds broke even, % of GDP | What-if: deficit if the funds broke even, % of GDP | What-if, the health fund’s own surpluses only: debt, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 107.6 | -338.5 | 0.0 | 0.0 | 0.0 | 107.6 | 6.05 | 107.6 |
| 2030 | 109.3 | -354.2 | 116.4 | 116.4 | 116.4 | 109.7 | 6.11 | 109.7 |
| 2031 | 109.2 | 176.5 | 107.4 | 400.3 | 404.7 | 110.3 | 4.74 | 110.3 |
| 2035 | 110.0 | 252.5 | -82.8 | 1,288.9 | 1,418.5 | 113.2 | 4.52 | 112.9 |
| 2040 | 110.4 | 311.8 | -0.0 | 2,692.1 | 3,242.1 | 116.4 | 4.31 | 115.8 |
| 2045 | 106.7 | 432.8 | -0.6 | 4,589.3 | 6,000.5 | 115.9 | 3.95 | 115.3 |
| 2050 | 101.7 | 463.7 | 40.1 | 7,101.0 | 10,049.8 | 114.6 | 3.68 | 113.8 |
| 2056 | 96.6 | 367.3 | 44.9 | 9,633.7 | 15,605.6 | 112.9 | 3.53 | 112.1 |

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
| 2035 | Booked plan | 12,757.7 | 12,673.9 | 83.8 | 1,900.1 | 14,574.0 | 1,816.3 | 49,525.3 |
| 2035 | Change | 4,859.5 | 3,942.1 | 917.4 | -161.3 | 3,780.8 | -1,078.6 | -4,735.1 |
| 2036 | Current law | 8,224.3 | 9,271.8 | -1,047.5 | 2,191.4 | 11,463.2 | 3,238.9 | 57,433.1 |
| 2036 | Booked plan | 13,571.5 | 13,901.5 | -330.0 | 1,990.8 | 15,892.3 | 2,320.8 | 51,779.9 |
| 2036 | Change | 5,347.2 | 4,629.7 | 717.4 | -200.6 | 4,429.1 | -918.1 | -5,653.2 |
| 2037 | Current law | 8,566.0 | 9,620.9 | -1,055.0 | 2,325.3 | 11,946.2 | 3,380.2 | 60,764.1 |
| 2037 | Booked plan | 14,526.8 | 14,487.6 | 39.3 | 2,074.4 | 16,562.0 | 2,035.1 | 53,765.8 |
| 2037 | Change | 5,960.9 | 4,866.6 | 1,094.2 | -250.9 | 4,615.8 | -1,345.1 | -6,998.3 |
| 2038 | Current law | 8,920.4 | 10,011.6 | -1,091.2 | 2,467.2 | 12,478.8 | 3,558.3 | 64,289.8 |
| 2038 | Booked plan | 15,161.1 | 15,084.5 | 76.6 | 2,159.5 | 17,244.0 | 2,082.9 | 55,816.1 |
| 2038 | Change | 6,240.6 | 5,072.9 | 1,167.7 | -307.7 | 4,765.2 | -1,475.4 | -8,473.7 |
| 2039 | Current law | 9,294.0 | 10,408.9 | -1,114.9 | 2,615.0 | 13,023.9 | 3,729.9 | 68,002.2 |
| 2039 | Booked plan | 15,831.6 | 15,666.6 | 165.1 | 2,244.5 | 17,911.1 | 2,079.5 | 57,878.1 |
| 2039 | Change | 6,537.6 | 5,257.7 | 1,280.0 | -370.5 | 4,887.2 | -1,650.5 | -10,124.2 |
| 2040 | Current law | 9,678.1 | 10,806.3 | -1,128.2 | 2,772.2 | 13,578.6 | 3,900.5 | 71,902.5 |
| 2040 | Booked plan | 16,579.9 | 16,162.0 | 418.0 | 2,328.2 | 18,490.2 | 1,910.2 | 59,788.1 |
| 2040 | Change | 6,901.9 | 5,355.7 | 1,546.2 | -444.1 | 4,911.6 | -1,990.3 | -12,114.4 |
| 2041 | Current law | 10,084.2 | 11,245.4 | -1,161.2 | 2,941.1 | 14,186.6 | 4,102.4 | 76,006.4 |
| 2041 | Booked plan | 17,295.0 | 16,801.0 | 493.9 | 2,412.1 | 19,213.1 | 1,918.1 | 61,707.8 |
| 2041 | Change | 7,210.7 | 5,555.6 | 1,655.2 | -529.1 | 5,026.5 | -2,184.3 | -14,298.7 |
| 2042 | Current law | 10,501.7 | 11,729.7 | -1,228.0 | 3,124.9 | 14,854.7 | 4,353.0 | 80,359.1 |
| 2042 | Booked plan | 18,032.3 | 17,491.1 | 541.3 | 2,500.9 | 19,992.0 | 1,959.6 | 63,667.1 |
| 2042 | Change | 7,530.6 | 5,761.3 | 1,769.3 | -624.0 | 5,137.3 | -2,393.3 | -16,692.0 |
| 2043 | Current law | 10,938.0 | 12,202.2 | -1,264.2 | 3,316.0 | 15,518.3 | 4,580.3 | 84,940.1 |
| 2043 | Booked plan | 18,855.8 | 18,167.6 | 688.3 | 2,587.2 | 20,754.8 | 1,899.0 | 65,566.8 |
| 2043 | Change | 7,917.8 | 5,965.3 | 1,952.5 | -728.8 | 5,236.5 | -2,681.3 | -19,373.3 |
| 2044 | Current law | 11,375.8 | 12,699.0 | -1,323.2 | 3,511.3 | 16,210.3 | 4,834.5 | 89,774.2 |
| 2044 | Booked plan | 19,632.1 | 18,891.0 | 741.1 | 2,668.2 | 21,559.2 | 1,927.0 | 67,493.4 |
| 2044 | Change | 8,256.3 | 6,192.0 | 2,064.3 | -843.2 | 5,348.8 | -2,907.5 | -22,280.8 |
| 2045 | Current law | 11,830.7 | 13,204.6 | -1,373.9 | 3,716.3 | 16,921.0 | 5,090.3 | 94,864.1 |
| 2045 | Booked plan | 20,436.7 | 19,610.8 | 825.9 | 2,748.8 | 22,359.6 | 1,923.0 | 69,416.0 |
| 2045 | Change | 8,606.0 | 6,406.1 | 2,199.8 | -967.5 | 5,438.6 | -3,167.3 | -25,448.1 |
| 2046 | Current law | 12,308.7 | 13,729.3 | -1,420.5 | 3,937.3 | 17,666.5 | 5,357.8 | 100,222.3 |
| 2046 | Booked plan | 21,268.1 | 20,357.8 | 910.3 | 2,833.1 | 23,190.8 | 1,922.8 | 71,339.1 |
| 2046 | Change | 8,959.4 | 6,628.5 | 2,330.9 | -1,104.2 | 5,524.3 | -3,435.1 | -28,883.2 |
| 2047 | Current law | 12,788.2 | 14,275.7 | -1,487.5 | 4,164.3 | 18,440.0 | 5,651.7 | 105,875.4 |
| 2047 | Booked plan | 22,158.6 | 21,122.0 | 1,036.6 | 2,912.0 | 24,034.1 | 1,875.4 | 73,216.0 |
| 2047 | Change | 9,370.4 | 6,846.3 | 2,524.1 | -1,252.2 | 5,594.1 | -3,776.3 | -32,659.5 |
| 2048 | Current law | 13,287.4 | 14,837.3 | -1,549.9 | 4,401.0 | 19,238.3 | 5,950.8 | 111,827.1 |
| 2048 | Booked plan | 23,010.8 | 21,925.6 | 1,085.2 | 2,988.9 | 24,914.4 | 1,903.7 | 75,120.5 |
| 2048 | Change | 9,723.3 | 7,088.3 | 2,635.1 | -1,412.1 | 5,676.2 | -4,047.1 | -36,706.6 |
| 2049 | Current law | 13,786.0 | 15,415.5 | -1,629.6 | 4,648.6 | 20,064.1 | 6,278.2 | 118,105.8 |
| 2049 | Booked plan | 23,875.6 | 22,745.7 | 1,129.9 | 3,065.7 | 25,811.4 | 1,935.9 | 77,056.8 |
| 2049 | Change | 10,089.6 | 7,330.2 | 2,759.4 | -1,582.9 | 5,747.3 | -4,342.3 | -41,048.9 |
| 2050 | Current law | 14,305.2 | 15,996.0 | -1,690.8 | 4,912.0 | 20,908.0 | 6,602.8 | 124,708.7 |
| 2050 | Booked plan | 24,769.2 | 23,606.1 | 1,163.0 | 3,145.8 | 26,752.0 | 1,982.8 | 79,039.7 |
| 2050 | Change | 10,464.0 | 7,610.1 | 2,853.9 | -1,766.1 | 5,843.9 | -4,620.0 | -45,669.0 |
| 2051 | Current law | 14,855.6 | 16,631.3 | -1,775.8 | 5,191.4 | 21,822.7 | 6,967.2 | 131,675.1 |
| 2051 | Booked plan | 25,705.2 | 24,538.6 | 1,166.6 | 3,229.4 | 27,768.0 | 2,062.8 | 81,101.8 |
| 2051 | Change | 10,849.6 | 7,907.3 | 2,942.4 | -1,962.0 | 5,945.3 | -4,904.3 | -50,573.3 |
| 2052 | Current law | 15,429.1 | 17,301.0 | -1,871.9 | 5,487.9 | 22,788.9 | 7,359.8 | 139,034.6 |
| 2052 | Booked plan | 26,671.7 | 25,509.1 | 1,162.5 | 3,317.3 | 28,826.5 | 2,154.8 | 83,256.3 |
| 2052 | Change | 11,242.6 | 8,208.2 | 3,034.4 | -2,170.6 | 6,037.5 | -5,205.0 | -55,778.3 |
| 2053 | Current law | 16,013.2 | 17,935.7 | -1,922.4 | 5,796.8 | 23,732.5 | 7,719.2 | 146,755.9 |
| 2053 | Booked plan | 27,661.0 | 26,454.3 | 1,206.7 | 3,406.7 | 29,861.1 | 2,200.1 | 85,458.4 |
| 2053 | Change | 11,647.8 | 8,518.7 | 3,129.1 | -2,390.1 | 6,128.6 | -5,519.1 | -61,297.5 |
| 2054 | Current law | 16,629.9 | 18,645.1 | -2,015.1 | 6,120.3 | 24,765.3 | 8,135.4 | 154,892.6 |
| 2054 | Booked plan | 28,699.5 | 27,481.6 | 1,217.9 | 3,497.4 | 30,979.0 | 2,279.5 | 87,739.2 |
| 2054 | Change | 12,069.6 | 8,836.5 | 3,233.1 | -2,622.9 | 6,213.7 | -5,855.9 | -67,153.4 |
| 2055 | Current law | 17,247.6 | 19,358.7 | -2,111.0 | 6,462.0 | 25,820.7 | 8,573.0 | 163,464.9 |
| 2055 | Booked plan | 29,750.7 | 28,524.1 | 1,226.6 | 3,591.5 | 32,115.5 | 2,364.8 | 90,103.3 |
| 2055 | Change | 12,503.1 | 9,165.4 | 3,337.6 | -2,870.6 | 6,294.9 | -6,208.2 | -73,361.6 |
| 2056 | Current law | 17,909.5 | 20,096.8 | -2,187.3 | 6,828.2 | 26,925.0 | 9,015.5 | 172,480.8 |
| 2056 | Booked plan | 30,932.7 | 29,608.0 | 1,324.7 | 3,691.3 | 33,299.3 | 2,366.5 | 92,470.2 |
| 2056 | Change | 13,023.2 | 9,511.2 | 3,512.0 | -3,136.9 | 6,374.3 | -6,648.9 | -80,010.6 |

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
| 2035 | Booked plan | 28.34 | 28.16 | 0.19 | 4.22 | 32.38 | 4.04 | 110.03 |
| 2035 | Change | 10.80 | 8.76 | 2.04 | -0.36 | 8.40 | -2.40 | -10.52 |
| 2036 | Current law | 17.61 | 19.85 | -2.24 | 4.69 | 24.54 | 6.93 | 122.95 |
| 2036 | Booked plan | 29.05 | 29.76 | -0.71 | 4.26 | 34.02 | 4.97 | 110.85 |
| 2036 | Change | 11.45 | 9.91 | 1.54 | -0.43 | 9.48 | -1.97 | -12.10 |
| 2037 | Current law | 17.67 | 19.85 | -2.18 | 4.80 | 24.65 | 6.97 | 125.36 |
| 2037 | Booked plan | 29.97 | 29.89 | 0.08 | 4.28 | 34.17 | 4.20 | 110.92 |
| 2037 | Change | 12.30 | 10.04 | 2.26 | -0.52 | 9.52 | -2.77 | -14.44 |
| 2038 | Current law | 17.73 | 19.90 | -2.17 | 4.90 | 24.81 | 7.07 | 127.81 |
| 2038 | Booked plan | 30.14 | 29.99 | 0.15 | 4.29 | 34.28 | 4.14 | 110.96 |
| 2038 | Change | 12.41 | 10.08 | 2.32 | -0.61 | 9.47 | -2.93 | -16.85 |
| 2039 | Current law | 17.81 | 19.94 | -2.14 | 5.01 | 24.95 | 7.15 | 130.28 |
| 2039 | Booked plan | 30.33 | 30.01 | 0.32 | 4.30 | 34.32 | 3.98 | 110.89 |
| 2039 | Change | 12.53 | 10.07 | 2.45 | -0.71 | 9.36 | -3.16 | -19.40 |
| 2040 | Current law | 17.87 | 19.95 | -2.08 | 5.12 | 25.07 | 7.20 | 132.74 |
| 2040 | Booked plan | 30.61 | 29.84 | 0.77 | 4.30 | 34.14 | 3.53 | 110.38 |
| 2040 | Change | 12.74 | 9.89 | 2.85 | -0.82 | 9.07 | -3.67 | -22.36 |
| 2041 | Current law | 17.94 | 20.00 | -2.07 | 5.23 | 25.24 | 7.30 | 135.20 |
| 2041 | Booked plan | 30.77 | 29.89 | 0.88 | 4.29 | 34.18 | 3.41 | 109.77 |
| 2041 | Change | 12.83 | 9.88 | 2.94 | -0.94 | 8.94 | -3.89 | -25.44 |
| 2042 | Current law | 18.01 | 20.11 | -2.11 | 5.36 | 25.47 | 7.46 | 137.78 |
| 2042 | Booked plan | 30.92 | 29.99 | 0.93 | 4.29 | 34.28 | 3.36 | 109.16 |
| 2042 | Change | 12.91 | 9.88 | 3.03 | -1.07 | 8.81 | -4.10 | -28.62 |
| 2043 | Current law | 18.08 | 20.17 | -2.09 | 5.48 | 25.65 | 7.57 | 140.38 |
| 2043 | Booked plan | 31.16 | 30.02 | 1.14 | 4.28 | 34.30 | 3.14 | 108.36 |
| 2043 | Change | 13.09 | 9.86 | 3.23 | -1.20 | 8.65 | -4.43 | -32.02 |
| 2044 | Current law | 18.12 | 20.23 | -2.11 | 5.59 | 25.83 | 7.70 | 143.03 |
| 2044 | Booked plan | 31.28 | 30.10 | 1.18 | 4.25 | 34.35 | 3.07 | 107.53 |
| 2044 | Change | 13.15 | 9.87 | 3.29 | -1.34 | 8.52 | -4.63 | -35.50 |
| 2045 | Current law | 18.18 | 20.29 | -2.11 | 5.71 | 26.00 | 7.82 | 145.75 |
| 2045 | Booked plan | 31.40 | 30.13 | 1.27 | 4.22 | 34.35 | 2.95 | 106.65 |
| 2045 | Change | 13.22 | 9.84 | 3.38 | -1.49 | 8.36 | -4.87 | -39.10 |
| 2046 | Current law | 18.25 | 20.35 | -2.11 | 5.84 | 26.19 | 7.94 | 148.57 |
| 2046 | Booked plan | 31.53 | 30.18 | 1.35 | 4.20 | 34.38 | 2.85 | 105.75 |
| 2046 | Change | 13.28 | 9.83 | 3.46 | -1.64 | 8.19 | -5.09 | -42.82 |
| 2047 | Current law | 18.29 | 20.42 | -2.13 | 5.96 | 26.38 | 8.08 | 151.45 |
| 2047 | Booked plan | 31.70 | 30.21 | 1.48 | 4.17 | 34.38 | 2.68 | 104.73 |
| 2047 | Change | 13.40 | 9.79 | 3.61 | -1.79 | 8.00 | -5.40 | -46.72 |
| 2048 | Current law | 18.35 | 20.49 | -2.14 | 6.08 | 26.56 | 8.22 | 154.39 |
| 2048 | Booked plan | 31.77 | 30.27 | 1.50 | 4.13 | 34.40 | 2.63 | 103.71 |
| 2048 | Change | 13.42 | 9.79 | 3.64 | -1.95 | 7.84 | -5.59 | -50.68 |
| 2049 | Current law | 18.37 | 20.55 | -2.17 | 6.20 | 26.74 | 8.37 | 157.41 |
| 2049 | Booked plan | 31.82 | 30.31 | 1.51 | 4.09 | 34.40 | 2.58 | 102.70 |
| 2049 | Change | 13.45 | 9.77 | 3.68 | -2.11 | 7.66 | -5.79 | -54.71 |
| 2050 | Current law | 18.41 | 20.58 | -2.18 | 6.32 | 26.90 | 8.50 | 160.48 |
| 2050 | Booked plan | 31.87 | 30.38 | 1.50 | 4.05 | 34.42 | 2.55 | 101.71 |
| 2050 | Change | 13.47 | 9.79 | 3.67 | -2.27 | 7.52 | -5.95 | -58.77 |
| 2051 | Current law | 18.46 | 20.67 | -2.21 | 6.45 | 27.12 | 8.66 | 163.63 |
| 2051 | Booked plan | 31.94 | 30.49 | 1.45 | 4.01 | 34.51 | 2.56 | 100.79 |
| 2051 | Change | 13.48 | 9.83 | 3.66 | -2.44 | 7.39 | -6.09 | -62.85 |
| 2052 | Current law | 18.52 | 20.77 | -2.25 | 6.59 | 27.35 | 8.83 | 166.88 |
| 2052 | Booked plan | 32.01 | 30.62 | 1.40 | 3.98 | 34.60 | 2.59 | 99.93 |
| 2052 | Change | 13.49 | 9.85 | 3.64 | -2.61 | 7.25 | -6.25 | -66.95 |
| 2053 | Current law | 18.57 | 20.79 | -2.23 | 6.72 | 27.51 | 8.95 | 170.14 |
| 2053 | Booked plan | 32.07 | 30.67 | 1.40 | 3.95 | 34.62 | 2.55 | 99.08 |
| 2053 | Change | 13.50 | 9.88 | 3.63 | -2.77 | 7.11 | -6.40 | -71.07 |
| 2054 | Current law | 18.62 | 20.88 | -2.26 | 6.85 | 27.74 | 9.11 | 173.47 |
| 2054 | Booked plan | 32.14 | 30.78 | 1.36 | 3.92 | 34.69 | 2.55 | 98.26 |
| 2054 | Change | 13.52 | 9.90 | 3.62 | -2.94 | 6.96 | -6.56 | -75.21 |
| 2055 | Current law | 18.66 | 20.94 | -2.28 | 6.99 | 27.93 | 9.27 | 176.84 |
| 2055 | Booked plan | 32.19 | 30.86 | 1.33 | 3.89 | 34.74 | 2.56 | 97.48 |
| 2055 | Change | 13.53 | 9.92 | 3.61 | -3.11 | 6.81 | -6.72 | -79.37 |
| 2056 | Current law | 18.72 | 21.00 | -2.29 | 7.14 | 28.14 | 9.42 | 180.25 |
| 2056 | Booked plan | 32.33 | 30.94 | 1.38 | 3.86 | 34.80 | 2.47 | 96.64 |
| 2056 | Change | 13.61 | 9.94 | 3.67 | -3.28 | 6.66 | -6.95 | -83.61 |

## Separate reconciliation: the agenda’s incremental general-fund margin (primary, before interest)

The FY2040 incremental general-fund margin is **$586.3B** (positive here means a margin). The whole federal budget has the **$1,910.2B overall deficit** shown above. The incremental margin measures the agenda’s general-fund effect against current law; it excludes the remaining current-law fiscal gap and is not an overall federal surplus. Dedicated-fund surpluses, transfers and reserves also need their own account labels.

Use “surplus”, “balanced”, “paid for”, or “closes the gap” only with the account, year, baseline and interest treatment named. Read the [settlement account detail](booking-results.md) after this whole-budget view.

## Reproduce and audit

`python3 models/tools/whole_federal_report.py` generates this report and `models/data/whole-federal-budget.csv`, `models/data/whole-federal-borrowing-bridge.csv` and `models/data/whole-federal-debt-two-ways.csv` from `models/data/recovery-budget.json`. The common rebuild generates them from the newly rebuilt JSON and checks all four outputs for drift. No fiscal assumption is selected by the reporting command.

Input SHA-256: `85a71087065f327bd3f61fa134aed28efda0b6230773514530922845e8030574`. The source hash identifies the exact model output; a historical source_commit field inside that output is not a claim that the current report was calculated on that old policy snapshot.
