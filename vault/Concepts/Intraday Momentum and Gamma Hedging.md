---
type: concept
tags: [mechanism, intraday, momentum]
---

# Intraday Momentum and Gamma Hedging

## In one sentence
Late in the day, the market tends to keep moving in the direction it has already moved, partly because options dealers and leveraged ETFs are forced to trade in that direction to hedge.

## Details
- **Short gamma:** a dealer who has sold options must buy more of the underlying as it rises and sell as it falls to stay hedged. That hedging *pushes price further in the same direction*.
- **Leveraged ETFs** (e.g. 3x funds) rebalance near the close in the direction of the day's move, for the same reason.
- Baltussen, Da, Lammers & Martens (2021): across 60+ futures markets (equities, bonds, commodities, currencies), 1974–2020, the return from the prior close to 30 minutes before the close predicts the last 30 minutes. The effect is linked to gamma-hedging demand, and **reverts over the following days**.
- Gao et al. (2018) found the same pattern in SPY with the first half-hour as the signal.

## Contrast
- At the **individual stock** level, the last half-hour shows *reversal*, not momentum. See [[End-of-Day Reversal]].

## Why it matters for this project
- Gives a *reason* for [[First Half-Hour Predicts Last Half-Hour]] and [[Noise Area Intraday Momentum SPY]] to work, which is reassuring vs. a pure data-mined pattern.
- Implies: close intraday momentum trades at the close; don't hold overnight (the effect reverses).
- The strength may vary with options market positioning, which is a possible future regime filter.

## Related
- [[Market Regimes]]
- [[Momentum vs Reversal by Horizon]]

## Sources
- Baltussen et al. (2021): https://pure.eur.nl/en/publications/hedging-demand-and-market-intraday-momentum/
- Alpha Architect summary: https://alphaarchitect.com/hot-topic-does-gamma-hedging-actually-affect-stock-prices/
