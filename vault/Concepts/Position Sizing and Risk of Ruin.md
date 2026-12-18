---
type: concept
tags: [risk, sizing]
---

# Position Sizing and Risk of Ruin

## In one sentence
How much you bet per trade matters as much as which trades you take; bet too big and a normal losing streak wipes you out.

## Details
**Fixed fractional (risk-based) sizing**, the default for this project:
- Decide the max % of equity to *lose* if the stop is hit (e.g. 0.5–1%).
- Shares = (equity × risk %) ÷ (entry price − stop price).
- Losses shrink positions automatically as the account falls.

**Volatility-based sizing:** size inversely to recent volatility (e.g. [[ATR]] or standard deviation) so each position carries similar risk. Used in [[Time-Series Trend Following]] and [[Noise Area Intraday Momentum SPY]].

**Kelly criterion:** the bet fraction that maximizes long-run growth, given win probability *p* and win/loss ratio *b*: f* = p − (1 − p) / b.
- Full Kelly is extremely volatile, and it assumes you *know* p and b. You don't; you estimate them from noisy backtests.
- Practitioners use a fraction (often a quarter to half Kelly) or skip it. Overestimating your edge with full Kelly can lead to ruin.

**Losing streaks are normal.** With a 40% win rate, a run of 10 losses in a row will happen over a long series of trades. At 1% risk per trade that's about a 10% drawdown; at 5% it's about 40%.

**Drawdown math is asymmetric.** A 20% loss needs 25% to recover; 50% needs 100%.

## Why it matters for this project
- Risk manager defaults (spec 5.4): max risk per trade, max daily loss, max drawdown halt.
- "Small consistent gains" only compounds if losses stay small. Sizing is how you enforce that.

## Related
- [[Expectancy and Performance Metrics]]
- [[ATR]]

## Sources
- Kelly criterion and fixed-fractional sizing are standard results; see any risk-management text.
