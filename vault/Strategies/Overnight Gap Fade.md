---
id: overnight-gap-fade
name: Overnight Gap Fade
status: idea
style: intraday
markets: [US-equities]
timeframe: 5m
evidence: weak
code: null
params:
  min_gap_pct: 2.0
  entry: after_first_5m
  target: prior_close
  exit: market_close
tags: [mean-reversion, intraday, gaps, popular-retail]
sources:
  - "University of Turku thesis on overnight-to-intraday reversal, US stocks 2011–2024"
last_tested: null
---

# Overnight Gap Fade

## Idea in plain English
When a stock opens well above (or below) yesterday's close, bet that part of that gap gets "filled" during the day. Short big gap-ups, buy big gap-downs, target yesterday's close.

## Why it might work (the mechanism)
Opening prices can overshoot because overnight orders pile up and get executed at once. Some of that overshoot reverses as normal trading resumes. See [[Intraday vs Overnight Returns]].

## Exact entry rules
- Gap ≥ `min_gap_pct` vs prior close.
- Wait for the first 5-minute bar; enter against the gap if that bar doesn't extend it.
- **Exclude gaps caused by earnings or major news** (those are the stocks in [[ORB Stocks in Play]], which tend to *continue*).

## Exact exit rules
- Target: prior close (gap filled). Stop: beyond the opening extreme. Time exit: close.

## Position sizing
Fixed fractional by stop distance.

## When it should work / when it should fail
- Works: no-news gaps, small overreactions.
- Fails: news-driven gaps (they run). Directly conflicts with the ORB-on-stocks-in-play idea.

## Known weaknesses
- Popular retail folklore ("gaps always fill") with thin rigorous support.
- A public TradingView test on three tech stocks lost money despite a 60%+ win rate (a classic "high win rate, negative expectancy" case). See [[Expectancy and Performance Metrics]].
- The reversal is strongest in small, illiquid stocks, exactly where costs are highest.

## Evidence summary
- A 2011–2024 US stock study found a robust overnight-to-intraday reversal, but concluded it is a structural feature of opening price formation **rather than an exploitable inefficiency**.
- Rated **weak**.

## Open questions to test
- Does a news filter separate "fade" gaps from "go" gaps?
- Useful mainly as a test case showing how a high win rate can hide losses.

## Sources
- Thesis (Univ. of Turku): https://www.utupub.fi/bitstreams/88057d2a-1ee8-4c05-9592-c535a21b502c/download
- TradingView gap-fill test: https://www.tradingview.com/script/ghocsiv7/

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
