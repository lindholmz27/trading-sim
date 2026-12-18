---
id: buy-and-hold-benchmark
name: Buy and Hold (benchmark)
status: idea
style: swing
markets: [US-ETFs]
timeframe: 1d
evidence: example
code: strategies/buy_and_hold.py
params:
  symbol: SPY
tags: [example, benchmark, pipeline-test]
sources: []
last_tested: null
---

# Buy and Hold (benchmark)

> **Benchmark, not a candidate.** Every strategy's results are compared against this.

## Rules
- Buy on the first bar, hold to the end. Same cost model as every other strategy.

## Why it matters
A strategy that can't beat buying and holding the index after costs and risk adjustment isn't worth the effort and risk of active trading. See [[Expectancy and Performance Metrics]].

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
