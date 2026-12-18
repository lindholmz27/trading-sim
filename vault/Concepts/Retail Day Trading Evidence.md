---
type: concept
tags: [evidence, risk, mindset]
---

# Retail Day Trading Evidence

## In one sentence
The large-sample evidence says almost all individual day traders lose money over time, and very few can be identified in advance as reliably profitable.

## Details
- **Brazil (Chague, De-Losso & Giovannetti, 2020):** every individual who started day trading Brazilian equity index futures from 2013–2015. Among those who persisted more than 300 days, 97% lost money; only 1.1% earned more than the minimum wage. The authors found no evidence of learning by day trading.
- **Taiwan (Barber, Lee, Liu & Odean, 2014):** 15 years of complete market data. Less than 1% of day traders were able to predictably and reliably earn positive returns net of fees. However, the top-ranked traders in one year did keep outperforming the next year, so skill exists, just rarely.
- In a companion paper, roughly 97% of Taiwanese day traders could expect to lose money, and many kept trading despite long losing records.

## Why it matters for this project
- The default outcome is losing. The simulator's job is to find out cheaply whether a strategy beats that default.
- Rare skill is detectable: the Taiwan data shows past performance *did* predict future performance for the top group. So a long, honest paper-trading record is meaningful evidence.
- Automation removes some failure modes (impulsive trades, revenge trading, ignoring stops) but not the main one: having no real edge after costs.

## Related
- [[Transaction Costs and Slippage]]
- [[Backtest Overfitting]]
- [[Strategy Evaluation Checklist]]

## Sources
- Chague et al., "Day Trading for a Living?": https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101
- Barber et al. (2014): https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html
- Barber et al., "Learning, Fast or Slow": https://www.econ.puc-rio.br/uploads/adm/seminarios/Learning_fast_or_slow_180606.pdf
