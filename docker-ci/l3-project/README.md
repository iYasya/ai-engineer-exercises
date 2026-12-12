# docker-ci, level 3 — Deploying an AI application

The level 3 project of the `docker-ci` skill in the tracker.

## Project

Deploying an AI application: Docker Compose for local runs with separate API and worker processes,
PostgreSQL with pgvector, Redis, and background document ingestion through a queue. Configuration
only through environment variables (`.env.example` in the repo, no secrets in the repo or the image),
health checks for the API and its dependencies, and CI on every PR that runs the linter and tests
automatically. Monitoring and tracing let you follow a request from the API to the LLM and the
database, latency and token cost are measured, an outage of the external LLM API is handled in a
controlled way, and the system deploys to a clean environment by following the README.

**Stack:** Docker, Docker Compose, FastAPI, `pydantic-settings`, PostgreSQL + pgvector (`asyncpg`),
Redis, `anthropic` (default model `claude-opus-5-5`), OpenTelemetry (API + SDK), GitHub Actions, uv.

## Scaffold

- `src/doc_app/settings.py` — `Settings` (pydantic-settings, `SecretStr` key), `get_settings`.
- `src/doc_app/models.py` — `IngestJob`, response models, `LlmUsage`, `LlmAnswer`.
- `src/doc_app/queue.py` — `JobQueue` protocol (with a dead-letter list), `RedisQueue` stub,
  `InMemoryQueue` (test double, already working).
- `src/doc_app/store.py` — `DocumentStore` and `Embedder` protocols, `PgDocumentStore` stub
  (pgvector), `InMemoryDocumentStore` (test double, already working).
- `src/doc_app/api.py` — `create_app` with `/health`, `/ready`, `POST /documents`.
- `src/doc_app/worker.py` — `process_job`, `run_worker`, `main`.
- `src/doc_app/llm.py` — `Llm` protocol, `LlmPrices` (from settings, not hard-coded), `LlmClient`
  (injectable clock and sleep) and the controlled-outage contract (`LlmUnavailable`).
- `src/doc_app/telemetry.py` — logging, tracing, metrics and trace propagation hooks.
- `Dockerfile`, `.dockerignore`, `docker-compose.yml`, `.env.example` — skeletons with TODO comments.
- `ci/ci.yml` — CI workflow skeleton. GitHub only runs `.github/workflows/` at a repository root,
  so when this project becomes its own repo, copy it to `.github/workflows/ci.yml`.
- `tests/conftest.py` — `FakeLlm`, `FakeEmbedder` and the `queue`, `store`, `embedder`, `llm`
  fixtures (working test infrastructure).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `tests/test_stack.py` — `integration` tests that need the Compose stack; deselected by default
  (`addopts = "-m 'not integration'"`), run them with `uv run pytest -m integration`.

Deliverables outside the scaffold: the README section "run from a clean environment" and the
image size comparison note.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run pytest -m integration   # with the stack up
uv run ruff format . && uv run ruff check .
uv run mypy
```
