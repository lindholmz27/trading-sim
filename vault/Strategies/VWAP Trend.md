---
id: vwap-trend-qqq
name: VWAP Trend Following (QQQ)
status: idea
style: intraday
markets: [US-ETFs]
timeframe: 1m
evidence: weak
code: null
params:
  symbol: QQQ
  bar: 1m
  vwap_anchor: session_open
  allow_short: true
  exit: market_close
tags: [trend-following, intraday, vwap, academic, high-turnover]
sources:
  - "Zarattini & Aziz (2023), Volume Weighted Average Price (VWAP): The Holy Grail for Day Trading Systems, SSRN 4631351"
last_tested: null
---

# VWAP Trend Following (QQQ)

## Idea in plain English
Be long QQQ whenever its 1-minute close is above the day's [[VWAP]], and short whenever it's below. Flat at the close.

## Why it might work (the mechanism)
VWAP is the average price everyone paid today. Price persistently above it means buyers are in control, and vice versa. The strategy is a pure intraday trend follower.

## Exact entry rules
- Session-anchored VWAP, reset at 09:30 ET, using typical price (H+L+C)/3 weighted by volume.
- 1-minute close above VWAP → long. Below → short.

## Exact exit rules
- Flip on the opposite signal. Flat at the close.

## Position sizing
Fixed fraction of equity. The paper also tests TQQQ (3x leveraged), which greatly amplifies risk.

## When it should work / when it should fail
- Works: strong trend days.
- Fails badly: choppy days where price crosses VWAP dozens of times. Every crossing is a round trip paying the spread.

## Known weaknesses
- **Extremely high turnover.** Replications show portfolio turnover above 2,000%. Any underestimate of slippage destroys the result.
- One public QuantConnect implementation shows a ~49% drawdown, so implementations vary a lot.
- Paper co-authored by a day-trading educator; strong marketing framing ("Holy Grail"). Treat claims skeptically.

## Evidence summary
- Paper (Jan 2018–Sep 2023, QQQ): reports large outperformance; a public reproduction cites a Sharpe around 2.1 and ~671% total return.
- No independent out-of-sample confirmation found.
- Rated **weak** because of cost sensitivity, short test window, and lack of independent replication.

## Open questions to test
- Add a minimum distance from VWAP (a buffer band) to cut whipsaws. Does the edge survive?
- Only take signals at fixed times (like [[Noise Area Intraday Momentum SPY]]).
- Cost stress test is the key experiment here.

## Sources
- Concretum summary: https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/
- QuantConnect discussion "not so fast": https://www.quantconnect.com/forum/discussion/16706/

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
