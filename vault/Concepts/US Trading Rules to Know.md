---
type: concept
tags: [rules, regulation, verify-before-use]
---

# US Trading Rules to Know

> ⚠️ Rules change and brokers apply them differently. **Verify each item with your broker and current official sources before trading real money.** This is not legal or tax advice.

## Day trading margin (the old "Pattern Day Trader" rule is gone)
- FINRA replaced the old day-trading margin rules, including the "pattern day trader" label and the **$25,000 minimum**, with new intraday margin standards. Effective **June 4, 2026**, with a phase-in period allowed for brokers.
- Under the new approach there is no trade counting; the broker monitors that you keep enough equity during the day for your actual positions.
- E*TRADE describes the new minimum for day trading in margin as the same **$2,000** as any margin account. Schwab said it would stop counting day trades from June 8, 2026.
- **Check your own broker's current policy.**

## Cash vs margin accounts
- **Cash account:** you can only trade with settled money. US stock trades settle **T+1** (one business day after the trade). Selling a stock and re-using that money before it settles can trigger "good faith" violations and restrictions. No short selling.
- **Margin account:** lets you trade with unsettled funds, short, and use leverage. Also lets you lose more than you deposited.

## Short selling
- Requires margin and available borrow. Hard-to-borrow stocks may have high fees or be unavailable.

## Taxes (very short version, verify with a tax professional)
- Short-term gains (held ≤ 1 year) are generally taxed as ordinary income in the US.
- **Wash sale rule:** a loss is disallowed for tax purposes if you buy a "substantially identical" security within 30 days before or after the sale. Frequent trading in the same symbols triggers this constantly. Your broker's 1099 reports it, but it affects your actual tax bill.
- The engine's trade log should be exportable for tax records.

## Why it matters for this project
- Account type (cash vs margin) determines which strategies are even possible. Many intraday strategies in this vault assume shorting or same-day capital reuse.
- The risk manager should know the account type and block impossible trades in paper mode, so paper results match what the real account could do.

## Related
- [[Market Microstructure Basics]]

## Sources
- FINRA Regulatory Notice 26-10: https://www.finra.org/rules-guidance/notices/26-10
- FINRA investor insight on intraday margin: https://www.finra.org/investors/insights/intraday-margin-requirements
- Investor.gov glossary: https://www.investor.gov/introduction-investing/investing-basics/glossary/pattern-day-trader
- E*TRADE summary: https://us.etrade.com/knowledge/library/margin/pattern-day-trading-rule-change
- Schwab: https://advisorservices.schwab.com/story/introduction-to-pattern-day-trader-rules
