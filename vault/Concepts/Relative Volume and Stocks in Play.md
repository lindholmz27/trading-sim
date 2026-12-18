---
type: concept
tags: [indicator, intraday, screening]
---

# Relative Volume and Stocks in Play

## In one sentence
Relative volume compares how much a stock is trading now to how much it usually trades at the same time of day; unusually high relative volume marks a "stock in play."

## Details
- **Relative volume (RVOL)** = volume in a window today ÷ average volume in the same window over the past N days.
- In [[ORB Stocks in Play]]: first-5-minute volume today ÷ average first-5-minute volume over the previous 14 days.
- Using the *same time-of-day window* matters because volume is U-shaped through the day (see [[Market Microstructure Basics]]).
- High RVOL usually means news: earnings, guidance, upgrades/downgrades, sector events.

## Why it matters for this project
- Acts as a filter that separates moves likely to continue (news-driven, high RVOL) from moves likely to reverse (no news). See [[Momentum vs Reversal by Horizon]].
- Data requirement: minute-level volume for the whole universe, including history, which affects the data provider choice (Open Decision #2 in the spec).

## Related
- [[ORB Stocks in Play]]
- [[Overnight Gap Fade]]
