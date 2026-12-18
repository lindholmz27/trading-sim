---
type: infrastructure
tags: [broker, api, paper-trading, open-decision]
checked: 2026-12-18
---

# Brokers with APIs

> Prices and terms checked Dec 2026. **Re-verify on the broker's own site before opening an account.** This is a comparison, not a recommendation.

## Summary table
| Broker | Free paper trading via API? | Paper uses live data? | Stock/ETF commission | Main catch |
|---|---|---|---|---|
| **Alpaca** | Yes, anyone with an email (even unfunded) | Yes, real-time NBBO for fills | $0 | Free data plan is IEX-only for real-time; paper fill model is simple |
| **Interactive Brokers (IBKR)** | Yes, every account gets one | Only if a funded live account shares its data subscriptions; otherwise delayed | Pro: from $0.0035/share (tiered) or $0.005 (fixed); Lite: $0 | Complex setup (TWS/Gateway), API data needs a funded Pro account |
| **Tradier** | Yes, sandbox with every brokerage account | No, sandbox uses delayed data | Subscription-based plans | Delayed sandbox data limits intraday paper testing |
| **TradeStation** | Yes, SIM API identical to live | Yes | Check current schedule | Simulated fills are instant; simulator needs a funded account |
| **tastytrade** | Sandbox only | No, 15-min delayed, resets every 24h | Check current schedule | Built for integration testing, not strategy paper trading |
| **Schwab** | **No** | n/a | $0 | API places real orders only; refresh-token expiry complicates unattended bots |

## Details

### Alpaca
- Paper trading is free; anyone globally can open a paper-only account with an email address.
- Stock/ETF trading commission-free.
- Paper fills use the real-time NBBO. See [[Paper Trading Realism]].
- Market data: free **Basic** plan (real-time IEX stream for up to 30 symbols; 15-minute-delayed SIP via REST; history since 2016; 200 requests/min). **Algo Trader Plus** is $99/month for real-time data from all US exchanges, unlimited streaming symbols, 10,000 requests/min.
- IEX is roughly 2.5% of US volume, so free real-time IEX bars can differ noticeably from the consolidated tape. But **historical SIP data older than 15 minutes is available on the free plan**, which covers backtesting.
- Clean REST + WebSocket API with an official Python SDK. Probably the fastest path to a working paper loop.

### Interactive Brokers (IBKR)
- Every live account gets a paper account with its own credentials.
- To receive market data through the API you need an opened, funded **IBKR Pro** account (demo accounts can't subscribe), about $500 in the account plus the cost of subscriptions, and the API market-data acknowledgment enabled.
- The paper user can share the live user's data subscriptions (with device restrictions) or get delayed data.
- Commissions (Pro): fixed $0.005/share, $1 minimum; tiered starts at $0.0035/share, $0.35 minimum, plus pass-through fees. Lite: $0 for US stocks/ETFs for US residents, **but** Lite charges commissions if on-open/on-close/outside-hours trades exceed 10% of monthly volume. That matters for close-of-day strategies like [[First Half-Hour Predicts Last Half-Hour]].
- Strengths: execution quality, every order type, shorting inventory, global markets. Weakness: steeper learning curve (TWS or IB Gateway must be running).

### Tradier
- Every brokerage account includes a paper sandbox; API access included at no extra charge.
- Sandbox works with **delayed** market data, so it's fine for testing code paths but weak for intraday strategy paper trading.

### TradeStation
- SIM API identical to live except for fake money and simulated **instant fills**. Instant fills are optimistic for intraday strategies.
- Simulator is only available to customers who have funded a brokerage account.

### tastytrade
- Sandbox quotes are always 15-minute delayed; trades/positions reset every 24 hours; a third-party library notes limited symbol support.
- Options-focused broker; good API, but the sandbox is for integration testing, not multi-week paper runs.

### Schwab (thinkorswim)
- Trader API (Individual) gives orders, accounts and market data for your own account.
- **No paper trading through the API**: orders placed via the API are real. thinkorswim's paperMoney exists but isn't API-accessible.
- Third-party writers flag a seven-day token expiry that breaks unattended automation.
- Only relevant if you already bank at Schwab and want to go live there later; your engine would need its own simulator for paper mode.

## What this means for the spec
- The spec already plans an internal `PaperBroker` (built-in sim on live data). That makes the broker's own paper environment optional, and lets you compare your simulator's fills against the broker's.
- Pick a broker that can be the eventual **live** broker, so paper and live use the same adapter.

## Related
- [[Market Data Providers]]
- [[Paper Trading Realism]]
- [[Data and Broker Options by Budget]]
- [[US Trading Rules to Know]]

## Sources
- Alpaca market data docs: https://docs.alpaca.markets/docs/market-data/getting-started/
- Alpaca pricing summary (APIs.io): https://apis.io/plans/alpaca-markets/alpaca-markets-plans-pricing/
- Alpaca IEX vs SIP: https://alpaca.markets/docs/stock-pricing-api
- IBKR API market data requirements: https://www.interactivebrokers.com/campus/ibkr-api-page/market-data-subscriptions/
- IBKR paper market data: https://ibkb.interactivebrokers.com/tag/paper-trader
- IBKR commissions FAQ: https://www.interactivebrokers.com/support/faq/content/28238472
- IBKR Lite vs Pro: https://www.interactivebrokers.com/plans
- Tradier docs: https://docs.tradier.com/
- TradeStation SIM vs live: https://api.tradestation.com/docs/fundamentals/sim-vs-live
- tastytrade sandbox: https://developer.tastytrade.com/sandbox
- Schwab API paper trading thread: https://usethinkscript.com/threads/schwab-api-paper-trading-for-automated-trading-systems.22197/post-161474
- TradersPost on Schwab API: https://blog.traderspost.io/article/thinkorswim-api
