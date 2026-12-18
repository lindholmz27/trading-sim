---
type: infrastructure
tags: [data, open-decision]
checked: 2026-12-18
---

# Market Data Providers

> Prices checked Dec 2026. **Re-verify before paying.** Licenses here are for personal, non-commercial use.

## What you actually need
1. **Historical bars** for backtesting (daily for swing, 1-minute for intraday).
2. **Delisted stocks** if testing single-stock strategies (see [[Look-Ahead and Survivorship Bias]]). Not needed for ETF-only strategies.
3. **Live data** for paper trading. Delayed data is useless for intraday paper trading.
4. **Corporate actions** (splits, dividends) to adjust prices correctly.

## Comparison
| Provider | Price (individual) | Daily history | Minute history | Delisted stocks | Live data | Notes |
|---|---|---|---|---|---|---|
| **Alpaca** (with brokerage acct) | Free / $99/mo | Since 2016 | Since 2016 (SIP, free if >15 min old) | Unclear: verify | Free: IEX only. $99: all exchanges | Easiest if Alpaca is the broker |
| **Massive** (formerly Polygon.io) | $0 / $29 / $79 / $199 per mo | 2 / 5 / 10 / 20+ yrs by tier | Minute aggregates on all tiers | **Yes** (active + delisted tickers) | Real-time from $199 tier; Starter/Developer are 15-min delayed | Strong all-rounder; flat-file bulk downloads from $29 |
| **Databento** | Pay per GB for history; $125 free credit; subscription for live | Since 2018 for main equities data | Yes (1s/1m/1h/1d bars) | Yes (instruments since listing) | Subscription required | Direct exchange feeds; best data quality; pricier for live |
| **Norgate Data** | ~$270–$790/yr | Back to 1990 (Platinum/Diamond) | **None** (end-of-day only) | **Yes**, plus historical index membership (Platinum+) | None | Gold standard for daily survivorship-free stock backtests. **Windows only** |
| **Tiingo** | Free tier / about $30/mo | 30+ years, 100k+ tickers | IEX only (since Aug 2017) | Check | IEX real-time | Cheap, clean daily data |
| **yfinance** (Yahoo, unofficial) | Free | Long | Very limited | No | No | Scraper, not an API. Rate limits; broke after Yahoo's Feb 2025 redesign. Prototyping only |

## Details worth knowing
- **Massive** rebranded from Polygon.io on Oct 30, 2025; old API endpoints kept working. Free tier: 5 calls/min, 2 years, end-of-day. Starter ($29): 5 years, unlimited calls, flat files, 15-min delayed. Developer ($79): 10 years plus tick-level trades. Advanced ($199): real-time, quotes, 20+ years.
- **Databento** gets data directly from exchange feeds rather than the consolidated SIP. Historical is billed per GB; new accounts get $125 in credits (one source says they expire after 6 months). Live equities require a subscription plan. Some plan prices rose in June 2026, so check current rates.
- **Norgate** is end-of-day only: no intraday, no live quotes. Its Python package needs the Norgate Data Updater app running on Windows. If your machine is a Mac or Linux, plan around that (a Windows VM, or a different provider).
- **IEX vs SIP:** IEX is one exchange (~2.5% of volume). The SIP consolidates all exchanges. Intraday signals computed from IEX-only bars (e.g. [[VWAP]], [[Relative Volume and Stocks in Play]]) can differ from the real market.

## Which strategies need what
| Strategy group | Minimum data | Example options |
|---|---|---|
| Daily ETF strategies ([[RSI2 Mean Reversion]], [[Turn of the Month]], [[Time-Series Trend Following]]) | Daily bars, adjusted | Tiingo, Alpaca free, Massive free/Starter |
| Intraday single ETF ([[First Half-Hour Predicts Last Half-Hour]], [[Noise Area Intraday Momentum SPY]], [[VWAP Trend]], [[ORB Index ETF]]) | 1-min SIP bars, several years | Alpaca free (since 2016), Massive Starter (5 yrs) or Developer (10 yrs) |
| Daily single stocks ([[Cross-Sectional Momentum]], [[Short-Term Reversal]], [[Pairs Trading]]) | Daily bars **including delisted** | Norgate Platinum/Diamond, Massive |
| Intraday many stocks ([[ORB Stocks in Play]], [[End-of-Day Reversal]]) | 1-min bars, thousands of stocks, **including delisted** | Massive Starter/Developer (flat files), Databento |
| Live paper trading, intraday | Real-time consolidated data | Alpaca $99, Massive $199, broker's own feed (IBKR subscription) |

## Related
- [[Brokers with APIs]]
- [[Data and Broker Options by Budget]]
- [[Look-Ahead and Survivorship Bias]]

## Sources
- Massive pricing: https://massive.com/pricing
- Massive stocks coverage (delisted): https://massive.com/stocks-data
- Polygon → Massive rebrand: https://qveris.ai/zh-cn/guides/polygon-pricing-optimized
- Databento credits: https://databento.com/docs/faqs/usage-pricing-and-data-credits
- Databento equities: https://databento.com/stocks
- Databento live-data plans: https://databento.com/docs/portal/live-data
- Norgate overview: https://norgatedata.com/
- Norgate pricing summary: https://www.findmymoat.com/tools/norgate-data
- Norgate Python requirements: https://pypi.org/project/norgatedata/1.0.35
- Tiingo IEX: https://api.tiingo.com/products/iex-api
- Massive vs Tiingo (vendor comparison): https://massive.com/compare/massive-vs-tiingo
- Alpaca data: https://docs.alpaca.markets/docs/market-data/getting-started/
- yfinance reliability: https://dev.to/zyvop/scraping-financial-data-with-python-stocks-crypto-market-intelligence-2026-ic4
