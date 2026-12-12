# sql-postgres, level 3 — Document data layer

The level 3 project of the `sql-postgres` skill in the tracker.

## Project

The data layer for the `users` and `documents` tables (the Document Management API model plus a `metadata JSONB` column; a standalone package that does not import the API): (1) async repositories on SQLAlchemy 2.0 (`UserRepository`, `DocumentRepository`): a duplicate email raises a domain error, and the owner's documents are listed newest first without N+1 (`selectinload`, 2 queries); (2) Alembic migrations from scratch: `upgrade head` works on an empty database, `downgrade base` removes every table and index, `alembic check` finds no drift, and a `NOT NULL` column is added to a populated table in three steps; (3) on 1,000,000 documents from `generate_series`, `EXPLAIN` shows the owner page (`WHERE user_id = ? ORDER BY created_at DESC LIMIT 20`) using the composite index with no Sort node and the `@>` metadata search using a Bitmap Index Scan on the GIN index; the README has a table `query | plan_node | execution_ms` before and after the indexes; (4) the reports from Task 4 (each user's latest document, documents per user including users with none) and an update with `FOR UPDATE` that loses no concurrent increment; (5) integration tests run on a real PostgreSQL (Testcontainers).

**Stack:** SQLAlchemy 2 async + asyncpg, Alembic, pydantic-settings, PostgreSQL 17, testcontainers.

## Scaffold

- `src/document_data/config.py` — `Settings` from `DOCDATA_*` environment variables.
- `src/document_data/db.py` — `Base`; engine, sessionmaker and `session_scope` stubs.
- `src/document_data/models.py` — `User` and `Document` columns (with `meta` mapped to `metadata`).
  Constraints and indexes are left as a TODO: they are the task.
- `src/document_data/queries.py` — statement builders (`select()`) for the key queries, so tests can
  run `EXPLAIN` on them.
- `src/document_data/repositories/` — `UserRepository`, `DocumentRepository` stubs.
- `alembic.ini`, `alembic/env.py`, `alembic/script.py.mako` — configured, working async Alembic
  (target is `Base.metadata`, URL from `Settings` or `-x url=...`). `alembic/versions/` is empty:
  the migrations are yours (`uv run alembic revision --autogenerate -m "initial schema"`).
- `scripts/seed.py` — stub that loads the 1,000,000 documents of criterion (3) with `generate_series`
  (tests may keep seeding thousands).
- `docker-compose.yml`, `.env.example` — local PostgreSQL.
- `tests/conftest.py` — working infrastructure: `database_url` (from `DATABASE_URL`, otherwise a
  testcontainers PostgreSQL), an `alembic()` helper, and `engine` / `sessionmaker` / `session`
  fixtures that migrate to `head` and back to `base`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. They carry the
  `integration` marker.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

## Integration tests

`integration` tests are deselected by default (`addopts = "-m 'not integration'"`), so the plain
`uv run pytest` needs no Docker and no database. To run them:

```bash
# Docker via testcontainers
uv run pytest -m integration
# or an existing throwaway database (it is migrated up and down, so never point at real data)
docker compose up -d db
DATABASE_URL=postgresql+asyncpg://docdata:docdata@localhost:5432/docdata uv run pytest -m integration
```

## Deliverables outside the scaffold

The README table `query | plan_node | execution_ms` for the owner page and the `@>` search, before
and after the indexes, measured on the 1,000,000 seeded rows (criterion 3).

Done when no test is skipped (including the `integration` ones) and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
uv run pytest -m integration
uv run alembic upgrade head && uv run alembic downgrade base   # against docker compose db
```
