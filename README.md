# trading-sim

Paper trading simulator + Obsidian strategy brain.

A local system for testing trading strategies honestly before risking real money: strategies
live as notes in an Obsidian vault, get backtested on historical data with realistic fills,
fees and slippage, and only strategies that survive out-of-sample testing move on to paper
trading. Real-money trading is an explicit, separate, later phase — not a default.

See [`PROJECT_SPEC.md`](./PROJECT_SPEC.md) for the full design: goals, guiding principles,
architecture, build phases, and open decisions still to be made.

**Status:** Phase 0 (scaffold) complete - repo layout, config, CLI skeleton in place; no real logic yet.
