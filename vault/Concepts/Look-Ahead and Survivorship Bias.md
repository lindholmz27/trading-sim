---
type: concept
tags: [testing, pitfalls, data]
---

# Look-Ahead and Survivorship Bias

## In one sentence
Two common backtest bugs that make results look better than reality: using information you wouldn't have had yet, and testing only on stocks that still exist today.

## Details
**Look-ahead bias**: the strategy "sees the future." Common forms:
- Signal uses today's close, but the trade is filled *at* today's close. In reality you can't know the close until it's over. Fill at the next bar's open, or use a market-on-close order *and* compute the signal from data before the auction.
- Using the day's high/low to decide an intraday entry before that high/low actually happened.
- Using adjusted prices or index membership as of today for past dates.
- Using data that was revised later (earnings restatements, economic data).
- Computing indicators on the whole dataset (e.g. normalizing by the full-sample mean).

**Survivorship bias**: testing only on stocks that exist today. The ones that went bankrupt or were delisted are missing, so the past looks rosier, especially for mean-reversion strategies that buy losers (some losers went to zero).
- Fix: use a survivorship-free dataset including delisted symbols, and historical index membership.
- ETFs are mostly immune if the ETF existed throughout the test, which is one reason to start with ETF strategies.

**Selection bias**: choosing the test period or symbols *after* seeing how they performed.

## Why it matters for this project
- The spec requires the engine enforce "no look-ahead" structurally: strategies receive only data up to the current bar, and market orders fill at the next bar.
- Before testing single-stock strategies ([[ORB Stocks in Play]], [[Cross-Sectional Momentum]], [[Short-Term Reversal]]), confirm the data source includes delisted stocks.

## Related
- [[Backtest Overfitting]]
- [[Transaction Costs and Slippage]]

## Sources
- General backtesting practice. See also the references in [[Backtest Overfitting]].
