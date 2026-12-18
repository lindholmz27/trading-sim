---
type: concept
tags: [regimes, risk]
---

# Market Regimes

## In one sentence
Markets alternate between conditions (trending vs choppy, calm vs volatile, rising vs falling), and most strategies only work in some of them.

## Details
Simple regime labels the engine can compute without look-ahead:
- **Trend:** price above/below its 200-day average (see [[Moving Average and Range Breakout]]).
- **Volatility:** recent realized volatility (or VIX level) vs its own history, e.g. top/bottom third.
- **Direction:** trailing 1–3 month market return.

Known regime dependencies from the research in this vault:
- Intraday momentum is stronger when early-session volatility and volume are high ([[First Half-Hour Predicts Last Half-Hour]]).
- Momentum crashes happen in "panic states" after market declines with high volatility ([[Cross-Sectional Momentum]]).
- Pairs trading did best in turmoil ([[Pairs Trading]]).
- Trend following did best in extreme markets ([[Time-Series Trend Following]]).
- Buy-the-dip strategies suffer at the start of bear markets ([[RSI2 Mean Reversion]]).

## Why it matters for this project
- Analytics should split results by regime (spec 5.6). A strategy that only made money in one regime is a regime bet, not an edge.
- Regime filters are tempting overfitting knobs. Decide them *before* testing, from the research, not after looking at results.
- Combining strategies that work in different regimes can smooth the account's growth.

## Related
- [[Backtest Overfitting]]
- [[Momentum vs Reversal by Horizon]]

## Sources
- See linked strategy notes.
