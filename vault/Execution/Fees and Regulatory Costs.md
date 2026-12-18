---
type: execution
tags: [costs, fees, verify-before-use]
checked: 2026-12-18
---

# Fees and Regulatory Costs

> Rates change during the year. The engine should store each fee **with an effective date**, so backtests over past years use the rate that applied then. Verify current rates before live trading.

## Per-trade costs on US stocks/ETFs
| Cost | Who charges | Applies to | Current rate (Dec 2026) |
|---|---|---|---|
| Commission | Broker | Buys and sells | $0 at Alpaca and IBKR Lite; IBKR Pro fixed $0.005/share ($1 min), tiered from $0.0035/share ($0.35 min) plus pass-through fees |
| **SEC Section 31 fee** | SEC, passed through by broker | **Sells only** | **$20.60 per $1,000,000** of sale value since Apr 4, 2026 (it was $0.00 before that date in FY2026) |
| **FINRA Trading Activity Fee (TAF)** | FINRA, passed through | **Sells only** | $0.000195/share, min $0.01, max $9.79 per trade (2026 rate as quoted by a broker). FINRA filed to **pause** TAF for Oct 1–Dec 31, 2026, so check whether that took effect |
| Exchange/ECN fees | Exchange, passed through on some plans | Depends on venue/order type | Usually bundled for $0 brokers; explicit on IBKR tiered |
| Borrow fee | Broker | Short positions, daily | Varies by stock; can be very high for hard-to-borrow |

## How big is this in practice?
- SEC fee on a $10,000 sale: about $0.21. TAF on 100 shares: about $0.02.
- For liquid ETFs these are tiny next to the spread and slippage, **but they're not zero**, and they apply on every exit. Over hundreds of intraday trades a year they add up.
- Commissions matter much more on per-share plans when trading many low-priced shares.

## Engine implementation notes
- Table of fee schedules keyed by effective date.
- Sells pay SEC + TAF; short sales are sells (on open) and buys-to-cover (no SEC fee).
- Rounding: brokers round fees up to the cent per trade, so model that; it hurts small orders.

## Related
- [[Cost Model for the Engine]]
- [[Transaction Costs and Slippage]]
- [[Brokers with APIs]]

## Sources
- SEC Fee Rate Advisory FY2026: https://www.sec.gov/rules-regulations/fee-rate-advisories/2026-2
- FINRA Information Notice 3/17/26: https://www.finra.org/rules-guidance/notices/information-notice-20260317
- Broker summary of SEC fee and TAF (Revolut help): https://help.revolut.com/en-PL/help/wealth/order-execution-fees-and-limits/trading-regulatory-fees
- FINRA filing to pause TAF Q4 2026: https://www.finra.org/sites/default/files/2026-09/SR-FINRA-2026-021.pdf
- IBKR commissions FAQ: https://www.interactivebrokers.com/support/faq/content/28238472
