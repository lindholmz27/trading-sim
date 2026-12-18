# tradesim

Read PROJECT_SPEC.md before planning any phase. It is the spec of record.

`ML_PHASE_SPEC.md` is a companion spec for a later ML phase (meta-labeling, feature
pipeline, validation). It depends on Phases 0-3 being done and trusted first — don't start
on it early. `~/Desktop/portfolio/projects/trading-sim-data/` (outside this repo, not git)
is the historical data store that spec's Part A describes; it's separate from this repo's
own `data/cache/` CSV cache and isn't wired into the codebase yet (that's ML-0).

Phase 0 (scaffold) and Phase 2 (backtester) are complete. Phase 1's vault *content*
(Templates, Home.md, example strategies, researched strategy/concept notes, plus
Execution/Infrastructure notes) exists under `vault/` — supplied pre-written. Phase 1's
code (note parser + validator) got built as part of Phase 2 since the backtester needed it
anyway (`src/tradesim/vault/`: `parser.py`, `schema.py`, `loader.py`, `writer.py`,
`results.py`). Phase 2 built: data layer + CSV adapter (`src/tradesim/data/`), strategy
interface + the two example strategies (`src/tradesim/strategies/`), the event-driven
engine with a pessimistic fill model (`src/tradesim/engine/`), risk manager + kill switch
(`src/tradesim/risk/`), `SimBroker` (`src/tradesim/brokers/`), analytics with auto-flags
and PNG charts (`src/tradesim/analytics/`), and vault write-back (Result notes, an
auto-generated marker region in `Home.md` that never touches the hand-written content
around it). `tradesim backtest`/`report`/`vault sync`/`data fetch` are real now;
`walkforward`/`paper start`/`paper status`/`kill` are still "not implemented yet" stubs
(Phase 3/4).

Next up: **Phase 3 (real data)** — choosing a market data provider/broker (see
`vault/Infrastructure/`), building its adapter, and walk-forward/sensitivity/cost-stress
tests. Several open decisions from `PROJECT_SPEC.md` section 9 are still unresolved
(market, data provider, broker, symbol universe) — ask the user, don't assume.

- Install dependencies with `uv sync`.
- Run tests with `uv run pytest`.

Finish and test each phase, then get the user's go-ahead before starting the next phase.
