---
type: execution
tags: [costs, slippage, spread, impact]
checked: 2026-12-18
---

# Spreads, Slippage and Market Impact

## Spreads change through the day
- Classic research found NYSE spreads follow a rough **reverse-J** pattern across the day: **widest right after the open**, narrowing through midday, and somewhat wider again near the close (McInish & Wood, 1992).
- Nasdaq stocks historically showed a different shape: fairly stable during the day and narrowing near the close (Chan, Christie & Schultz, 1995). The exact shape depends on market structure, so **measure it on your own data** instead of assuming.
- Practical rule: the first 5–15 minutes after 9:30 are the most expensive time to trade with market orders. Many strategies in the vault ([[ORB Stocks in Play]], [[ORB Index ETF]]) enter exactly then.

## Liquid ETFs vs everything else
- SPY and QQQ usually quote a 1-cent spread. At a ~$650 price that's ~0.15 basis points, close to free.
- Small and mid-cap stocks can have spreads of 10–100+ basis points, wider at the open and on news days, which is exactly when "stocks in play" trade.
- **Don't use one spread number for all symbols.** Use quoted spreads from data when available, or a percent-of-price estimate scaled by liquidity.

## Slippage on stop orders
- A stop becomes a market order when triggered, so it fills at whatever price is available *after* the trigger.
- Stops tend to cluster at obvious levels (round numbers, recent highs/lows). Research on currency markets found that when stop-loss clusters are hit, price moves accelerate in "cascades," and the response to stop-loss orders is larger than to take-profit orders (Osler, NY Fed). So stops often fill worse than the stop price, especially breakout entries.
- **Gaps:** if price opens beyond your stop, you fill at the open, not the stop.

## Market impact (your own order moving the price)
- The well-replicated **square-root law**: the average price move caused by an order grows with the square root of its size relative to daily volume: impact ≈ Y × daily volatility × √(order size ÷ daily volume), with Y of order 1.
- For a small account trading SPY, impact is negligible. For thin stocks, even a few thousand dollars can be a meaningful fraction of a minute's volume.
- Engine rule of thumb: cap each order at a small % of the bar's volume (e.g. ≤1%) and add impact cost via the square-root formula for anything else.

## Price improvement and payment for order flow
- Most retail market orders at $0-commission brokers go to **wholesalers** who pay the broker for the flow (PFOF) and often fill slightly better than the quoted bid/ask.
- Research is mixed but mostly finds retail stock orders get **meaningful price improvement**. One study found it was larger than the PFOF paid to brokers. Other work finds large, persistent differences in execution quality across wholesalers and brokers.
- Enhanced SEC Rule 605 execution-quality reports (compliance date Aug 1, 2026) make broker execution quality easier to compare.
- **For the simulator: assume no price improvement.** Treat any you get live as a bonus. Measure it during paper/live trading rather than baking it into backtests.

## Limit orders: the hidden costs
- No spread paid, but **adverse selection**: limits tend to fill when price is moving against you, and miss when it runs in your favor.
- Queue position: touching your price doesn't mean you filled. Require price to trade *through* the limit in backtests.

## Halts (Limit Up–Limit Down)
- Individual stocks are paused when price moves outside bands around the 5-minute average price. For stocks above $3 the bands are 5% (Tier 1) or 10% (Tier 2), doubled near the close for some stocks. A pause lasts 5 minutes and reopens with an auction.
- During a halt **nothing fills**, stops included. The reopen can gap far beyond your stop. Relevant to news-driven intraday strategies.

## Related
- [[Fees and Regulatory Costs]]
- [[Auctions and Order Timing]]
- [[Cost Model for the Engine]]
- [[Transaction Costs and Slippage]]

## Sources
- McInish & Wood (1992), intraday spread patterns: https://ideas.repec.org/a/bla/jfinan/v47y1992i2p753-64.html
- Chan, Christie & Schultz (1995), Nasdaq spreads: https://ideas.repec.org/a/ucp/jnlbus/v68y1995i1p35-60.html
- Osler, Stop-loss orders and price cascades (NY Fed SR 150): https://www.newyorkfed.org/research/staff_reports/sr150
- Square-root impact law (Tóth et al.): https://www.arxiv.org/pdf/1105.1694
- Bucci et al., linear to square-root crossover: https://arxiv.org/pdf/1811.05230
- Ernst & Spatt, PFOF and asset choice: https://conference.nber.org/conf_papers/f166506/f166506.pdf
- Dyhrberg, Shkilko & Werner, retail execution landscape: https://aeaweb.org/conference/2024/program/paper/5Gtsa7ra
- Federal Reserve working paper on wholesaler competition: https://federalreserve.gov/econres/feds/files/2024080pap.pdf
- SEC Rule 605 compliance date: https://sec.gov/files/rules/final/2025/34-104147.pdf
- LULD bands (Investor.gov): https://www.investor.gov/news-alerts/investor-bulletins/measures-address-market-volatility
- LULD pause mechanics (Cboe): https://www.cboe.com/document/tech-spec/document/technical-specifications/cboe-limit-updown-faq/
