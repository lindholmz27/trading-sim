---
type: infrastructure
tags: [paper-trading, execution, realism]
checked: 2026-12-18
---

# Paper Trading Realism

## In one sentence
Broker paper-trading environments are simulations with their own simplifications, so paper results can be better or worse than live results in specific, knowable ways.

## Alpaca paper (best documented)
- Fills against the real-time NBBO: buys at the ask, sells at the bid.
- **No price improvement.** Live orders often fill slightly better than the quote, so paper is a bit *pessimistic* on liquid names.
- Order size is **not** checked against available size at the quote, so large orders fill fully when live they wouldn't. *Optimistic.*
- Random partial fills about 10% of the time; this doesn't reflect real liquidity.
- Not modeled: queue position for resting limit orders (paper may fill limits that live wouldn't), latency slippage, regulatory fees, dividends.
- Doesn't consider volatility or liquidity at all, so small caps look far easier to trade than they are.

## Others
- **TradeStation SIM:** instant fills. Optimistic for stops and fast markets.
- **Tradier sandbox, tastytrade sandbox:** delayed data, so they're mainly for testing your code.
- **IBKR paper:** simulates market conditions "to the best possible abilities"; needs shared live data subscriptions to run on real-time data.
- **Schwab:** no API paper trading.

## Implications for the engine
1. Run the engine's **own `PaperBroker`** (spec 5.5) on live data *and*, if available, the broker's paper account in parallel. Compare fills.
2. Log for every order: signal time, signal price, quote at submission (bid/ask), fill price, fill time. That's the raw material for a realistic cost model ([[Transaction Costs and Slippage]]).
3. Treat paper results on **limit orders** and **small/illiquid stocks** with extra suspicion (phantom fills).
4. The final realism test is tiny real-money trades. Alpaca's own docs note that even small amounts of real money reveal issues simulations miss. That's Phase 5, only on explicit request.

## Related
- [[Brokers with APIs]]
- [[Transaction Costs and Slippage]]
- [[Strategy Evaluation Checklist]]

## Sources
- Alpaca paper trading docs: https://docs.alpaca.markets/us/v1.4.2/docs/paper-trading
- Alpaca partial fills: https://docs.alpaca.markets/docs/trading-on-alpaca/paper-trading/
- Alpaca forum, fill model: https://forum.alpaca.markets/t/paper-trading-fill-delays-of-50-260-seconds-limit-orders-filled-minutes-after-price-crossed/18223
- Alpaca forum, price improvement: https://forum.alpaca.markets/t/are-paper-trades-against-15-minute-delayed-market-conditions/5589
- TradersPost on paper vs live: https://blog.traderspost.io/article/paper-trading-vs-live-results
- TradeStation SIM: https://api.tradestation.com/docs/fundamentals/sim-vs-live
- IBKR paper limitations: https://www.interactivebrokers.com/support/faq/content/35807733
