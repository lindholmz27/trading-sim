---
id: orb-stocks-in-play
name: Opening Range Breakout on Stocks in Play
status: idea
style: intraday
markets: [US-equities]
timeframe: 5m
evidence: moderate
code: null
params:
  opening_range_minutes: 5
  relative_volume_lookback_days: 14
  top_n_stocks: 20
  stop_atr_fraction: 0.10
  atr_lookback_days: 14
  exit: market_close
tags: [momentum, breakout, intraday, stocks-in-play, academic]
sources:
  - "Zarattini, Barbon & Aziz (2024), A Profitable Day Trading Strategy For The U.S. Equity Market, SSRN 4729284"
last_tested: null
---

# Opening Range Breakout on Stocks in Play

## Idea in plain English
Some stocks are unusually busy on a given day, usually because of company news. When one of these "in play" stocks moves strongly in the first few minutes, the move tends to continue. Trade the breakout of the first 5 minutes' range, in the direction of that first candle, only on the most unusually active stocks.

## Why it might work (the mechanism)
News creates a real supply/demand imbalance that takes time to resolve. High early volume signals that big participants are involved. Restricting to stocks in play filters out random noise breakouts on quiet stocks. See [[Relative Volume and Stocks in Play]].

## Exact entry rules
(As described in the paper and the QuantConnect replication; verify exact filters in the paper before coding.)
- Universe: liquid US stocks. The paper applies minimum filters on price, average volume and ATR. **Check the paper for exact thresholds.**
- At 9:35 ET, rank stocks by **relative volume**: volume in the first 5 minutes today ÷ average first-5-minute volume over the previous 14 days.
- Take the top 20.
- If the first 5-minute candle closed **up**: place a buy stop at the high of that candle. No shorts on that stock.
- If it closed **down**: place a sell-short stop at the low. No longs on that stock.
- Doji (open = close): no trade.

## Exact exit rules
- Stop-loss: 10% of the stock's 14-day [[ATR]] from entry.
- Take-profit: none.
- Time exit: close everything at the market close.

## Position sizing
Risk a fixed fraction of equity per trade, sized by stop distance. See [[Position Sizing and Risk of Ruin]]. The paper also caps leverage; check its exact setting.

## When it should work / when it should fail
- Works: news-driven days, earnings season, volatile markets.
- Fails: choppy days where breakouts reverse; very tight stops get hit by normal noise.

## Known weaknesses
- **Tight stops = many small losses.** Low win rate; profits come from a few big winners. Psychologically hard and sensitive to slippage on the stop.
- **Shorting** requires borrow availability; hard-to-borrow stocks may be exactly the in-play ones.
- **Slippage at the open** is high. Stop orders at breakout levels fill worse than the trigger price.
- Needs **minute data for thousands of stocks** to compute relative volume, which is a real data cost.
- A cash account under T+1 settlement can't recycle capital the same day. See [[US Trading Rules to Know]].

## Evidence summary
- Paper (2016–2023, 7,000+ US stocks): restricting ORB to stocks in play was a big improvement even after costs. Top-20 portfolio: total net return over 1,600%, Sharpe 2.81, vs 198% for passive S&P 500 over the same period.
- 5-minute range was the best of the durations they tested (also tried 15, 30, 60).
- QuantConnect published an independent recreation with a Sharpe of about 2.4 and near-zero beta (on a smaller universe, partial period).
- Caution: an independent replication of the *simpler* index-ETF ORB found the edge vanished after costs. See [[ORB Index ETF]]. The stocks-in-play version has not yet been widely replicated out of sample after publication. See [[Anomaly Decay After Publication]].

## Open questions to test
- Does it survive pessimistic slippage at the open (e.g. 2–5 bps worse fills)?
- Performance 2024 onward (post-publication)?
- Long-only version for a cash account?
- Sensitivity of `stop_atr_fraction` (0.05–0.25) and `top_n_stocks` (5–50).

## Sources
- Zarattini, Barbon & Aziz (2024), SSRN 4729284: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4729284
- QuantConnect recreation: https://www.quantconnect.com/research/18444/opening-range-breakout-for-stocks-in-play/
- CXO Advisory summary: https://www.cxoadvisory.com/?p=45379

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
