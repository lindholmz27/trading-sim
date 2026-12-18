# Project Spec: Paper Trading Simulator + Strategy Brain

> Hand this file to Claude Code. Read it fully before writing any code.
> Section 9, "Open decisions", lists choices the user has NOT made yet.
> **Do not pick those yourself. Ask the user when you reach them.**

---

## 1. Goal

Build a local system that:

1. Keeps a library of trading strategies as notes in an Obsidian vault (the "brain").
2. Tests those strategies with simulated money: first on historical data (backtesting), then live against the real market with fake money (paper trading).
3. Writes test results back into the vault so the brain records what worked, what failed, and why.
4. Later, and only after explicit approval from the user, connects proven strategies to a real brokerage account at small size.

The trading goal is **small, consistent gains that slowly grow an account**. The system's main job is to **honestly reject strategies that don't work**, cheaply, before real money is involved. Treat optimism as a bug.

Trading style: mainly **intraday (day trading)**, with support for **swing trades** (holding days to weeks).

---

## 2. Guiding principles

- **Realism over pretty results.** Every simulated fill pays fees, crosses the bid/ask spread, and suffers slippage. Defaults should be pessimistic.
- **No look-ahead.** A strategy may only use data available at the moment of the decision. Enforce this in the engine, not by convention.
- **Out-of-sample or it didn't happen.** Every strategy is developed on one data period and judged on a held-out period it has never seen.
- **Risk rules are not optional.** They live in the engine and apply to every strategy, in backtest, paper and live modes alike.
- **Same code path for all modes.** Backtest, paper and live use the same strategy code and the same risk layer. Only the data source and the broker adapter change.
- **Everything logged.** Every signal, order, fill, rejection and risk-rule trigger is recorded with a timestamp and a reason.
- **Small, testable pieces.** Write unit tests as you go, especially for fills, fees, P&L and risk rules.

---

## 3. Tech stack (defaults, can change if the user says so)

- **Language:** Python 3.11+
- **Data handling:** pandas (or polars), numpy
- **Storage:** SQLite or DuckDB for market data cache, trades and results; Parquet files for bulk historical bars
- **Config:** YAML files + `.env` for secrets
- **Testing:** pytest
- **Scheduling (paper mode):** a simple long-running process or OS scheduler. Keep it simple.
- **Vault:** plain markdown with YAML frontmatter, readable by Obsidian. No Obsidian plugins required.

Secrets (API keys) go in `.env` only. `.env` must be in `.gitignore`. Never print keys to logs.

---

## 4. Repository layout

```
trading-sim/
├── PROJECT_SPEC.md          # this file
├── CLAUDE.md                # short working notes for Claude Code (create it)
├── README.md
├── .env.example             # names of required keys, no values
├── .gitignore
├── config/
│   ├── settings.yaml        # global settings (paths, default costs, risk limits)
│   └── universe.yaml        # symbols to watch
├── vault/                   # the Obsidian vault (or a path to the user's vault, see Open decisions)
│   ├── Strategies/
│   ├── Concepts/
│   ├── Results/
│   ├── Templates/
│   │   ├── Strategy.md
│   │   ├── Concept.md
│   │   └── Result.md
│   └── Home.md              # index / map of content
├── src/tradesim/
│   ├── data/                # data adapters + local cache
│   ├── strategies/          # one Python module per strategy
│   ├── engine/              # event loop, portfolio, order simulation
│   ├── risk/                # risk manager
│   ├── brokers/             # paper broker (built-in) + external adapters
│   ├── analytics/           # metrics, reports
│   ├── vault/               # read/write vault notes
│   └── cli.py               # command-line entry point
├── tests/
└── data/                    # local cache, gitignored
```

---

## 5. Components

### 5.1 Data layer (`src/tradesim/data/`)

- A common interface, e.g. `DataSource.get_bars(symbol, timeframe, start, end)` and `DataSource.stream_bars(symbols, timeframe)`.
- Timeframes to support: 1-minute, 5-minute, 15-minute, 1-hour, daily.
- Local cache so historical data is downloaded once.
- Adapter for the chosen provider (see Open decisions). Build the interface first and a **CSV adapter** so everything can be tested before a provider is picked.
- Handle: market hours, holidays, missing bars, splits/dividends (use adjusted data for backtests, note which).
- All timestamps stored in UTC, displayed in America/New_York.

### 5.2 Strategy interface (`src/tradesim/strategies/`)

Each strategy is a Python class with a fixed interface, for example:

```python
class Strategy:
    id: str                      # matches the vault note's `id`
    timeframe: str
    def on_start(self, context): ...
    def on_bar(self, bar, context) -> list[Signal]: ...
    def on_end_of_day(self, context): ...
```

- `context` exposes only past and current data, current positions and account state. No future data.
- Strategies emit **signals** (intent), not orders. The engine and risk manager turn signals into orders.
- Parameters come from the strategy's vault note frontmatter (section 5.7), so changing a parameter does not require code changes.
- Ship two trivial example strategies to prove the pipeline works (e.g. a moving-average crossover and a "buy and hold" benchmark). Mark them in the vault as examples, not real candidates.

### 5.3 Simulation engine (`src/tradesim/engine/`)

- Event-driven: feeds bars in time order to strategies.
- **Order types:** market, limit, stop, stop-limit. Bracket orders (entry + stop-loss + take-profit) are a strong nice-to-have.
- **Fill model** (all configurable in `settings.yaml`, pessimistic by default):
  - Market orders fill at next bar's open (never the current bar's close the signal was based on), plus half the spread, plus slippage.
  - Limit orders fill only if price trades *through* the limit, not just touches it.
  - Commissions and regulatory fees per share / per trade.
  - Partial fills optional, later.
- **Portfolio:** cash, positions, average cost, realized and unrealized P&L, buying power.
- **Day trading mode:** option to force-close all intraday positions before the close.

### 5.4 Risk manager (`src/tradesim/risk/`)

Sits between signals and orders. Can resize or reject any order. Defaults in `settings.yaml`:

- Max risk per trade (e.g. 0.5–1% of account equity, based on stop distance)
- Max position size (% of equity)
- Max daily loss → stop trading for the day
- Max total drawdown → halt everything, require manual reset
- Max number of open positions
- Max trades per day
- Every rejection is logged with the rule that triggered it.

A **kill switch** command that immediately flattens all positions and halts trading, in every mode.

### 5.5 Broker adapters (`src/tradesim/brokers/`)

- Common interface: `submit_order`, `cancel_order`, `get_positions`, `get_account`.
- `SimBroker`: built-in, uses the engine's fill model. Used for backtests.
- `PaperBroker`: either the built-in sim running on live data, or the chosen broker's own paper-trading API (see Open decisions).
- `LiveBroker`: **do not implement until the user explicitly asks.** See section 7.

### 5.6 Analytics (`src/tradesim/analytics/`)

For each run, compute and save:

- Net P&L after all costs, return %
- Number of trades, win rate, average win, average loss, **expectancy per trade**
- Profit factor
- Max drawdown (size and duration)
- Sharpe and Sortino ratios
- Largest single loss, and how many average wins it erased
- Exposure (time in market)
- Comparison against buy-and-hold of a benchmark (e.g. SPY)
- Results split by: in-sample vs out-of-sample, year, market regime (trending/ranging, high/low volatility)
- Equity curve and drawdown chart saved as PNG

Flag automatically:
- Fewer than ~100 trades → "insufficient sample"
- Out-of-sample performance much worse than in-sample → "likely overfit"
- High win rate with rare large losses → "tail risk"
- Profitable before costs, unprofitable after → "edge eaten by costs"

### 5.7 Vault integration (`src/tradesim/vault/`)

Each strategy note in `vault/Strategies/` has YAML frontmatter the engine can read:

```yaml
---
id: ma-crossover-example
name: Moving Average Crossover (example)
status: idea   # idea | specified | backtesting | backtest-failed | paper | paper-failed | approved | retired
style: swing   # intraday | swing
markets: [US-equities]
timeframe: 1d
code: strategies/ma_crossover.py
params:
  fast: 10
  slow: 30
tags: [trend-following, example]
sources: []
last_tested: null
---
```

Body sections (from `Templates/Strategy.md`):
- Idea in plain English
- Exact entry rules
- Exact exit rules (stop-loss, take-profit, time exit)
- When it should work / when it should fail
- Known weaknesses
- Sources
- Test history (auto-updated, append-only)

The engine:
- Reads strategy notes to know which strategies exist and their params.
- After each run, creates a note in `vault/Results/` (linked back to the strategy with `[[wikilinks]]`) containing the metrics, flags, and chart images.
- Appends a one-line summary to the strategy note's "Test history" section and updates `status` and `last_tested`.
- **Never** overwrites human-written sections of a note. Only touches frontmatter fields it owns and the "Test history" section.

`Home.md` is an index listing strategies grouped by status. Regenerate it after each run.

### 5.8 CLI (`src/tradesim/cli.py`)

Commands, roughly:

```
tradesim data fetch --symbols SPY,AAPL --timeframe 5m --start 2022-01-01
tradesim backtest --strategy ma-crossover-example --start ... --end ... --oos-start ...
tradesim walkforward --strategy ...
tradesim paper start --strategy ...
tradesim paper status
tradesim kill                  # flatten + halt everything
tradesim vault sync            # regenerate Home.md, validate notes
tradesim report --run <id>
```

---

## 6. Testing methodology (built into the tools)

- **Train / test split:** every backtest command takes an out-of-sample start date. Reports always show both periods side by side.
- **Walk-forward testing:** repeatedly optimize on a window, test on the next window, roll forward.
- **Parameter sensitivity:** a command that varies each parameter ±20–50% and shows whether results hold up. Strategies that only work at one exact setting are flagged.
- **Cost stress test:** re-run with doubled fees and slippage.
- **Paper trading gate:** a strategy can only move to `paper` status if it passes the backtest checks, and can only move to `approved` after a minimum paper period (default: 4–8 weeks and 50+ trades, configurable) where live paper results are reasonably close to backtest expectations.

---

## 7. Safety rules for real-money trading (later phase)

Do **not** build any code that can place real-money orders until the user explicitly asks for Phase 5. When that time comes:

- Live mode requires an explicit flag AND a confirmation in config, never on by default.
- Start with a hard cap on total capital the system may use, set by the user.
- All risk rules apply, with tighter defaults than paper.
- Kill switch must be tested before first live trade.
- Daily summary of every live trade.
- Only strategies with `status: approved` can run live.

---

## 8. Build phases

**Phase 0: Scaffold**
Repo layout, `CLAUDE.md`, config files, `.gitignore`, `.env.example`, pytest running, CLI skeleton.

**Phase 1: Vault structure**
Folders, the three templates, `Home.md`, the two example strategy notes. Note parser + validator. (Strategy *research* to fill the vault happens separately, later.)

**Phase 2: Backtester**
Data interface + CSV adapter + cache, strategy interface, engine, fill model, risk manager, analytics, results written to vault. Unit tests for fills, fees, P&L, risk rules. End-to-end test with the example strategies.

**Phase 3: Real data**
Adapter for the chosen data provider. Walk-forward, sensitivity and cost stress tests.

**Phase 4: Paper trading**
Live data streaming, paper broker, scheduler, status command, kill switch, daily reports into the vault.

**Phase 5: Live trading (only on explicit request)**
See section 7.

Finish and test each phase before starting the next. At the end of each phase, summarize what was built and what's next, and wait for the user's go-ahead.

---

## 9. Open decisions (ask the user, don't assume)

1. **Market to start with.** User is open to whatever is most reliable for building and testing. US stocks/ETFs is a likely candidate (best data and API support); crypto and futures are alternatives. Confirm before building the real-data adapter.
2. **Market data provider** (free vs paid, historical intraday depth, live streaming).
3. **Broker** for paper trading API and eventual live trading.
4. **Vault location.** A new vault inside this repo, or an existing Obsidian vault elsewhere on the machine (give path).
5. **Starting simulated account size** and default risk limits.
6. **Symbol universe** to watch.
7. **Git:** initialize a repo? Push to GitHub?
8. **Python environment:** venv, uv, conda, or poetry.

---

## 10. Out of scope for now

- Strategy research and filling the vault with real strategies (separate task, later)
- Machine-learning pattern discovery
- Options, short selling, margin (design so they can be added later)
- Web dashboard (CLI + vault + PNG charts is enough for now)
- Live trading (Phase 5, on request only)
