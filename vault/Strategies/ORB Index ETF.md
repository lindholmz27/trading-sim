---
id: orb-index-etf
name: Opening Range Breakout on an Index ETF
status: idea
style: intraday
markets: [US-equities, US-ETFs]
timeframe: 5m
evidence: contested
code: null
params:
  symbol: QQQ
  opening_range_minutes: 5
  stop: opposite_side_of_range
  exit: market_close
tags: [momentum, breakout, intraday, academic, cautionary]
sources:
  - "Zarattini & Aziz (2023), Can Day Trading Really Be Profitable?, SSRN 4416622"
  - "Independent replication on 5 index CFDs, 2015–2026 (MQL5 blog)"
last_tested: null
---

# Opening Range Breakout on an Index ETF

## Idea in plain English
Same idea as [[ORB Stocks in Play]], but applied to one liquid index ETF (QQQ) every day. Trade the direction of the first 5-minute candle when price breaks out of it, exit at the close.

## Why it might work (the mechanism)
Early-session order flow on index products sometimes carries through the day (see [[Intraday Momentum and Gamma Hedging]]).

## Exact entry rules
- First 5-minute candle closes up → buy on break of its high. Closes down → short on break of its low.
- One trade per day.

## Exact exit rules
- Stop-loss: the opposite side of the opening range (check the paper; some versions use ATR-based stops).
- Profit target: the paper tests targets in multiples of risk ("R"), including letting it run to the close.
- Time exit: market close.

## Position sizing
Fixed fraction of equity at risk per trade. See [[Position Sizing and Risk of Ruin]].

## When it should work / when it should fail
- Works: trend days.
- Fails: range-bound, choppy days, which are most days.

## Known weaknesses
- Win rate is low (around a quarter of trades); returns depend on rare large winners.
- **Costs dominate.** The average profit per trade is small relative to the spread and slippage.

## Evidence summary
- Original paper (2016–2023, QQQ) reported outperformance vs. buy-and-hold QQQ.
- **Independent replication (index CFDs on NQ, SPX, Dow, DAX, FTSE, 2015–mid-2026)** reproduced the gross result almost exactly on Nasdaq (+0.13R per trade, ~23% hit rate), but **after costs no market was distinguishable from zero, and four of five were negative.**
- This is the textbook case for [[Transaction Costs and Slippage]]: a real pattern that doesn't pay after costs.

## Open questions to test
- Does it survive costs on QQQ/SPY specifically (tighter spreads than CFDs)?
- Is it useful as a *filter* for other strategies rather than standalone?
- Good first test of the engine's realism layer: it should reproduce the "gross yes, net no" result.

## Sources
- Zarattini & Aziz (2023), SSRN 4416622: https://papers.ssrn.com/abstract=4416622
- Replication, "gross reproduced, net zero": https://www.mql5.com/en/blogs/post/776235

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
