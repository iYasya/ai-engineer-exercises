# text-to-sql, level 3 — Chat with an analytics database

The level 3 project of the `text-to-sql` skill in the tracker.

## Project

A "chat with your analytics DB" service over Pagila (`devrimgunduz/pagila`) in PostgreSQL: (1)
queries run under a read-only role with `statement_timeout`, `sqlglot` does the validation, and
tests prove that write attempts, multi-statements and access to tables outside the allow-list are
rejected; (2) schema linking and a store of verified question → SQL pairs from which few-shot
examples are selected; (3) an eval set of 50+ questions (extending the 20 from Task 3) labelled by
difficulty (single table, joins, grouped aggregations, nested queries) with a report table `category
| questions | execution_accuracy`; (4) an answer contains the SQL, a result table and a short
explanation, and for an ambiguous question the service asks a clarifying question instead of
guessing, checked on 5+ ambiguous questions in the eval set. (Paid API, ~$2.)

**Stack:** PostgreSQL, `sqlglot`, `psycopg` (async), `anthropic` Messages API (default model
`claude-opus-5-5`), pydantic.

## Scaffold

- `src/chat_sql/guard.py` — `SqlGuard.check`, `GuardResult`, `GuardViolation`.
- `src/chat_sql/executor.py` — `ReadOnlyExecutor.run`, `QueryResult`, `SqlExecutionError`.
- `src/chat_sql/schema.py` — `TableInfo`/`ColumnInfo`, `load_schema`, `SchemaLinker`, the `Embedder`
  protocol and `KeywordEmbedder` (a deterministic bag-of-words embedder, test infrastructure, already working).
- `src/chat_sql/store.py` — `VerifiedPairStore` and few-shot selection.
- `src/chat_sql/answer.py` — `SqlAnswer` / `Clarification` answer model, `ModelDraft`, `TextToSqlService.ask`.
- `src/chat_sql/evalset.py` — `EvalCase` file format, `rows_match`, `run_eval`, `EvalReport` and its
  `format_table` (the `category | questions | execution_accuracy` report table).
- `db/roles.sql` — a skeleton with TODOs for the `analyst_ro` role on Pagila (the schema itself comes from
  Pagila, there is no schema file to write).
- `eval/examples.jsonl` — three example eval rows on Pagila tables (the 50+ are yours to write: extend the
  20 questions from L2 Task 3, with at least 5 ambiguous ones); `eval/verified_pairs.example.jsonl` — one
  example verified pair.
- `tests/conftest.py` — `scripted_client` (scripts `messages.create` and `messages.parse`),
  `text_reply`, `draft_reply`, `guard`, `tables`, `embedder`, `dsn` (working fixtures).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

## Demo database

Pagila (`devrimgunduz/pagila`), the DVD-rental sample database, already loaded in L2 Task 1. Not
downloaded or created by the scaffold. Run PostgreSQL yourself (local install or your own container), load
Pagila from `devrimgunduz/pagila`, apply `db/roles.sql`, and export `CHAT_SQL_DSN` with the `analyst_ro`
credentials. The allow-list is `ALLOWED_TABLES` in `guard.py` (`customer`, `rental`, `payment`, `film`, `category`,
`film_category`, `inventory`) and must equal the `SELECT` grants in `db/roles.sql`; keep `staff` (password
hashes) outside it.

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
