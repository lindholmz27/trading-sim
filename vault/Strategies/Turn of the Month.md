---
id: turn-of-month
name: Turn-of-the-Month Effect
status: idea
style: swing
markets: [US-ETFs]
timeframe: 1d
evidence: moderate
code: null
params:
  symbol: SPY
  enter: last_trading_day_of_month_open
  exit: third_trading_day_of_next_month_close
tags: [calendar, seasonality, swing, academic]
sources:
  - "McConnell & Xu (2008), Equity Returns at the Turn of the Month, Financial Analysts Journal 64(2)"
  - "Lakonishok & Smidt (1988)"
last_tested: null
---

# Turn-of-the-Month Effect

## Idea in plain English
Historically a big share of stock market gains happened in a 4-day window: the last trading day of the month through the third trading day of the next month. Hold an index ETF only in that window; hold cash otherwise.

## Why it might work (the mechanism)
Unclear. Paycheck/pension flows are the obvious story, but McConnell & Xu found it wasn't explained by month-end volume or fund flows. They call it "a puzzle."

## Exact entry rules
- Buy SPY at the open (or prior close) of the last trading day of the month.

## Exact exit rules
- Sell at the close of the third trading day of the next month.

## Position sizing
Full allocation during the window (it's a timing overlay), or as one sleeve among others.

## When it should work / when it should fail
- Not tied to market regime in the paper; present in most sub-periods they tested.

## Known weaknesses
- Only ~4 days a month of exposure, so absolute returns are far below buy-and-hold.
- Very well known, so a candidate for [[Anomaly Decay After Publication]].
- Small number of trades per year (12), so it takes many years to judge statistically.

## Evidence summary
- 1926–2005 CRSP: average daily value-weighted return in the 4-day window was 0.15% vs about -0.001% on the other 16 days.
- Found in 31 of 35 countries; not limited to small or low-priced stocks or to year-ends.
- A later study found it in 8 of 9 international ETFs.

## Open questions to test
- Post-2008 performance.
- Use as a *filter* for other swing strategies (e.g. only take [[RSI2 Mean Reversion]] longs near month-end).

## Sources
- CFA Institute abstract: https://rpc.cfainstitute.org/research/financial-analysts-journal/2008/equity-returns-at-the-turn-of-the-month
- EconPapers: https://econpapers.repec.org/RePEc:taf:ufajxx:v:64:y:2008:i:2:p:49-64

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
