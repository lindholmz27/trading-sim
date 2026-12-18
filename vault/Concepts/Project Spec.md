---
type: concept
title: Project Spec
tags: [concept, foundations]
---

# Project Spec

Founding design document for this system. Canonical copy lives at `PROJECT_SPEC.md` in the
repo root — if the two ever disagree, the repo root file wins; update this note to match.

## 1. Goal

Build a local system that:

1. Keeps a library of trading strategies as notes in an Obsidian vault (the "brain").
2. Tests those strategies with simulated money: first on historical data (backtesting), then live against the real market with fake money (paper trading).
3. Writes test results back into the vault so the brain records what worked, what failed, and why.
4. Later, and only after explicit approval from the user, connects proven strategies to a real brokerage account at small size.

The trading goal is **small, consistent gains that slowly grow an account**. The system's main job is to **honestly reject strategies that don't work**, cheaply, before real money is involved. Treat optimism as a bug.

Trading style: mainly **intraday (day trading)**, with support for **swing trades** (holding days to weeks).

## 2. Guiding principles

- **Realism over pretty results.** Every simulated fill pays fees, crosses the bid/ask spread, and suffers slippage. Defaults should be pessimistic.
- **No look-ahead.** A strategy may only use data available at the moment of the decision. Enforce this in the engine, not by convention.
- **Out-of-sample or it didn't happen.** Every strategy is developed on one data period and judged on a held-out period it has never seen.
- **Risk rules are not optional.** They live in the engine and apply to every strategy, in backtest, paper and live modes alike.
- **Same code path for all modes.** Backtest, paper and live use the same strategy code and the same risk layer. Only the data source and the broker adapter change.
- **Everything logged.** Every signal, order, fill, rejection and risk-rule trigger is recorded with a timestamp and a reason.
- **Small, testable pieces.** Write unit tests as you go, especially for fills, fees, P&L and risk rules.

## 3. Tech stack

- **Language:** Python 3.11+, managed with `uv`
- **Data handling:** pandas (or polars), numpy
- **Storage:** SQLite or DuckDB for market data cache, trades and results; Parquet files for bulk historical bars
- **Config:** YAML files + `.env` for secrets
- **Testing:** pytest
- **Scheduling (paper mode):** a simple long-running process or OS scheduler
- **Vault:** plain markdown with YAML frontmatter, readable by Obsidian

Secrets (API keys) go in `.env` only, which stays gitignored. Never printed to logs.

## 4. Architecture at a glance

Event-driven simulation engine feeds bars to strategy objects in time order. Strategies
emit **signals** (intent), never orders directly — a risk manager sits between signals and
orders, and can resize or reject anything. The same strategy code and risk layer run in
backtest, paper and live modes; only the data source and broker adapter change underneath.

Each strategy is defined by a note in `vault/Strategies/` (this vault) with YAML
frontmatter the engine reads directly — id, status, style, timeframe, code path, and
params — so changing a parameter is an edit to a note, not to code. After every run the
engine writes a linked note into `vault/Results/`, appends a one-line summary to the
strategy's "Test history," and updates its `status`/`last_tested` fields, but never touches
human-written sections.

## 5. Strategy status lifecycle

`idea → specified → backtesting → backtest-failed | paper → paper-failed | approved → retired`

A strategy can only reach `paper` after passing the backtest checks (walk-forward,
parameter sensitivity, cost stress test), and only reaches `approved` after a minimum
paper period (default: 4-8 weeks, 50+ trades) where live paper results track backtest
expectations. **No strategy trades real money before `approved`, and real-money trading
is not built at all until the user explicitly asks for it (Phase 5).**

## 6. Build phases

Phase 0 (scaffold) → Phase 1 (this vault's structure + example strategies) → Phase 2
(backtester) → Phase 3 (real data) → Phase 4 (paper trading) → Phase 5 (live trading, only
on explicit request). Each phase is finished and tested before the next starts.

## 7. Open decisions resolved so far

- Python environment: **uv**
- This vault's location: **inside the repo**, at `trading-sim/vault/` (here)
- Starting simulated account size: **$10,000**
- Risk limit defaults: the spec's own defaults (0.5-1% max risk per trade by stop distance, plus position/daily-loss/drawdown/open-position/trades-per-day limits), configurable in `config/settings.yaml`

Still open: market (likely US equities), data provider, broker, symbol universe — to be
confirmed before the real-data adapter (Phase 3).
