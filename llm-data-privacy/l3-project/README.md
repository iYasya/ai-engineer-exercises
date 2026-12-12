# llm-data-privacy, level 3 — PII-safe gateway for support tickets

The level 3 project of the `llm-data-privacy` skill in the tracker.

## Project

A PII-safe gateway for LLM processing of support tickets: (1) PII is detected and pseudonymised
before any provider call, with recall of at least 95% on a labelled set of 200 tickets, internal IDs
included; (2) an automated test scans the run's logs and traces and finds no original PII value;
(3) retention runs as a daily job, the content retention period is set by config and covered by
tests; (4) an erasure endpoint removes a user's data from PostgreSQL, the vector index, the cache and
provider-side storage, and writes an audit log entry without the data itself.

**Stack:** Presidio (Analyzer, Anonymizer; optional extra `presidio`), `anthropic` Messages API
(default model `claude-opus-5-5`), FastAPI, pydantic, PostgreSQL (monthly partitions).

## Scaffold

- `src/pii_gateway/models.py` — `PiiType`, `PiiSpan`, `Ticket`, `LabelledTicket`, `Recall`, `ErasureReport`.
- `src/pii_gateway/detection.py` — `PiiDetector` protocol, `PresidioDetector`, `load_labelled_tickets`,
  `recall_by_type`; `LabelFileDetector` is a working fake (test infrastructure).
- `src/pii_gateway/pseudonymize.py` — `pseudonymize`, `restore`, `PlaceholderMap`.
- `src/pii_gateway/provider.py` — `LlmProvider` protocol, `ProviderResponse` (text + usage), `AnthropicProvider`;
  `RecordingProvider` (working fake that records the request bodies).
- `src/pii_gateway/gateway.py` — `Tracer` protocol, `Pricing`, `PiiGateway.process`.
- `src/pii_gateway/leakscan.py` — `scan_for_pii`; `RecordingTracer` is a working fake.
- `src/pii_gateway/stores.py` — store protocols and working in-memory fakes (conversations, a
  per-user id store reused for the vector index, cache and provider storage, audit log), plus the
  `PostgresStore` stub (psycopg) for conversations and content partitions, `PgVectorIndex` (pgvector)
  and `AnthropicFileStorage` (Files API deletion, ownership kept in `provider_files`). The response
  cache has only the in-memory fake: pick your cache and write its adapter.
- `src/pii_gateway/retention.py` — `RetentionConfig`, `run_retention`, the `run_daily` job loop,
  `partitions_to_drop`, `drop_partition_sql`.
- `src/pii_gateway/erasure.py` — `ErasureService.erase`, `create_app` (FastAPI).
- `db/schema.sql`, `docker-compose.yml` — metadata table, month-partitioned content table, embeddings
  and provider-file ownership tables, and PostgreSQL with pgvector for the integration tests.
- `tests/conftest.py` — `labelled`, `detector`, `provider`, `tracer`, store fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Tests never hit the network or a real LLM. Tests marked `integration` need PostgreSQL
(`docker compose up -d`) and are deselected by default; run them with `uv run pytest -m integration`.
`PresidioDetector` needs `uv sync --extra presidio` and a spaCy model (`python -m spacy download
en_core_web_lg`); that download is a manual step, not part of the checks. Tests that use it are marked
`presidio` and deselected by default; run them with `uv run --extra presidio pytest -m presidio`.

Outside the scaffold (documents): the data inventory and the provider data-controls decision record.
The 200-ticket labelled set is yours to build.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
