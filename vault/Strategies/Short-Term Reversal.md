---
id: short-term-reversal
name: Short-Term (Weekly/Monthly) Reversal
status: idea
style: swing
markets: [US-equities]
timeframe: 1d
evidence: moderate
code: null
params:
  formation_days: 5
  hold_days: 5
  bucket: bottom_decile_losers
  turnover_filter: low_turnover_only
tags: [mean-reversion, swing, cross-sectional, academic, liquidity]
sources:
  - "Jegadeesh (1990); Lehmann (1990)"
  - "Medhat & Schmeling, Short-term Momentum (CEPR DP15857)"
  - "Da, Liu & Schaumburg, Decomposing Short-Term Return Reversal (NY Fed SR 513)"
last_tested: null
---

# Short-Term Reversal

## Idea in plain English
Stocks that fell the most over the past week or month tend to bounce over the next week or month, and recent big winners tend to give some back. Buy recent losers, hold briefly.

## Why it might work (the mechanism)
Mostly **liquidity provision**: someone had to sell urgently, pushing price below fair value, and you get paid for taking the other side. Not necessarily mispricing.

## Exact entry rules
- Weekly: rank liquid stocks by past-5-day return; buy the bottom decile.
- **Important nuance (Medhat & Schmeling):** the reversal shows up in *low-turnover* stocks. *High-turnover* stocks show the opposite, short-term **momentum**. Filter on turnover.
- Exclude stocks that fell on earnings/news (fundamental drops reverse less).

## Exact exit rules
- Hold 5 days, re-rank.

## Position sizing
Equal-weight, many small positions; cap per name.

## When it should work / when it should fail
- Works: when liquidity is scarce and forced selling is common.
- Fails: when losers are losing for real fundamental reasons.

## Known weaknesses
- Very transaction-intensive. Early research noted the profits may partly reflect bid-ask bounce and price pressure rather than tradeable edge.
- Requires a broad, survivorship-free universe.

## Evidence summary
- Classic, long-documented effect (1-week and 1-month horizons).
- NY Fed decomposition finds reversal is pervasive and larger than previously documented once you isolate the non-fundamental part.
- Rated **moderate**: real, but costs and implementation decide everything.

## Open questions to test
- Large-cap only, low-turnover only, with a news filter.
- Compare with [[RSI2 Mean Reversion]], which is a single-asset cousin of the same idea.

## Sources
- Medhat & Schmeling: https://repec.cepr.org/repec/cpr/ceprdp/DP15857.pdf
- NY Fed SR 513: https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr513.html

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
