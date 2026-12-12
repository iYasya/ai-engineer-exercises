# text-to-sql, level 3 — Chat with an analytics database

The level 3 project of the `text-to-sql` skill in the tracker.

## Project

A "chat with your analytics DB" service over a PostgreSQL demo database (Pagila or a generated
e-commerce schema): (1) queries run under a read-only role with `statement_timeout`, `sqlglot` does the
validation, and tests prove that write attempts, multi-statements and access to tables outside the
allow-list are rejected; (2) schema linking and a store of verified question → SQL pairs from which
few-shot examples are selected; (3) an eval set of 50+ questions labelled by difficulty (single table,
joins, grouped aggregations, nested queries) with an execution-accuracy report for each category; (4) an
answer contains the SQL, a result table and a short explanation, and for an ambiguous question the
service asks a clarifying question instead of guessing.

**Stack:** PostgreSQL, `sqlglot`, `psycopg` (async), `anthropic` Messages API (default model
`claude-opus-5-5`), pydantic.

## Scaffold

- `src/chat_sql/guard.py` — `SqlGuard.check`, `GuardResult`, `GuardViolation`.
- `src/chat_sql/executor.py` — `ReadOnlyExecutor.run`, `QueryResult`, `SqlExecutionError`.
- `src/chat_sql/schema.py` — `TableInfo`/`ColumnInfo`, `load_schema`, `SchemaLinker`, the `Embedder`
  protocol and `KeywordEmbedder` (a deterministic bag-of-words embedder, test infrastructure, already working).
- `src/chat_sql/store.py` — `VerifiedPairStore` and few-shot selection.
- `src/chat_sql/answer.py` — `SqlAnswer` / `Clarification` answer model, `ModelDraft`, `TextToSqlService.ask`.
- `src/chat_sql/evalset.py` — `EvalCase` file format, `rows_match`, `run_eval`, `EvalReport`.
- `db/schema.sql`, `db/roles.sql` — skeletons with TODOs for the demo schema and the `analyst_ro` role.
- `eval/examples.jsonl` — three example eval rows (the 50+ are yours to write, including at least one
  ambiguous question); `eval/verified_pairs.example.jsonl` — one example verified pair.
- `tests/conftest.py` — `scripted_client` (scripts `messages.create` and `messages.parse`),
  `text_reply`, `draft_reply`, `guard`, `tables`, `embedder`, `dsn` (working fixtures).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

## Demo database

Not downloaded or created by the scaffold. Run PostgreSQL yourself (local install or your own
container), load either Pagila or your own generated e-commerce data into `db/schema.sql`, apply
`db/roles.sql`, and export `CHAT_SQL_DSN` with the `analyst_ro` credentials.

## Markers

`integration` (needs `CHAT_SQL_DSN` and the demo database) and `live` (needs `ANTHROPIC_API_KEY`) are
deselected by default via `addopts`. Run them with
`uv run pytest -m integration -o addopts=""` or `-m live -o addopts=""`. Guard, schema, store, answer
and eval-format tests are pure unit tests.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
