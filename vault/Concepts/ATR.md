---
type: concept
tags: [indicator, volatility]
---

# ATR (Average True Range)

## In one sentence
A measure of how much a stock typically moves per bar (usually per day), used to set stops and size positions.

## Details
- **True range** for a bar = the largest of: high − low; |high − previous close|; |low − previous close|. This captures gaps.
- **ATR** = average of true range over N bars (commonly 14), simple or Wilder-smoothed.
- Expressed in price units (dollars), not percent. Divide by price for a % version to compare stocks.

## Used in
- [[ORB Stocks in Play]]: stop at 10% of 14-day ATR; ATR also used as a universe filter.
- [[Position Sizing and Risk of Ruin]]: volatility-based sizing.

## Implementation notes
- For intraday strategies, use **daily** ATR from prior days only (not including today).

## Related
- [[Position Sizing and Risk of Ruin]]
