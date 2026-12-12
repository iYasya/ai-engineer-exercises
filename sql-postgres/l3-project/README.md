# sql-postgres, level 3 — Document data layer

The level 3 project of the `sql-postgres` skill in the tracker.

## Project

The data layer for the Document Management API: an async repository, migrations from scratch, and
indexed search over JSONB metadata. Criteria: `alembic upgrade head` works on an empty database and
so does `downgrade`, key queries use indexes according to `EXPLAIN`, and integration tests run on a
real PostgreSQL.

The domain model is that of the `backend-api` level 3 project (`users`, `documents`), plus a
`metadata JSONB` column on `documents`. This is a standalone project: it does not import the API.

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

Done when no test is skipped (including the `integration` ones) and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format . && uv run ruff check .
uv run mypy
uv run pytest
uv run pytest -m integration
uv run alembic upgrade head && uv run alembic downgrade base   # against docker compose db
```
