---
type: concept
tags: [indicator, intraday]
---

# VWAP (Volume-Weighted Average Price)

## In one sentence
The average price paid for a stock so far today, weighted by how much traded at each price.

## Details
- Formula: Σ(typical price × volume) ÷ Σ(volume), accumulated from the session open. Typical price is usually (high + low + close) ÷ 3 per bar.
- Resets every day at the open (session-anchored). "Anchored VWAP" variants start from a chosen event instead.
- Institutions often judge execution quality against VWAP, which is one reason prices react around it.
- Price above VWAP: today's buyers are on average in profit; below: on average at a loss.

## Used in
- [[VWAP Trend]] (long above, short below)
- [[Noise Area Intraday Momentum SPY]] (VWAP-based trailing stop)

## Implementation notes
- Compute only from bars up to the current one (no look-ahead).
- Decide whether to include pre-market volume; most versions use regular-session only.

## Related
- [[Market Microstructure Basics]]
