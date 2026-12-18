---
id: cross-sectional-momentum
name: Cross-Sectional Stock Momentum
status: idea
style: swing
markets: [US-equities]
timeframe: 1d
evidence: strong
code: null
params:
  formation_months: 12
  skip_months: 1
  hold_months: 1
  top_fraction: 0.1
  crash_filter: true
tags: [momentum, cross-sectional, swing, academic, crash-risk]
sources:
  - "Jegadeesh & Titman (1993), Returns to Buying Winners and Selling Losers"
  - "Daniel & Moskowitz (2016), Momentum Crashes, Journal of Financial Economics 122(2)"
last_tested: null
---

# Cross-Sectional Stock Momentum

## Idea in plain English
Rank stocks by their return over the past 12 months, skipping the most recent month. Buy the top group (and short the bottom group in a long/short version). Hold for a month, then re-rank.

## Why it might work (the mechanism)
Under-reaction to news and herding. Stocks that have done well over 3–12 months tend to keep doing well for a while. The most recent month is skipped because it tends to *reverse* (see [[Short-Term Reversal]]).

## Exact entry rules
- Monthly: rank by return from t-12 to t-1 months.
- Long top decile (long-only version for a cash account).

## Exact exit rules
- Rebalance monthly.
- **Crash filter (from Daniel & Moskowitz):** reduce or stop when the market has fallen sharply and volatility is high ("panic states").

## Position sizing
Equal-weight or volatility-weighted within the bucket.

## When it should work / when it should fail
- Works: steady markets.
- **Fails violently at market rebounds after crashes.** In March–May 2009, the past-loser decile rose 163% while past winners gained 8%.

## Known weaknesses
- Negatively skewed: steady gains, rare severe crashes. The exact "small gains, big rare loss" pattern to watch for. See [[Expectancy and Performance Metrics]].
- Needs a survivorship-free stock universe to backtest honestly. See [[Look-Ahead and Survivorship Bias]].
- Monthly turnover in many stocks adds costs.

## Evidence summary
- Documented for decades across many countries and asset classes.
- Daniel & Moskowitz: crashes are partly forecastable; a dynamic version roughly doubled the Sharpe ratio of static momentum.
- Rated **strong** as a long-run effect, with serious crash risk.

## Open questions to test
- Long-only, large-cap only, with crash filter vs. without.
- Sector-ETF version (rank ~11 sector ETFs instead of thousands of stocks), which is much cheaper on data.

## Sources
- Daniel & Moskowitz (NBER): https://www.nber.org/papers/w20439
- Chicago Booth Review summary: https://www.chicagobooth.edu/review/understanding-momentum-crashes

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
