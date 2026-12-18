# tradesim

Read PROJECT_SPEC.md before planning any phase. It is the spec of record.

Phase 0 scaffold is complete.

Phase 1's vault *content* (Templates, Home.md, the two pipeline-test example strategies,
plus real researched strategy/concept notes) already exists under `vault/` — it was supplied
pre-written, not built by this repo's own code. What's still missing for Phase 1: the note
parser + validator (`src/tradesim/vault/`, currently an empty stub) that reads these notes
and validates their frontmatter against the schema in PROJECT_SPEC.md section 5.7.

- Install dependencies with `uv sync`.
- Run tests with `uv run pytest`.

Finish and test each phase, then get the user's go-ahead before starting the next phase.
