# SHORT-009 · T1 · RBI Rate Is Now 6%. How Much More Is Your EMI?

## Rule C working (own calculation; illustrative example)
Example loan: ₹30,00,000, 20 years (240 EMIs), floating rate 7.5% before, 8.0% after (assumes the full 0.50% repo rise is passed on from the start; example person Kavya, IT engineer, Hyderabad - not real).

EMI formula: P·i·(1+i)^n / ((1+i)^n − 1), i = annual rate / 1200.

| | EMI | EMIs | Total paid | Total interest |
|---|---|---|---|---|
| Before (7.5%) | ₹24,168 | 240 | ₹58,00,271 | ₹28,00,271 |
| Path 1: EMI rises (8%) | ₹25,093 (+₹925) | 240 | ₹60,22,368 | ₹30,22,368 (+₹2,22,098) |
| Path 2: EMI kept at ₹24,168 (8%) | ₹24,168 | 264.5 (≈ +25, about 2 years) | ₹63,92,935 | ₹33,92,935 (+₹5,92,664) |

Path 2 months: n = −ln(1 − P·i/EMI) / ln(1+i) = 264.52.
Finding: the same 0.5% rise costs about ₹2.2 lakh more interest if the EMI goes up, and about ₹5.9 lakh more if the EMI stays the same and the loan runs about 25 EMIs longer, because interest keeps accruing on a balance that falls more slowly for longer.

## Rule text used
- RBI MPC resolution, 4 Dec 2026: policy repo rate raised by 50 bps to 6.00% (SDF 5.75%, MSF 6.25%). RBI notification of 4 Dec 2026: from 5.50 to 6.00 per cent, with immediate effect.
- RBI Master Direction, Interest Rate on Advances, para 7(a) and 9(ii): new floating-rate retail loans are linked to an external benchmark such as the repo rate; the rate under an external benchmark is reset at least once in three months.
- RBI FAQ on the 18 Aug 2023 circular on reset of floating interest rates on EMI-based loans: at reset the lender must offer enhancement of EMI, elongation of tenor, or a combination; switching to a fixed rate (where offered); prepayment. Any EMI or tenor increase must be communicated.
- Fixed-rate loans are not reset with the benchmark (only floating-rate loans are linked).

## Sources
- https://rbidocs.rbi.org.in/rdocs/PressRelease/PDFs/PR163843FDA98975D54FE597ED30D1060FD5BF.PDF
- https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13776&Mode=0
- https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=10295
- https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/FAQRFIR10012025.pdf
