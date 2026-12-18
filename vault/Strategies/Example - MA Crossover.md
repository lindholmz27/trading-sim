---
id: ma-crossover-example
name: Moving Average Crossover (example)
status: idea
style: swing
markets: [US-ETFs]
timeframe: 1d
evidence: example
code: strategies/ma_crossover.py
params:
  symbol: SPY
  fast: 10
  slow: 30
tags: [example, pipeline-test]
sources: []
last_tested: null
---

# Moving Average Crossover (example)

> **Pipeline test only. Not a real candidate.** Exists so the engine has a simple strategy to prove data → signals → fills → results → vault works end to end.

## Idea in plain English
Buy when the 10-day average crosses above the 30-day average; sell when it crosses below.

## Exact entry rules
- SMA(fast) crosses above SMA(slow) → long.

## Exact exit rules
- SMA(fast) crosses below SMA(slow) → flat.

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
