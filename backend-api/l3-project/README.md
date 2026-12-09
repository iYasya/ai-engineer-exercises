# backend-api, level 3 — Document Management API

The level 3 project of the `backend-api` skill in the tracker.

## Project

A Document Management API on FastAPI: user sign-up and auth, document upload, metadata in PostgreSQL
with migrations, CRUD with an ownership check, and background processing after upload. A clear module
structure (routers, services, repositories), complete OpenAPI docs, a single error format that leaks no
internals, structured logs with a request id, and configuration through environment variables. The
project starts with one command via Docker Compose, and the unit and integration tests (with
`dependency_overrides`) pass without external services.

**Stack:** FastAPI, SQLAlchemy 2 async + asyncpg, Alembic, pydantic-settings, pyjwt, pwdlib (argon2).

## Scaffold

- `src/document_api/config.py` — `Settings` from `DOCAPI_*` environment variables.
- `src/document_api/models.py` — `User` and `Document` ORM models; `db.py` — engine, sessionmaker,
  `get_sessionmaker`, `get_session`.
- `src/document_api/schemas.py` — create / update / read schemas, `ErrorResponse`.
- `src/document_api/errors.py` — `AppError` hierarchy and `register_exception_handlers`.
- `src/document_api/security.py`, `deps.py` — password hashing, JWT, `get_current_user`.
- `src/document_api/routers/`, `services/`, `repositories/` — the three layers.
- `src/document_api/storage.py`, `processing.py` — file storage and the background task.
- `src/document_api/logging_setup.py` — JSON logs and the `X-Request-ID` middleware.
- `src/document_api/main.py` — `create_app`.
- `docker-compose.yml`, `.env.example` — PostgreSQL and the API service.
- `tests/conftest.py` — SQLite-in-memory engine, `app` with `dependency_overrides`, `client` on `httpx2.ASGITransport`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Still yours to add: the Alembic setup (`uv run alembic init -t async alembic`, then point `env.py` at
`Base.metadata` and `Settings().database_url`) with the first migration, and the `Dockerfile`.

Done when no test is skipped, `docker compose up --build` serves `/docs`, and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
cp .env.example .env && docker compose up --build
```
