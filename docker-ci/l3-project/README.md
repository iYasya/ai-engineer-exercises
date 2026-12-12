# docker-ci, level 3 — Deploying an AI application

The level 3 project of the `docker-ci` skill in the tracker.

## Project

Deploying an AI application that indexes 20 FastAPI docs Markdown pages: (1) Docker Compose runs the API and a separate worker from one multi-stage image (uv, non-root), PostgreSQL with pgvector, Redis and a local Ollama with `nomic-embed-text`; an upload enqueues a job, and the worker chunks the document, stores the embeddings in pgvector and saves an LLM summary; (2) configuration only through environment variables (`pydantic-settings`, `.env.example` in the repo, no secrets in the repo or the image); (3) `/health/live` and `/health/ready` (ready checks PostgreSQL and Redis), with ready as the API healthcheck in Compose; (4) GitHub Actions on every PR runs `ruff`, the type check and `pytest` with PostgreSQL as a service container; (5) JSON logs carry one request id from the API through the queued job into the worker, so one upload can be followed to the LLM and database calls, and `/metrics` exposes latency, tokens and cost per LLM call; (6) the LLM call has a 10 s timeout and 3 retries with backoff, then fails in a controlled way (the job is retried later or dead-lettered, never lost); (7) the README section "run from a clean environment" brings the stack up healthy from a fresh clone. (Paid API, ~$1.)

**Stack:** Docker, Docker Compose, FastAPI, `pydantic-settings`, PostgreSQL + pgvector (`asyncpg`),
Redis, Ollama (`nomic-embed-text`, called with `httpx2`), `anthropic` (`claude-haiku-5-5` for the
summaries, a bulk role; id in settings), `prometheus-client`, GitHub Actions, uv. The 20 pages are
FastAPI docs Markdown (`docs/en/docs` of the FastAPI repository); fetching them is not part of the
tests. For API tests use `httpx2.ASGITransport` (as in the `api-design` scaffold).

## Scaffold

- `src/doc_app/settings.py` — `Settings` (pydantic-settings, `SecretStr` key), `get_settings`.
- `src/doc_app/models.py` — `IngestJob`, response models, `LlmUsage`, `LlmAnswer`.
- `src/doc_app/queue.py` — `JobQueue` protocol (with a dead-letter list), `RedisQueue` stub,
  `InMemoryQueue` (test double, already working).
- `src/doc_app/store.py` — `DocumentStore` and `Embedder` protocols, `PgDocumentStore` stub
  (pgvector), `InMemoryDocumentStore` (test double, already working).
- `src/doc_app/api.py` — `create_app` with `/health/live`, `/health/ready`, `/metrics`,
  `POST /documents` and the request-id middleware.
- `src/doc_app/worker.py` — `process_job`, `run_worker`, `main`.
- `src/doc_app/llm.py` — `Llm` protocol, `LlmPrices` (from settings, not hard-coded), `LlmClient`
  (injectable clock and sleep; timeout and retries) and the controlled-outage contract
  (`LlmUnavailable`).
- `src/doc_app/telemetry.py` — JSON logging, request-id binding and Prometheus metrics hooks.
- `Dockerfile`, `.dockerignore`, `docker-compose.yml` (API, worker, PostgreSQL, Redis, `ollama`
  and an `ollama-pull` init step), `.env.example` — skeletons with TODO comments.
- `ci/ci.yml` — CI workflow skeleton. GitHub only runs `.github/workflows/` at a repository root,
  so when this project becomes its own repo, copy it to `.github/workflows/ci.yml`.
- `tests/conftest.py` — `FakeLlm`, `FakeEmbedder` and the `queue`, `store`, `embedder`, `llm`
  fixtures (working test infrastructure).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `tests/test_stack.py` — `integration` tests that need the Compose stack; deselected by default
  (`addopts = "-m 'not integration'"`), run them with `uv run pytest -m integration`.

Deliverable outside the scaffold: the README section "run from a clean environment".

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
uv run pytest -m integration   # with the stack up
```
