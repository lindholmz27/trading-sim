---
id: pairs-trading-distance
name: Pairs Trading (Distance Method)
status: idea
style: swing
markets: [US-equities, US-ETFs]
timeframe: 1d
evidence: decayed
code: null
params:
  formation_months: 12
  trading_months: 6
  entry_z: 2.0
  exit_z: 0.0
  top_pairs: 20
tags: [mean-reversion, stat-arb, market-neutral, swing, academic]
sources:
  - "Gatev, Goetzmann & Rouwenhorst (2006), Pairs Trading: Performance of a Relative-Value Arbitrage Rule, RFS 19(3)"
  - "Do & Faff (2010), Does Simple Pairs Trading Still Work?, FAJ 66(4)"
last_tested: null
---

# Pairs Trading (Distance Method)

## Idea in plain English
Find two stocks whose prices have moved together closely for a year (e.g. two similar companies). When they drift apart unusually far, buy the cheap one and short the expensive one, betting they converge again.

## Why it might work (the mechanism)
Temporary, non-fundamental divergences between near-substitutes get corrected. Market-neutral: profit doesn't depend on market direction.

## Exact entry rules
- Formation (12 months): normalize prices; find pairs with smallest sum of squared differences.
- Trading (next 6 months): open when the spread exceeds 2 standard deviations.

## Exact exit rules
- Close when the spread crosses back to zero, or at the end of the trading period.
- Add a stop for pairs that diverge permanently (a merger, a broken business).

## Position sizing
Dollar-neutral per pair; equal risk across pairs.

## When it should work / when it should fail
- Historically **most profitable during market turmoil**.
- Fails when one leg's fundamentals change permanently.

## Known weaknesses
- Requires shorting (margin account, borrow costs).
- Two legs means double the transaction costs.

## Evidence summary
- GGR: 1962–2002, up to ~11% annualized excess return for top-pair portfolios.
- **Declining:** Do & Faff found mean monthly excess return of top-20 pairs fell from 0.86% (1962–1988) to 0.37% (1989–2002) to 0.24% (2003–2009).
- Rated **decayed**. Cointegration-based and sector-restricted versions are common modern variants.

## Open questions to test
- ETF pairs (e.g. similar sector ETFs) for lower cost and simpler borrow.
- Probably a later-phase strategy since it needs short selling.

## Sources
- Do & Faff (2010): https://econpapers.repec.org/RePEc:taf:ufajxx:v:66:y:2010:i:4:p:83-95
- GGR (NBER version): https://nber.org/papers/w7032

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
