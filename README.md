# Airbnb vs. Booking.com: Same Problem, Two Engines
### A data teardown of Q3 2026 — who is winning, and what actually makes the difference
**Akhila Korlapati · December 2026 · Public data only (SEC filings, shareholder letter, earnings calls)**

## The question
Both companies solve the same problem — helping a traveler find and book a place to stay — at global scale. In Q3 2026 (quarter ended Sept 30, 2026), which model is winning, and *why*? The short answer: **Booking Holdings is still roughly twice Airbnb's size, but Airbnb is now growing about twice as fast, earns more per night, and converts at a higher margin. The gap is not monetization — their take rates are nearly identical (~17.6% vs ~18.0% adjusted). The gap is demand generation: Airbnb's app-led, payment-flexibility-led funnel vs. Booking's merchant-payments + multi-vertical "Connected Trip" funnel — and each engine carries a visible cost (Airbnb: cancellations; Booking: a $1B FTC accrual).**

## Head-to-head, Q3 2026

| Metric | Airbnb | Booking Holdings | Read |
|---|---|---|---|
| Nights booked | 155.0M (+16.0% YoY) | 345M room nights (+6.7%) | Booking 2.2× scale; Airbnb +9.3pts faster |
| Gross bookings / GBV | $27.7B (+21.1%) | $54.5B (+9.6%; ~+11% CC) | Booking 2.0× scale; Airbnb +11.5pts faster |
| Revenue | $4.87B (+18.9%; +16% ex-FX) | $8.89B GAAP (−1.3%) / $9.79B adj. (+8.7%) | GAAP hit by $900M FTC reduction |
| Take rate (revenue ÷ gross bookings) | 17.6% | 18.0% adj. (16.3% GAAP) | Near-identical monetization |
| Gross bookings per night | $179 (ADR $179, +4%) | ~$158* | Airbnb = higher-value nights |
| Revenue per night | $31.4 | ~$28.4* (adj.) | Airbnb earns ~11% more/night |
| Adj. EBITDA | $2.51B (+22.3%), 51.5% margin | ~$4.6B (+9%), 47.0% margin | Airbnb more profitable per revenue $ |
| Adj. EBITDA per night | $16.2 | ~$13.3* | Airbnb +22% per night |

\* Booking per-room-night figures include flights, cars and attractions in the numerator, so they overstate lodging-only economics; directional only. Derived metrics reproduced in `analysis.py` from `data/kpi_comparison.csv`.

![Growth head-to-head](charts/growth_head_to_head.svg)
![Scale vs monetization](charts/scale_vs_monetization.svg)
![Per-night economics](charts/per_night_economics.svg)

## What explains the gap

**1. Distribution: app-first vs. direct-mix.** Airbnb's app booked 66% of nights in Q3, up from 62%, with app nights growing 29% YoY — and first-time bookers grew 13%, the fastest since early 2022. Booking discloses a direct-channel mix in the "mid-fifties" percent of room nights (trailing four quarters, roughly flat YoY) and marketing at 4.8% of gross bookings. Airbnb is compounding an owned, logged-in channel; Booking still rents more of its demand.

**2. Payment flexibility as a growth lever — with a bill attached.** Airbnb's Reserve Now, Pay Later (RNPL) added ~3 points of net lift to nights growth (underlying growth ~13%, still an acceleration), extended lead times, and pushed guests toward pricier listings — but the aggregate cancellation rate rose to ~19% from ~16%, unearned fees fell, and management called Q3 the peak of RNPL's net lift. Growth borrowed from the future has to be repaid in Q4 cancellations.

**3. Supply model: curated homes vs. everything.** Airbnb's active listings grew high-single-digits, deliberately targeted, with hotels still a single-digit share of nights (though ~35% of hotel-first guests return to book a home). Booking.com's alternative accommodations are already ~37% of its room nights (+7%, listings +9%) on top of its hotel core. Booking competes on breadth; Airbnb on differentiated, higher-ADR supply ($179 vs. Booking CC ADR +~3%).

**4. Vertical attach: Connected Trip vs. services/experiences.** Booking's multi-vertical transactions grew ~20% (low-double-digit mix), flights +19.4% to 21M tickets, attractions +24% — powered by the merchant model, now 75% of gross bookings (+13.9%; agency −1.3%). Airbnb's attach (experiences, services, car rentals, travel insurance revenue +~70%) is earlier-stage and undisclosed in volume. Booking monetizes the whole trip today; Airbnb is building toward it.

**5. Trust and regulatory cost is now a line item.** Booking recorded a $900M revenue reduction plus a $100M accrued loss for an FTC matter at Priceline (disclosures, fees, support, billing) — excluded from adjusted results, settlement not yet agreed, and the 10-Q warns the FTC may seek more. That single item erased Booking's GAAP revenue growth. Airbnb's equivalent cost shows up operationally (cancellations, host/guest trust) rather than as a regulatory accrual — so far.

## Recommendations

**For Airbnb**
1. **Measure RNPL on stayed nights, not booked nights.** Report a cohort view (booked → cancelled → stayed → revenue) by lead-time bucket; optimize eligibility on predicted stay probability. *Metric moved: cancellation rate back toward ~16% without giving up the ~3pt lift.*
2. **Turn app share into repeat rate.** With 66% of nights on app and first-time bookers +13%, instrument first-to-second booking conversion by acquisition surface. *Metric moved: 12-month repeat rate; marketing efficiency.*
3. **Price the attach.** Insurance revenue +~70% shows guests will buy add-ons; bundle services/experiences into the post-booking app flow with attach-rate experiments. *Metric moved: revenue per night above $31.4; take rate back toward 17.9%.*

**For Booking.com / Booking Holdings**
1. **Close the direct-channel gap.** Mid-fifties direct mix vs. Airbnb's 66% app share is the structural cost disadvantage; tie Genius benefits to app-only inventory/pricing and measure incremental direct nights. *Metric moved: direct mix; marketing % of gross bookings below 4.8%.*
2. **Make trust measurable post-FTC.** Publish fee-transparency and support-resolution KPIs for Priceline/affiliates; treat the $1B accrual as the baseline cost of opacity. *Metric moved: complaint/refund rate; no repeat accrual.*
3. **Push Connected Trip from low-double-digit mix.** Flights +19% and attractions +24% prove demand; default multi-vertical bundling at checkout for merchant bookings (75% of gross bookings). *Metric moved: Connected Trip mix; revenue per room night.*

## Limitations (honest)
- One quarter (Q3, peak season) — seasonality favors both, and Q4 guidance already diverges (Airbnb revenue +16–18% guided; Booking room nights +1–3%).
- Definitions differ: Airbnb "Nights and Seats Booked" (incl. experiences seats) vs. Booking "room nights"; GBV vs. gross bookings (net of cancellations, incl. taxes/fees, multi-vertical). Per-night comparisons are directional.
- Adjusted figures exclude real costs (FTC accrual at Booking; stock comp at both). GAAP and adjusted are shown side by side for that reason.
- Call-commentary metrics (RNPL lift, cancellation rate, Connected Trip growth) are management estimates, not audited line items.
- No access to either company's internal funnel, cohort, or pricing data; recommendations are hypotheses to test, framed with the metric each would move.

## Sources (accessed Dec 16, 2026)
- Airbnb, Q3 2026 Shareholder Letter, Nov 5, 2026 — https://s26.q4cdn.com/656283129/files/content_files/Airbnb-Q3-2026-Shareholder-Letter.pdf
- Airbnb Q3 2026 earnings call transcript (Nasdaq), Nov 5, 2026 — https://www.nasdaq.com/articles/airbnb-abnb-q3-2026-earnings-call-transcript
- Booking Holdings, Q3 2026 earnings release, Nov 3, 2026 — https://www.bookingholdings.com/wp-content/uploads/2026/11/Q3-26-BKNG-Earnings-Release-Final.pdf
- Booking Holdings Q3 2026 earnings call transcript (Motley Fool), Nov 3, 2026 — https://www.fool.com/earnings/call-transcripts/2026/11/04/booking-holdings-bkng-q3-2026-earnings-call-transcript/

*Method: every input figure is in `data/kpi_comparison.csv` with source and date; all derived metrics and charts are reproduced by `analysis.py`. No non-public information was used.*
