---
type: concept
tags: [metrics, evaluation]
---

# Expectancy and Performance Metrics

## In one sentence
Win rate alone says almost nothing; what matters is average profit per trade after costs, how bad the losses get, and how reliable the result is.

## Key metrics
- **Expectancy per trade** = (win rate × avg win) − (loss rate × avg loss), after costs. Must be positive. Expressing it in "R" (multiples of the amount risked) makes strategies comparable.
- **Profit factor** = gross profits ÷ gross losses. Above 1 is profitable; under ~1.2 is fragile once real costs bite.
- **Max drawdown**: the largest peak-to-trough fall, in size *and* duration. Ask whether you could live through it.
- **Sharpe ratio**: return ÷ volatility (annualized). **Sortino** only penalizes downside volatility.
- **Exposure**: % of time in the market. A strategy in the market 10% of the time with a Sharpe of 1 may still earn much less than buy-and-hold.
- **Benchmark comparison**: vs [[Example - Buy and Hold Benchmark]] over the same period with the same costs.
- **Trade count**: below ~100 trades, results are mostly noise.

## The "small gains, big rare loss" trap
Strategies with high win rates can hide fat-tailed losses:
- [[RSI2 Mean Reversion]] (no stop)
- [[Overnight Gap Fade]] (60%+ win rate, losing overall in one public test)
- [[Cross-Sectional Momentum]] (crashes)

**Check:** largest single loss ÷ average win. If one loss erases 20+ average wins, the strategy is selling insurance.

The opposite profile, low win rate with big winners ([[ORB Stocks in Play]]), is hard to stick with psychologically but often more robust.

## Why it matters for this project
These are the analytics in spec section 5.6. The engine should flag tail risk, small samples, and overfit automatically.

## Related
- [[Position Sizing and Risk of Ruin]]
- [[Backtest Overfitting]]
- [[Strategy Evaluation Checklist]]

## Sources
- Standard definitions. Deflated Sharpe: see [[Backtest Overfitting]].
