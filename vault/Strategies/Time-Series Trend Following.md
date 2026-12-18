---
id: tsmom-trend-following
name: Time-Series Momentum / Trend Following
status: idea
style: swing
markets: [US-ETFs, futures]
timeframe: 1d
evidence: strong
code: null
params:
  universe: [SPY, QQQ, IWM, EFA, EEM, TLT, IEF, GLD, DBC]
  lookback_months: 12
  rebalance: monthly
  vol_target_annual: 0.10
tags: [momentum, trend-following, swing, diversified, academic]
sources:
  - "Moskowitz, Ooi & Pedersen (2012), Time Series Momentum, Journal of Financial Economics 104(2)"
last_tested: null
---

# Time-Series Momentum / Trend Following

## Idea in plain English
For each market, look at its own return over the past 12 months. If positive, be long; if negative, be short or flat. Size each position so they all carry similar risk. Rebalance monthly.

## Why it might work (the mechanism)
Investors under-react to news at first, then over-react later. The paper finds returns persist for 1–12 months, then partly reverse. Hedgers pay speculators to take the other side.

## Exact entry rules
- Monthly: sign of trailing 12-month excess return per asset.
- Long if positive; short or cash if negative (long/flat is simpler for a stock/ETF account).

## Exact exit rules
- Re-evaluated monthly; no separate stops.

## Position sizing
Volatility-scaled: weight ∝ target vol ÷ asset's recent vol. This is central to the strategy.

## When it should work / when it should fail
- Works: long sustained trends, and historically **best in extreme markets** (both up and down), making it a useful diversifier.
- Fails: trendless, choppy years with sharp reversals.

## Known weaknesses
- Not a day-trading strategy: monthly holding periods. It fits the "swing / slow growth" part of the account.
- The original research used futures across 58 markets. An ETF version has fewer, more correlated markets.
- Can have multi-year flat or losing stretches.

## Evidence summary
- 58 liquid futures (equity indices, currencies, commodities, bonds): 12-month TSMOM was profitable for **every** contract examined (1985–2009 sample). Diversified portfolio had little exposure to standard factors.
- One of the most robust findings in the literature; AQR publishes updated factor data.
- Rated **strong** (as a long-horizon diversifier, not a quick-profit tool).

## Open questions to test
- ETF-only universe, long/flat. Compare 3, 6, 12-month lookbacks as a *family* (average them, don't pick the best).
- Weekly instead of monthly rebalancing for a "swing" flavor.

## Sources
- SSRN: https://papers.ssrn.com/abstract=2089463
- AQR data set: https://www.aqr.com/insights/datasets/time-series-momentum-factors-monthly

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
