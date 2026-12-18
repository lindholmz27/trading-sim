---
id: intraday-momentum-last-half-hour
name: First Half-Hour Predicts Last Half-Hour (Market Intraday Momentum)
status: idea
style: intraday
markets: [US-ETFs, futures]
timeframe: 30m
evidence: strong
code: null
params:
  symbol: SPY
  signal_window: "prev_close_to_10:00"
  trade_window: "15:30_to_16:00"
  min_abs_signal_return: 0.0
tags: [momentum, intraday, academic, market-level]
sources:
  - "Gao, Han, Li & Zhou (2018), Market Intraday Momentum, Journal of Financial Economics 129(2)"
  - "Baltussen, Da, Lammers & Martens (2021), Hedging Demand and Market Intraday Momentum, JFE 142"
last_tested: null
---

# First Half-Hour Predicts Last Half-Hour

## Idea in plain English
Measure the market's return from yesterday's close to 10:00 a.m. If it's positive, buy the index ETF at 3:30 p.m. and sell at the 4:00 close. If negative, short (or stay flat in a long-only version).

## Why it might work (the mechanism)
- Some institutions rebalance early, others late, in the same direction.
- Options market makers and leveraged ETFs who are "short gamma" must buy into rallies and sell into declines late in the day to hedge. See [[Intraday Momentum and Gamma Hedging]].
- Information arriving overnight/early is absorbed in stages.

## Exact entry rules
- At 15:30 ET, compute return from previous close to 10:00 ET.
- Positive → long SPY at 15:30. Negative → short (or flat).
- Variant from the paper: also use the second-to-last half-hour return as an extra predictor.

## Exact exit rules
- Exit at the close (16:00). No stop in the original; add a protective stop for safety.

## Position sizing
One position per day. Consider volatility scaling (smaller size when recent volatility is high).

## When it should work / when it should fail
- Paper: predictability is stronger when early volatility and volume are high, and around news/macro days.
- Weak on quiet days.

## Known weaknesses
- Only 30 minutes of exposure per day, so the edge per trade is small. Costs and the closing auction matter a lot.
- Predictive R² is low (1.6% in the paper). That is meaningful in finance, but most individual days are still coin-flips.
- The effect partially reverses over the following days (Baltussen et al.), so don't hold overnight.

## Evidence summary
- Gao et al.: SPY 1993–2013, first half-hour (from prior close) significantly predicts last half-hour; robust to reasonable costs in their tests.
- Baltussen et al.: over 60 futures across equities, bonds, commodities and currencies, 1974–2020, found the same "market intraday momentum" everywhere, linked to gamma hedging.
- Replicated across 16 developed equity markets (12 of 16 significant) and in Chinese commodity futures.
- One of the best-replicated intraday effects in the literature.

## Open questions to test
- Long-only version in a cash account.
- Does adding a minimum-signal threshold (skip tiny first-half-hour moves) help after costs?
- Use market-on-close orders vs. 15:59 market orders: which fills better in simulation and paper?

## Sources
- Gao, Han, Li & Zhou (2018): https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:2:p:394-414
- Baltussen et al. (2021): https://pure.eur.nl/en/publications/hedging-demand-and-market-intraday-momentum/
- QuantConnect recreation: https://www.quantconnect.com/research/15348/intraday-etf-momentum/p1

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
