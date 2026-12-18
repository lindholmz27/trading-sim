# Spec Addendum: Historical Data Store + Machine Learning Phase

> Companion to `PROJECT_SPEC.md`. Hand both files to Claude Code.
> **Build order:** finish PROJECT_SPEC Phases 0–3 (scaffold, vault, backtester, real data) first. The ML phase depends on the engine, cost model and data store; without them ML results can't be trusted.
> Items marked **ASK** are decisions the user has not made. Ask before choosing.

---

## Part A: Historical Data Store

### A1. Location and config
- All market data lives **outside the repo and outside the Obsidian vault**, in one folder set by `data_dir:` in `config/settings.yaml`. **ASK:** location and drive.
- Never commit data to Git. Never write raw data into the vault.
- **Free sources only** (user decision). Sources and adapters are defined in PROJECT_SPEC section 5.1: Alpaca (primary, 2016+ minute bars and quotes), Tiingo and Stooq (long daily history), Cboe VIX, FRED, SEC EDGAR Form 25 delistings.

### A2. Layout
```
<data_dir>/
├── bars_1d/<SOURCE>/<SYMBOL>.parquet   # daily, raw prices; source = alpaca | tiingo | stooq
├── bars_1m/<SYMBOL>/<YEAR>.parquet     # minute bars (Alpaca SIP, 2016+), regular session flagged
├── quotes/<SYMBOL>/<YEAR>.parquet      # Alpaca SIP quotes, only for symbols actually traded
├── context/
│   ├── vix.parquet                     # Cboe
│   └── fred/<SERIES>.parquet           # DTB3, DFF, DGS10, DGS2, T10Y2Y
├── reference/
│   ├── symbols.parquet                 # incl. inactive/delisted where available
│   ├── delistings_edgar.parquet        # SEC Form 25: ticker, CIK, date
│   ├── corporate_actions.parquet       # splits, dividends (factors)
│   └── calendar.parquet                # trading days, early closes
├── features/<feature_set_version>/...  # Part B, derived, rebuildable
└── manifest.json                       # provider, download date, ranges, checksums
```
- Timestamps stored in UTC. Query with DuckDB/polars directly over the Parquet folders.

### A3. Data quality checks (run after every download, block use on failure)
- Missing bars on trading days (excluding known halts/early closes)
- Bad prints: price jumps > N× recent volatility that reverse within 1–2 bars
- OHLC consistency (low ≤ open/close ≤ high; volume ≥ 0)
- Split/dividend adjustment check around corporate-action dates
- Duplicate timestamps
- Report written to `<data_dir>/qa/` and summarized in the vault.

### A4. Reproducibility
- Every backtest and model run records the manifest version it used. If a provider revises history, re-downloads go to a new version; old runs stay reproducible.

### A5. Free-data limits to design around
- **Minute data starts in 2016.** Intraday tests and models cover 2016 → today (includes 2018, 2020, 2022 stress periods; excludes 2008). Daily ETF tests can use Tiingo/Stooq back to the 1990s.
- **Delisted stocks are partial.** Stock-level results are labeled `survivorship: partial` (see PROJECT_SPEC 5.1). Stock-level ML is deferred until the nightly archive has grown or delisted coverage is verified.
- **Rate limits:** all downloaders throttle, retry with backoff, resume where they stopped, and never re-download stored data.
- **Cross-source check:** for every ETF, compare daily closes across Alpaca, Tiingo and Stooq; flag differences beyond a small tolerance (after matching adjustment settings).

---

## Part B: Machine Learning Phase

### B0. What ML is for in this project (read first)
Financial data is extremely noisy and the history is short by ML standards. Published research finds ML helps, but mainly by modeling **non-linear interactions among known signals** (momentum, liquidity, volatility), not by discovering hidden secret patterns. Realistic expectation: **incremental improvement over good rules, not a replacement for them.** The design therefore:

1. Uses ML first to **filter and size the rule-based strategies** already in the vault (meta-labeling).
2. Adds **direct prediction models** second, on targets where peer-reviewed research has found out-of-sample predictability after costs.
3. Treats every ML model as just another `Strategy` (PROJECT_SPEC 5.2): same cost model, same risk manager, same status gates, same paper-trading requirement. **No special treatment.**

### B1. Guiding principles
- **Leakage is the #1 enemy.** Any feature that uses information from after the decision time invalidates the model. Enforce structurally, test explicitly (B6).
- **Simple before complex.** Every model must beat (a) the rule strategy it filters, and (b) a regularized linear/logistic baseline, out-of-sample and after costs. Otherwise it's rejected.
- **Count every trial.** Every feature set, hyperparameter search and model variant is logged. Overfitting statistics (Deflated Sharpe, PBO) use that count.
- **Locked final holdout.** The most recent period (default: last 12–18 months, kept shorter because free minute history starts in 2016) is never touched during development. It's used once per model family, at the end. Using it twice means it's no longer a holdout.
- **Interpretability required.** Every model ships with feature importance (computed out-of-sample) and a plain-English model card in the vault.

### B2. Architecture
```
src/tradesim/ml/
├── features/      # feature definitions, versioned; point-in-time only
├── labels/        # labeling methods (B4)
├── datasets/      # assembles (features, labels, weights, timestamps) from data store
├── validation/    # purged walk-forward + combinatorial purged CV (B5)
├── models/        # model wrappers with a common fit/predict interface
├── registry/      # saved models + metadata (data version, feature version, params, metrics)
├── importance/    # out-of-sample feature importance
└── strategy.py    # MLStrategy: wraps a registered model as a PROJECT_SPEC Strategy
```

### B3. Features (point-in-time, versioned)
Start with features grounded in the vault's research. Don't dump hundreds of indicators.
- **Returns over multiple horizons** (minutes to 12 months), including overnight vs intraday split
- **Volatility**: realized vol, ATR, range; volatility regime
- **Volume/liquidity**: relative volume by time-of-day, dollar volume, spread proxies
- **Time**: minutes since open, day of week, turn-of-month flag, distance to close
- **Market context**: index return so far today, first-half-hour return, VIX level/change (if data available)
- **Rule-strategy outputs**: each vault strategy's signal and its internal values (e.g. RSI(2), distance from VWAP, noise-area position)
- **Cross-sectional ranks** (for multi-stock): rank of each feature across the universe at that time

Each feature definition declares the latest timestamp it reads. A unit test verifies that value is ≤ the decision time.

### B4. Labels (targets)
Support, in this order:
1. **Meta-labels (primary approach):** for each signal from a vault rule strategy, label = 1 if the trade (with its real stops, targets and costs) was profitable, else 0. The model learns *when the rule works*, and its probability is used to skip or size trades.
2. **Triple-barrier labels:** profit-take barrier, stop-loss barrier (both volatility-scaled), and a time limit. Label = which barrier was hit first.
3. **Fixed-horizon returns** (e.g. next 30 minutes, next day) as a regression target, mainly for baselines.

Labels look into the future by design. Every label stores its **start and end timestamp** so validation can purge overlaps (B5).

### B5. Validation (the core of this phase)
- **Purged walk-forward** as the default: train on the past, test on the next window, roll forward. Remove ("purge") training samples whose label period overlaps the test window, and add an **embargo** gap after each test window (default 1–2% of samples).
- **Combinatorial purged cross-validation (CPCV)** to get a distribution of out-of-sample results rather than one path; feeds the Probability of Backtest Overfitting estimate.
- **Never** use standard shuffled k-fold on time series.
- Hyperparameter tuning happens **inside** the training folds only.
- Output per model: out-of-sample predictions for every period, which are then fed through the **normal backtest engine with full costs**. Model accuracy alone is never reported as success.

### B6. Leakage and sanity tests (must pass before any result is reported)
- **Shuffle test:** retrain with labels randomly shuffled. Performance must collapse to ~zero. If it doesn't, there's leakage.
- **Future-feature test:** deliberately add a future-looking feature; the pipeline's point-in-time checks must reject it.
- **Delay test:** shift all features one extra bar later. Performance should degrade only modestly; a collapse suggests the model depends on timing artifacts.
- **Cost test:** results at 2× costs (same as PROJECT_SPEC 6).

### B7. Model ladder (each step must beat the previous, out-of-sample, after costs)
1. Rule strategy alone (from the vault): the benchmark
2. Logistic / ridge / lasso regression on features
3. Gradient-boosted trees (e.g. LightGBM or XGBoost), likely the main workhorse
4. Random forest / ensembles
5. Neural networks: **only** if 3–4 show real out-of-sample value and there's enough data. Not in the first iteration.

### B8. Evaluation & promotion
A model can move to `paper` only if, on the out-of-sample periods **and** then the locked holdout:
- Improves the underlying rule strategy's after-cost expectancy or Sharpe, or the risk-adjusted result vs buy-and-hold for direct models
- Passes all B6 tests
- Deflated Sharpe Ratio (using the logged trial count) is acceptable
- Feature importance makes economic sense (no reliance on a single odd feature)
- Stable across sub-periods and market regimes (see vault: Market Regimes)

Then the same paper-trading gate as every other strategy (PROJECT_SPEC 6).

### B9. Live monitoring & retraining (paper and later live)
- Track prediction distribution and feature distributions vs training (drift alerts).
- Track live hit rate and expectancy vs the out-of-sample expectation; auto-demote to `paper-failed` if live results fall outside a preset band.
- Retraining on a fixed schedule (default monthly for intraday, quarterly for swing; **ASK**), always with the same validation pipeline. A retrained model is a new model version and goes back through the gates.

### B10. Vault integration
- One **model card** note per model in `vault/Models/`: target, features, label method, training period, validation results, holdout result (once), feature importance chart, known weaknesses, linked rule strategy.
- Model cards use the same `status` lifecycle as strategies.
- Results notes link to the model card.

### B11. Build phases
- **ML-0:** Data store (Part A) + quality checks.
- **ML-1:** Feature pipeline with point-in-time enforcement + tests. Labels (meta, triple-barrier, fixed horizon).
- **ML-2:** Validation framework (purged walk-forward, CPCV, embargo) + leakage tests (B6). Prove it on a synthetic dataset with a known signal, and a pure-noise dataset where it must find nothing.
- **ML-3:** First real model: meta-labeling on the best-surviving **ETF** rule strategy, logistic baseline → gradient boosting.
- **ML-4:** MLStrategy wrapper, full engine backtest with costs, model registry, model cards in vault.
- **ML-5:** Direct-prediction track: intraday direction for liquid ETFs (SPY, QQQ, IWM, etc.) on 2016+ minute data, using the same pipeline.
- **ML-6:** Paper trading with monitoring (B9).
- **ML-7 (deferred):** Stock-level models, only after delisted coverage is verified or the nightly archive has enough history.

At the end of each phase, summarize results and wait for the user's go-ahead.

### B12. Open decisions (ASK)
1. Hardware: CPU only, or a GPU available? (Gradient boosting runs fine on CPU; neural nets later may want a GPU.)
2. Libraries: default proposal is scikit-learn + LightGBM + an existing purged-CV implementation or a small custom one. OK?
3. First ML target: meta-labeling which vault strategy? (Pick after Phase 2–3 backtests show which rules survive.)
4. Retraining frequency.
5. Length of the locked holdout period (default 12–18 months).
6. ~~Data budget~~ **Decided:** free data only (see vault: Free Data Plan).
