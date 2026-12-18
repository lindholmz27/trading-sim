---
id: noise-area-momentum-spy
name: Noise Area Intraday Momentum on SPY
status: idea
style: intraday
markets: [US-ETFs]
timeframe: 1m
evidence: moderate
code: null
params:
  symbol: SPY
  noise_lookback_days: 14
  check_times: "every :00 and :30"
  trailing_stop: vwap_based
  volatility_target: true
  exit: market_close
tags: [momentum, intraday, trend-following, academic]
sources:
  - "Zarattini, Aziz & Barbon (2024), Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY), SSRN / SFI 24-97"
last_tested: null
---

# Noise Area Intraday Momentum on SPY

## Idea in plain English
Every day SPY wiggles around its opening price. Work out how far it *normally* wiggles by each time of day (the "noise area"). If price breaks clearly outside that band, something real is happening, so ride the move until the close or until a trailing stop hits.

## Why it might work (the mechanism)
Same drivers as [[First Half-Hour Predicts Last Half-Hour]] (rebalancing, gamma hedging), but entered earlier in the day when an imbalance shows up instead of waiting for the last 30 minutes.

## Exact entry rules
(Summarized from the paper and secondary write-ups. Verify the formulas in the paper before coding.)
- For each minute-of-day, compute the average absolute move from the open to that minute over the last 14 days. Upper/lower boundaries = today's open (adjusted for overnight gap) ± that average move.
- Check only at :00 and :30 each hour to reduce noise trades.
- Price above upper boundary → long. Below lower boundary → short.

## Exact exit rules
- Trailing stop based on the boundary and/or [[VWAP]].
- Flat at the close. No overnight positions.

## Position sizing
Volatility-targeted: size inversely to recent SPY volatility so each day risks roughly the same amount.

## When it should work / when it should fail
- Works: trending days, high-VIX periods.
- Fails: whipsaw days that break out and snap back.

## Known weaknesses
- More moving parts than the simple half-hour rule, so more room for [[Backtest Overfitting]].
- Results depend on cost assumptions; the paper tests sensitivity to commissions and slippage.

## Evidence summary
- Paper (May 2007–Apr 2024): net of assumed costs, total return 1,985%, 19.6% annualized, Sharpe 1.33, max drawdown about -25%.
- Placed 4th in the Quantpedia Awards 2025.
- Several public TradingView recreations exist; no rigorous independent out-of-sample replication found yet.

## Open questions to test
- Long-only variant.
- Performance from mid-2024 onward (post-publication).
- Does checking every 30 minutes vs. every 15/60 matter? (Sensitivity, not optimization.)

## Sources
- Paper on EconPapers: https://econpapers.repec.org/RePEc:chf:rpseri:rp2497
- CXO Advisory summary: https://www.cxoadvisory.com/momentum-investing/complex-intraday-time-series-momentum-strategy-applied-to-spy/

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
