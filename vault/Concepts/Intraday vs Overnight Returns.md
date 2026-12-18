---
type: concept
tags: [mechanism, intraday, overnight]
---

# Intraday vs Overnight Returns

## In one sentence
A stock's return can be split into the overnight part (close to next open) and the intraday part (open to close), and they behave very differently.

## Details
- Lou, Polk & Skouras (2019) found strong persistence in both overnight and intraday components of individual stock returns, plus an offsetting reversal between them that lasts for years.
- Across 14 trading strategies, profits came **either entirely overnight or entirely intraday**, often with opposite signs. Momentum and reversal profits were earned overnight.
- Their explanation: different "clienteles." Individual investors tend to trade around the open; institutions trade during the day and against momentum.
- Gaps at the open partly reverse during the day (see [[Overnight Gap Fade]]), though one recent study concluded this is not an exploitable inefficiency.

## Why it matters for this project
- A pure day-trading account (flat every night) **cannot earn the overnight part** of returns. If a strategy's edge is overnight, day-trading it captures nothing.
- When testing swing strategies, the engine should report P&L split into overnight vs intraday so you can see where the edge lives.

## Related
- [[Momentum vs Reversal by Horizon]]
- [[Intraday Momentum and Gamma Hedging]]

## Sources
- Lou, Polk & Skouras (2019), JFE: https://researchonline.lse.ac.uk/id/eprint/87481
