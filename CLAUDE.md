# tradesim

Read PROJECT_SPEC.md before planning any phase. It is the spec of record.

`ML_PHASE_SPEC.md` is a companion spec for a later ML phase (meta-labeling, feature
pipeline, validation). It depends on Phases 0-3 being done and trusted first — don't start
on it early. `~/Desktop/portfolio/projects/trading-sim-data/` (outside this repo, not git)
is the historical data store that spec's Part A describes; it's separate from this repo's
own `data/cache/` CSV cache and isn't wired into the codebase yet (that's ML-0).

Phase 0 (scaffold), Phase 2 (backtester), and Phase 3 (real data) are complete. Phase 1's
vault *content* (Templates, Home.md, example strategies, researched strategy/concept notes,
plus Execution/Infrastructure notes) exists under `vault/` — supplied pre-written. Phase 1's
code (note parser + validator) got built as part of Phase 2 since the backtester needed it
anyway (`src/tradesim/vault/`: `parser.py`, `schema.py`, `loader.py`, `writer.py`,
`results.py`). Phase 2 built: data layer + CSV adapter (`src/tradesim/data/`), strategy
interface + the two example strategies (`src/tradesim/strategies/`), the event-driven
engine with a pessimistic fill model (`src/tradesim/engine/`), risk manager + kill switch
(`src/tradesim/risk/`), `SimBroker` (`src/tradesim/brokers/`), analytics with auto-flags
and PNG charts (`src/tradesim/analytics/`), and vault write-back (Result notes, an
auto-generated marker region in `Home.md` that never touches the hand-written content
around it).

**Phase 3 decisions (resolved, don't re-ask):** market = US ETFs; data provider AND future
broker = Alpaca (free tier); symbol universe (`config/universe.yaml`) = SPY, QQQ, IWM, EFA,
EEM, TLT, IEF, GLD, DBC. Phase 3 built `AlpacaDataSource` (`src/tradesim/data/alpaca_source.py`,
cache-first: checks the existing CSV cache before calling Alpaca's API, merges/dedupes new
fetches into it, reads everything back through `CSVDataSource` — one code path). Real API
keys live in `.env` (gitignored) as `ALPACA_API_KEY_ID`/`ALPACA_API_SECRET_KEY`/
`ALPACA_BASE_URL` — never print/log them. `tradesim data fetch`/`walkforward`/`sensitivity`/
`cost-stress` are all real now (the last two are new CLI subcommands beyond PROJECT_SPEC
5.8's original list, added per section 6's testing-methodology requirements). Only
`paper start`/`paper status`/`kill` remain stubs (Phase 4).

**Known issue, not a code bug:** the live Alpaca smoke test failed with a 401 — the user's
`.env` key lengths (44/26 chars) don't match Alpaca's documented paper-key format (~20-char
`PK...` id / ~40-char secret), suggesting mis-pasted or stale keys. All 55 tests pass against
mocked responses and the synthetic fixture regardless; only the one live network call is
blocked pending the user regenerating keys from the Alpaca dashboard.

Next up: **Phase 4 (paper trading)** — live data streaming, `PaperBroker` (Alpaca, same
adapter as the data source), scheduler, status command, kill switch for real, daily reports
into the vault. Needs the live Alpaca connection actually working first (see "Known issue"
above).

- Install dependencies with `uv sync`.
- Run tests with `uv run pytest`.

Finish and test each phase, then get the user's go-ahead before starting the next phase.
