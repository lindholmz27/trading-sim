---
type: execution
tags: [auctions, timing, close, open]
checked: 2026-12-18
---

# Auctions and Order Timing

## The closing auction
- The official 4:00 p.m. close is set by an auction on the listing exchange. It's the largest single liquidity event of the US trading day. NYSE says its closing auction matches about $44B a day, and much more on index-rebalance days.
- Index funds and ETFs trade heavily at the close because their NAVs use closing prices. In the US, about 15% of daily volume went through the closing auction as of Dec 2025 (State Street, citing Instinet). Monthly share swings with rebalances.
- **Order types:** Market-on-Close (MOC) and Limit-on-Close (LOC).
  - **NYSE:** MOC/LOC entry cutoff **3:50 p.m.** After that, only orders offsetting a published imbalance are accepted; cancellations only for legitimate errors.
  - **Nasdaq:** On-close orders are accepted before 3:50 p.m.; imbalance information is published from 3:50. Check Nasdaq's current rules for any later LOC window.
- **Implication for [[First Half-Hour Predicts Last Half-Hour]]:** the paper exits *at the close*. To get the close price you must submit a MOC **before 3:50**, committing before the last 10 minutes. Otherwise you exit with a market order at ~3:59 and pay the spread plus volatility. The backtest must model whichever you'll actually do.
- IBKR Lite note: on-open/on-close/outside-hours volume above 10% of monthly volume triggers commissions. See [[Brokers with APIs]].

## The opening auction
- The 9:30 open is also an auction (market-on-open / limit-on-open orders). Imbalance information is published before the open.
- Right after the open, spreads are widest and prices most volatile. See [[Spreads Slippage and Market Impact]].
- Strategies that "enter at the open" should decide: participate in the auction (one price, no spread) or trade in the first minutes (spread + slippage)?

## Extended hours
- Pre-market and after-hours are much thinner than the regular session; research on after-hours trading found effective spreads are wider there. Cboe EDGX has also launched 23x5 US equities trading.
- Keep strategies to regular hours unless specifically designed otherwise. Many data feeds and paper simulators handle extended hours poorly.

## Off-exchange volume
- About half of US equity volume trades off-exchange (dark pools, wholesalers). Cboe reported TRF volume at 49.9% of consolidated volume in Oct 2026. Volume-based signals ([[Relative Volume and Stocks in Play]], [[VWAP]]) should use consolidated (SIP) volume, not single-exchange volume. See [[Market Data Providers]].

## Engine implementation notes
- Model MOC/MOO orders explicitly: submission deadline, fill at official close/open price, no spread.
- If a strategy uses the close price in its signal *and* trades at the close, that's look-ahead unless the signal is computed before the MOC cutoff. See [[Look-Ahead and Survivorship Bias]].

## Related
- [[Cost Model for the Engine]]
- [[Market Microstructure Basics]]

## Sources
- NYSE closing auction timeline: https://www.nyse.com/theclose
- NYSE closing process fact sheet: https://www.nyse.com/publicdocs/nyse/NYSE_Auctions_Closing_Process_Fact_Sheet.pdf
- NYSE on its closing auction size: https://www.nyse.com/research/insights/the-busiest-room-on-wall-street
- Nasdaq closing cross FAQ: https://m.nasdaqtrader.com/content/ETFs/closing_cross_faqs.pdf
- State Street on closing auction share: https://www.ssga.com/us/en/institutional/insights/how-passive-investing-reshaping-microstructure
- Cboe October 2026 volume briefing: https://www.cboe.com/insights/posts/market-metrics-that-matter-u-s-cash-equities-october-volume-briefing
- After-hours trading costs (Barclay & Hendershott): https://faculty.haas.berkeley.edu/hender/After_Hours_Costs.pdf
