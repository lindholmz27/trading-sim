---
type: concept
tags: [process, checklist]
---

# Strategy Evaluation Checklist

Use this before moving a strategy's `status` forward. It mirrors the gates in the project spec (section 6).

## Before testing (`idea` → `specified`)
- [ ] Rules written exactly: entry, exit, stop, sizing, universe, timeframe. No ambiguity a programmer would have to guess about.
- [ ] Plausible *mechanism* written down (why should this work? who is on the other side?).
- [ ] Parameters taken from the source research or round numbers, **not tuned**.
- [ ] Publication year recorded, so post-publication performance can be checked separately ([[Anomaly Decay After Publication]]).
- [ ] Account requirements noted: shorting? margin? data needed? ([[US Trading Rules to Know]])
- [ ] Out-of-sample period chosen **before** looking at any results.

## Backtest (`backtesting` → `paper` or `backtest-failed`)
- [ ] No look-ahead; survivorship-free data if single stocks ([[Look-Ahead and Survivorship Bias]]).
- [ ] Pessimistic costs; survives 2× cost stress test ([[Transaction Costs and Slippage]]).
- [ ] 100+ trades.
- [ ] Positive expectancy after costs, in-sample **and** out-of-sample ([[Expectancy and Performance Metrics]]).
- [ ] Out-of-sample not dramatically worse than in-sample.
- [ ] Works across neighboring parameter values (sensitivity), not just one magic setting.
- [ ] Works in more than one regime, or the regime dependence is understood ([[Market Regimes]]).
- [ ] Largest loss and max drawdown are survivable at the planned size ([[Position Sizing and Risk of Ruin]]).
- [ ] Beats buy-and-hold on a risk-adjusted basis, or adds diversification.
- [ ] Number of variations tried is logged; Deflated Sharpe considered ([[Backtest Overfitting]]).

## Paper trading (`paper` → `approved` or `paper-failed`)
- [ ] Minimum period met (default 4–8 weeks and 50+ trades).
- [ ] Live paper results within a reasonable range of backtest expectations.
- [ ] Actual fills vs. assumed fills measured; cost model updated.
- [ ] No operational surprises (missed signals, data gaps, order errors).

## Before real money (Phase 5 only)
- [ ] Only `approved` strategies.
- [ ] Small size, hard capital cap, kill switch tested.

## Related
- [[Retail Day Trading Evidence]]
