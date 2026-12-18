---
type: concept
tags: [costs, execution, realism]
---

# Transaction Costs and Slippage

## In one sentence
Every trade costs money beyond commissions, and for short-term strategies those costs often decide whether a real pattern makes or loses money.

## Details
Cost components per trade:
- **Commission**: often zero for US stocks at many brokers, but not always (and not for options/futures).
- **Regulatory fees** on sales (SEC and FINRA fees): small, but rates change. Look up current rates before coding.
- **Bid-ask spread**: buying at the ask and selling at the bid. You pay roughly half the spread each way. Wider at the open, at the close for illiquid names, and in small caps.
- **Slippage**: filling worse than the price you saw, because the price moved or your order ate through the order book. Worst for stop orders (they trigger into momentum) and market orders in fast markets.
- **Market impact**: your own order moving the price. Small for a small account in liquid ETFs, but real for thin stocks.
- **Borrow fees** for short sales; can be large for hard-to-borrow stocks.
- **Missed fills**: limit orders that never fill, often on the trades that would have been winners.

The rule of thumb: **cost per trade × trades per year** must be well below the gross edge. Intraday strategies trade hundreds of times a year, so even 2–3 basis points per side adds up.

## Real example
The index ETF opening range breakout ([[ORB Index ETF]]) was independently replicated: the gross pattern matched the paper almost exactly, but after costs no market tested was distinguishable from zero.

## Why it matters for this project
- Default the simulator's costs to **pessimistic** (spec section 5.3).
- Run the **cost stress test** (2× costs) on every strategy. If it dies, it was never robust.
- During paper trading, measure *actual* fill price vs. signal price. Feed that back into the backtest cost model.

## Related
- [[Cost Model for the Engine]]: proposed default numbers
- [[Fees and Regulatory Costs]] · [[Spreads Slippage and Market Impact]] · [[Auctions and Order Timing]]
- [[Market Microstructure Basics]]
- [[Expectancy and Performance Metrics]]

## Sources
- Replication blog: https://www.mql5.com/en/blogs/post/776235
