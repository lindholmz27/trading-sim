---
type: concept
tags: [testing, statistics, pitfalls]
---

# Backtest Overfitting

## In one sentence
If you try enough variations of a strategy on the same data, one will look great purely by luck, and it will fail on new data.

## Details
- **Every variation counts as a trial**: parameter tweaks, filters added, symbols swapped, date ranges chosen. Bailey & López de Prado note that each choice raises the chance of a fluke, even if not every choice is a fully independent test.
- In one worked example, Bailey et al. show that trying more than about 45 variations on a limited data sample is enough for a Sharpe ratio of 1.0 or more to appear by chance even when the true Sharpe is zero or negative. The strategy that looked best in-sample actually lost money out-of-sample.
- **Tools:**
  - *Deflated Sharpe Ratio (DSR):* adjusts a Sharpe ratio for how many trials were run and for non-normal returns (skew, fat tails).
  - *Probability of Backtest Overfitting (PBO)*, estimated with combinatorially symmetric cross-validation (CSCV): the probability that the in-sample "best" strategy underperforms out-of-sample.
  - *Minimum Backtest Length:* how much data you need given the number of trials.
- **Higher significance bar:** Harvey, Liu & Zhu (2016) argue that, given decades of data mining, a new finding should clear a t-statistic above 3.0 rather than the usual 2.0, and that most claimed findings in financial economics are likely false.
- **Data snooping in technical rules:** Sullivan, Timmermann & White re-tested classic technical rules on 100 years of Dow data, explicitly adjusting for the whole universe of rules tried. See [[Moving Average and Range Breakout]].

## Why it matters for this project
- The engine should **log every backtest run** for a strategy (the trial count), not just the last one. DSR needs that number.
- Prefer few parameters, round-number defaults from the original research, and **parameter sensitivity** checks over optimization.
- Out-of-sample data is a one-shot resource. Once you've looked at it and changed the strategy, it's no longer out-of-sample.
- Walk-forward and paper trading are the real tests.

## Related
- [[Anomaly Decay After Publication]]
- [[Look-Ahead and Survivorship Bias]]
- [[Strategy Evaluation Checklist]]

## Sources
- Bailey et al., The Probability of Backtest Overfitting: https://papers.ssrn.com/abstract=2326253
- Bailey & López de Prado, The Deflated Sharpe Ratio: https://papers.ssrn.com/abstract=2460551
- Bailey et al., Backtest overfitting in financial markets: https://escholarship.org/content/qt4hn4t174/qt4hn4t174_noSplash_2bb6c5b6dbbb66bcadbc3d0a05e3af6b.pdf
- Harvey, Liu & Zhu (2016): https://www.nber.org/papers/w20592
