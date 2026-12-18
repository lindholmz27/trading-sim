---
id: end-of-day-reversal-stocks
name: End-of-Day Reversal in Individual Stocks
status: idea
style: intraday
markets: [US-equities]
timeframe: 30m
evidence: moderate
code: null
params:
  rank_window: "open_to_15:30"
  trade_window: "15:30_to_16:00"
  bucket: bottom_decile_losers
tags: [mean-reversion, intraday, cross-sectional, academic]
sources:
  - "Baltussen, Da & Soebhag (2025), End-of-Day Reversal, working paper"
last_tested: null
---

# End-of-Day Reversal in Individual Stocks

## Idea in plain English
At the *market* level the last half-hour tends to continue the day's direction ([[First Half-Hour Predicts Last Half-Hour]]). At the *individual stock* level the opposite happens: the day's biggest losers tend to bounce in the last 30 minutes. Buy the worst intraday losers at 3:30 p.m., sell at the close.

## Why it might work (the mechanism)
The authors find the effect comes mainly from buying pressure on intraday losers, and that it is **not** explained by liquidity or gamma hedging. They point to attention-driven trading and institutional rebalancing instead.

## Exact entry rules
- At 15:30 ET, rank a liquid universe by return from the open (or prior close) to 15:30.
- Buy the bottom decile (biggest losers). Optional: short the top decile.

## Exact exit rules
- Sell at the close.

## Position sizing
Equal-weight across the bucket; cap per-stock size.

## When it should work / when it should fail
- To be determined by testing. Check whether it's stronger on high-volatility days.

## Known weaknesses
- Needs intraday data on many stocks.
- Many small positions held 30 minutes means costs per trade matter a lot.
- Intraday losers may be losing for a real reason (bad news). Consider excluding stocks with news or earnings that day.

## Evidence summary
- Paper reports the reversal is economically and statistically highly significant and distinct from market intraday momentum.
- Recent (2025) working paper, so no long post-publication track record.

## Open questions to test
- Long-only losers bucket in liquid large caps only.
- Combine with the market-level signal: buy losers only on days the market signal is also positive?

## Sources
- Working paper (Notre Dame): https://www3.nd.edu/~zda/EOD.pdf

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
