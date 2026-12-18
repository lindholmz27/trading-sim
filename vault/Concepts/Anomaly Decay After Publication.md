---
type: concept
tags: [evidence, pitfalls]
---

# Anomaly Decay After Publication

## In one sentence
Published trading patterns usually get weaker after they're published, partly because they were partly luck and partly because people start trading them.

## Details
- McLean & Pontiff (2016) studied 97 published stock-return predictors. Returns were **26% lower out-of-sample** (after the study's data period but before publication) and **58% lower after publication**.
- The 26% is their upper-bound estimate of pure data-mining/luck. The extra ~32% drop after publication suggests investors learn from papers and trade the mispricing away.
- Examples in this vault: [[Post-Earnings Announcement Drift]] (largely gone for large stocks), [[Pairs Trading]] (steady decline), [[Moving Average and Range Breakout]] (faded).

## Why it matters for this project
- **Expect roughly half the published edge, or less.** If a paper's edge is only modestly bigger than costs, assume it's gone.
- Always test the period **after the publication date** separately. Record `published:` year in strategy notes and split results at that date.
- Recent papers (2023–2025 intraday work) have no post-publication history yet. Paper trading is how you'll find out.

## Related
- [[Backtest Overfitting]]
- [[Strategy Evaluation Checklist]]

## Sources
- McLean & Pontiff (2016), Journal of Finance: https://Www.Gwern.net/doc/economics/2016-mclean.pdf
- CFA Institute digest: https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary
