---
type: infrastructure
tags: [open-decision, budget]
checked: 2026-12-18
---

# Data and Broker Options by Budget

> Options to choose from, not a recommendation. Prices are approximate as of Dec 2026, so verify before buying. The right choice depends on your OS, budget, which strategies you test first, and which broker you'd eventually trade real money with.

## Option A: $0/month (ETF-first)
- **Broker / paper:** Alpaca paper-only account (no funding needed).
- **Data:** Alpaca free plan: historical SIP minute and daily bars since 2016 (older than 15 minutes); real-time IEX for live paper.
- **Can test:** all single-ETF strategies, daily and intraday backtests back to 2016.
- **Can't test well:** multi-stock strategies (no confirmed delisted coverage), and live intraday paper trading uses IEX-only data.
- **Trade-off:** ~10 years of history is enough for intraday ETF work, short for swing strategies that trade rarely.

## Option B: ~$30–80/month (adds multi-stock research)
- Option A, plus **Massive Starter ($29)** or **Developer ($79)**: 5 or 10 years of minute bars for all US stocks including delisted, bulk flat-file downloads.
- **Can test:** everything in the vault, including [[ORB Stocks in Play]] and [[Cross-Sectional Momentum]], survivorship-free.
- **Optional:** Norgate (~$630/yr Platinum) for daily stock data back to 1990 with historical index membership. Windows only.

## Option C: ~$100–200+/month (serious live paper trading)
- Option B, plus real-time consolidated data for live paper trading: **Alpaca Algo Trader Plus ($99)** or **Massive Advanced ($199)**, or an **IBKR** account with market-data subscriptions.
- Only worth it once a strategy has passed backtesting and you're ready for the paper phase.

## Questions to settle the choice
1. What OS is the machine running Claude Code? (Rules Norgate in or out.)
2. Monthly budget for data during research?
3. Which broker would you trust for real money later? (Paper on the same broker = same adapter code.)
4. Cash or margin account eventually? (Shorting needs margin; see [[US Trading Rules to Know]].)

## Related
- [[Brokers with APIs]]
- [[Market Data Providers]]
- [[Paper Trading Realism]]
