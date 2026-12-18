---
type: concept
tags: [indicator, trend]
---

# Moving Averages

## In one sentence
The average price over the last N bars, used to smooth noise and define trend.

## Details
- **SMA** (simple): equal weight to each bar. **EMA** (exponential): more weight on recent bars, reacts faster.
- Common uses:
  - **Trend filter:** price above the 200-day SMA = long-term uptrend.
  - **Crossovers:** fast MA crossing slow MA as an entry/exit signal (see [[Example - MA Crossover]]).
  - **Exit trigger:** close above the 5-day SMA in [[RSI2 Mean Reversion]].
- Always lag price: they confirm trends after they've started.

## Evidence
- Strong historical results (1897–1986 Dow) but predictive power has diminished since. See [[Moving Average and Range Breakout]].

## Implementation notes
- Needs N bars of warm-up before the first valid value; the engine should not trade before indicators are ready.

## Related
- [[RSI]]
- [[Market Regimes]]
