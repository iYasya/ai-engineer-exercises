# backend-api, level 3 — Document Management API

The level 3 project of the `backend-api` skill in the tracker.

## Project

A Document Management API on FastAPI: (1) sign-up and login (OAuth2 password flow, `pwdlib` Argon2, `PyJWT`); (2) document upload with a size limit, metadata in PostgreSQL through async SQLAlchemy with Alembic migrations, and CRUD with an ownership check (another user's document is a 404); (3) background processing after upload (`BackgroundTasks`: `sha256`, word count, `status` from `pending` to `processed`); (4) a routers / services / repositories module structure, OpenAPI docs with tags and error responses, and a single error format `{"error": {"code", "message"}}` that leaks no internals; (5) JSON logs with an `X-Request-ID` and configuration through environment variables (`pydantic-settings`); (6) the tests (with `dependency_overrides`) pass without external services, and `docker compose up -d db`, `uv run alembic upgrade head` and `uv run uvicorn --factory document_api.main:create_app` start the API against PostgreSQL.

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
- `docker-compose.yml`, `.env.example` — PostgreSQL only (`db`); the API runs on the host with uvicorn.
- `tests/conftest.py` — SQLite-in-memory engine, `app` with `dependency_overrides`, `client` on `httpx2.ASGITransport`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Still yours to add: the Alembic setup (`uv run alembic init -t async alembic`, then point `env.py` at
`Base.metadata` and `Settings().database_url`) with the first migration. Alembic and async SQLAlchemy come
from the `sql-postgres` skill.

Done when no test is skipped, the three commands from (6) start the API on PostgreSQL and `/docs` opens, and
all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
cp .env.example .env
docker compose up -d db
uv run alembic upgrade head
uv run uvicorn --factory document_api.main:create_app
```
