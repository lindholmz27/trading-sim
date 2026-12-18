---
type: concept
tags: [basics, execution]
---

# Market Microstructure Basics

## In one sentence
How orders actually turn into trades: who you trade with, at what price, and when.

## Details
**Prices**
- **Bid**: highest price someone will pay now. **Ask**: lowest price someone will sell for now. **Spread** = ask − bid.
- **Last**: price of the most recent trade. Charts show this, but you trade at bid/ask.

**Order types**
- **Market**: fill now at whatever price is available. Certain fill, uncertain price.
- **Limit**: fill only at your price or better. Certain price, uncertain fill.
- **Stop (stop-market)**: becomes a market order when price touches a trigger. Used for stop-losses and breakout entries. Slips in fast markets.
- **Stop-limit**: becomes a limit order at the trigger. Can fail to fill in a gap.
- **Bracket**: entry + stop-loss + take-profit linked together.
- **Market-on-open / market-on-close (MOO/MOC)**: participate in the opening/closing auction. Useful for strategies that trade at the open or close.

**The trading day (US stocks, Eastern time)**
- Pre-market (thin, wide spreads) → **9:30 open** → regular session → **16:00 close** → after-hours.
- Volume and volatility are **U-shaped**: heavy at the open and close, quiet at midday. Many intraday effects cluster at the open and close.
- Opening and closing **auctions** set the official open/close prices.

**Liquidity**: how easily you can trade without moving the price. ETFs like SPY and QQQ are among the most liquid instruments in the world. Small caps can be very thin.

**Short selling**: borrowing shares to sell, buying back later. Requires a margin account, available borrow, and can carry borrow fees. Losses are theoretically unlimited.

## Why it matters for this project
The simulator's fill model (spec 5.3) has to model these realistically: spreads widen at the open, stops slip, limits don't always fill.

## Related
- [[Transaction Costs and Slippage]]
- [[VWAP]]
- [[US Trading Rules to Know]]

## Sources
- Intraday U-shape of volume and volatility is documented in Gao et al. (2018): see [[First Half-Hour Predicts Last Half-Hour]].
