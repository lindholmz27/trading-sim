---
id: ma-range-breakout-classic
name: Classic Moving Average & Trading-Range Breakout Rules
status: idea
style: swing
markets: [US-ETFs]
timeframe: 1d
evidence: decayed
code: null
params:
  ma_short: 1
  ma_long: 200
  range_lookback: 50
  band_pct: 0.01
tags: [trend-following, technical, swing, academic, decayed]
sources:
  - "Brock, Lakonishok & LeBaron (1992), Simple Technical Trading Rules and the Stochastic Properties of Stock Returns, Journal of Finance 47(5)"
  - "Sullivan, Timmermann & White, Data-Snooping, Technical Trading Rule Performance, and the Bootstrap"
  - "Urquhart, Gebka & Hudson (2015), How Exactly Do Markets Adapt?"
last_tested: null
---

# Classic Moving Average & Trading-Range Breakout Rules

## Idea in plain English
Two of the oldest technical rules:
1. **Moving average:** be long when price is above its long moving average (e.g. 200-day), out (or short) when below.
2. **Trading-range breakout:** buy when price breaks above its recent high (e.g. 50-day), sell when it breaks below its recent low.

## Why it might work (the mechanism)
Trends persist (see [[Time-Series Trend Following]]).

## Exact entry rules
- MA rule: price crosses above MA(200) by at least `band_pct` → buy.
- Range rule: close > highest high of last 50 days → buy.

## Exact exit rules
- Opposite signal, or a fixed holding period (the 1992 paper tested 10-day holds for some rules).

## Position sizing
Fixed fraction; volatility scaling optional.

## When it should work / when it should fail
- Works: long trends. Fails: sideways markets (many false signals).

## Known weaknesses
- **Edge has faded.** The famous 1992 result (Dow, 1897–1986) found buy signals beat sell signals. Later work found MA-rule predictability diminished in developed markets over 1987–2013.
- Classic example of data snooping: Sullivan, Timmermann & White re-tested a huge universe of rules on 100 years of Dow data, explicitly correcting for the fact that many rules were tried.

## Evidence summary
- Historically strong, now **decayed** for prediction.
- Still useful as a **regime filter** (e.g. the 200-day filter inside [[RSI2 Mean Reversion]]) and as a simple drawdown reducer.

## Open questions to test
- Use as a filter on other strategies rather than a standalone signal.

## Sources
- BLL (1992): https://econpapers.repec.org/RePEc:bla:jfinan:v:47:y:1992:i:5:p:1731-64
- STW data-snooping paper: https://www.fmg.ac.uk/sites/default/files/2020-11/dp303.pdf
- Urquhart et al.: https://eprints.soton.ac.uk/377140/1/Urquhart_How.pdf

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
