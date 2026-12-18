---
type: execution
tags: [regulation, market-structure, verify-before-use]
checked: 2026-12-18
---

# Market Structure Changes to Watch

Changes that could shift costs or backtest assumptions. **Status as of Dec 2026, so verify.**

## Half-penny tick sizes (Reg NMS Rule 612)
- The SEC adopted a $0.005 minimum tick for stocks priced ≥$1 whose average quoted spread is tight, plus lower exchange access-fee caps (from 30 to 10 mils per share).
- Originally due November 2025. Pushed to November 2026, then reportedly **extended again to the first business day of November 2027**.
- **Why it matters:** if it takes effect, spreads on many liquid stocks could narrow. Backtests on pre-change data would then slightly *overstate* spread costs (the safe direction). Note the effective date in the fee/cost tables when it happens.

## Rule 605 execution-quality reports
- Expanded monthly execution-quality reports now cover larger brokers, with summary reports; compliance date Aug 1, 2026. Useful for comparing brokers' actual fill quality.

## FINRA intraday margin (replaces the pattern day trader rule)
- See [[US Trading Rules to Know]].

## FINRA TAF pause
- FINRA filed to pause the Trading Activity Fee for Oct–Dec 2026. See [[Fees and Regulatory Costs]].

## Extended/overnight trading
- 23-hour weekday equity trading has launched on Cboe EDGX. Liquidity outside regular hours is still thin.

## Related
- [[Fees and Regulatory Costs]]
- [[Spreads Slippage and Market Impact]]

## Sources
- SEC tick size fact sheet: https://sec.gov/files/34-101070-fact-sheet.pdf
- Access fee cap reduction (Katten): https://katten.com/insights/advisories/sec-revises-tick-size-access-fees-and-round-lot-definition-and-takes-steps-to-disseminate-odd-lot-and-other-better-priced-orders
- SEC exemptive order June 2026 (Nov 2026 date): https://www.sec.gov/files/rules/exorders/2026/34-105656.pdf
- Report of extension to Nov 2027: https://www.findknowdo.com/node/660563
- Rule 605 compliance date: https://sec.gov/files/rules/final/2025/34-104147.pdf
- Cboe 23x5 trading (volume briefing): https://www.cboe.com/insights/posts/market-metrics-that-matter-u-s-cash-equities-october-volume-briefing
