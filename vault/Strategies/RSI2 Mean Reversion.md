---
id: rsi2-mean-reversion
name: RSI(2) Pullback Mean Reversion (Connors)
status: idea
style: swing
markets: [US-ETFs, US-equities]
timeframe: 1d
evidence: moderate
code: null
params:
  trend_sma: 200
  rsi_period: 2
  entry_rsi_below: 5
  exit_sma: 5
  allow_short: false
tags: [mean-reversion, swing, pullback, connors, popular]
sources:
  - "Connors & Alvarez, Short Term Trading Strategies That Work (2008)"
  - "StockCharts ChartSchool, RSI(2)"
last_tested: null
---

# RSI(2) Pullback Mean Reversion

## Idea in plain English
In a long-term uptrend, buy sharp short-term dips and sell on the bounce. "Uptrend" = price above its 200-day moving average. "Sharp dip" = a 2-period [[RSI]] below 5. Exit when price closes back above its 5-day average. Trades usually last only a few days.

## Why it might work (the mechanism)
Short-term overreaction in otherwise healthy markets; liquidity providers get paid to absorb panic selling. See [[Momentum vs Reversal by Horizon]].

## Exact entry rules
- Close > 200-day SMA.
- RSI(2) < 5 (variants use < 10).
- Enter at the close (or next open; test both, and next open is the honest default per the spec's fill model).

## Exact exit rules
- Close > 5-day SMA → exit.
- Connors used **no stop-loss**. Test with and without a time stop (e.g. 10 days) and a catastrophic stop.
- Short side (RSI(2) > 95 below the 200-day) is optional and historically weaker.

## Position sizing
Fixed fraction; consider scaling in on deeper dips only after testing.

## When it should work / when it should fail
- Works: bull markets with normal pullbacks.
- Fails: the start of a bear market, when "dips" keep going (2018 and 2022 were bad years in one public test).

## Known weaknesses
- No stop means occasional large losses: a high win rate with a fat left tail. See [[Expectancy and Performance Metrics]].
- Low time in market. One 2016–2026 S&P 500 backtest returned about +18% total vs about +255% for buy-and-hold. It may be decent risk-adjusted but poor in absolute terms.
- Connors' original backtests (1995–2007) ignored transaction costs and data-mining corrections.

## Evidence summary
- Widely tested by practitioners; results generally hold up directionally but returns have shrunk.
- Rated **moderate**: robust idea, modest edge, decayed.

## Open questions to test
- Apply to a basket of liquid ETFs and stocks to raise trade count and exposure.
- Variants: Double 7 (close at a 7-day low), cumulative RSI. Compare as a family, not by cherry-picking the best.

## Sources
- StockCharts ChartSchool: https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/rsi-2
- CXO notes on Connors' book: https://cxoadvisory.com/technical-trading/a-few-notes-on-short-term-trading-strategies-that-work
- Backtrex 2016–2026 S&P test: https://backtrex.com/en/backtests/connors-rsi-2-sp-500

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
