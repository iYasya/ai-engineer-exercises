# messaging-event-driven, level 3 — Event-driven document ingestion

The level 3 project of the `messaging-event-driven` skill in the tracker.

## Project

Event-driven document ingestion: the API (a modular monolith) stores the document and its event
through a transactional outbox, a relay publishes events to SNS, and separate SQS queues feed
consumers for parsing, embeddings and summarization. Consumers are idempotent, have a DLQ with a
redrive procedure, use FIFO where order matters, cap concurrency to LLM rate limits and send
heartbeats for long calls. A trace id travels in message attributes from the API to every consumer,
and queue depth and age show up in metrics. Everything runs locally through LocalStack in Docker
Compose, and integration tests cover duplicates, consumer crashes and poison messages. The README
has an ADR: why SQS/SNS rather than Kafka or RabbitMQ, and why a modular monolith rather than
microservices.

**Stack:** boto3 against LocalStack (SNS, SQS), PostgreSQL (psycopg), `anthropic` Messages API for
summarization (default model `claude-opus-5-5`).

## Scaffold

- `src/event_ingestion/events.py` — `DocumentEvent` envelope (`to_body`, `from_body`).
- `src/event_ingestion/tracing.py` — trace id helpers and the message attributes.
- `src/event_ingestion/broker.py` — the `Broker` protocol, `Topology` / `QueueSpec`,
  `DEFAULT_TOPOLOGY` (topic `document-events`, queues `parse` (FIFO), `embed`, `summarize`).
- `src/event_ingestion/fakes.py` — `FakeBroker` (visibility timeout, DLQ, FIFO groups, dedup, filter
  policies, redrive, virtual `FakeClock`), `InMemoryRepository`, `InMemoryProcessedEvents` (test
  infrastructure, already working: the unit tests of consumers run without LocalStack).
- `src/event_ingestion/sqs.py` — `Boto3Broker`, the real SNS/SQS implementation.
- `src/event_ingestion/models.py` — `Document`, `OutboxRow`, `DocumentRepository`, `ProcessedEvents`.
- `src/event_ingestion/postgres.py` — PostgreSQL repository and processed-events store.
- `src/event_ingestion/service.py` — `IngestionService.upload_document` (API side of the outbox).
- `src/event_ingestion/relay.py` — `OutboxRelay`.
- `src/event_ingestion/consumer.py` — `Consumer`, `ConsumerConfig`, `RateLimited`: heartbeat, backoff,
  concurrency cap.
- `src/event_ingestion/handlers.py` — the `ProcessingStore` port and the parse, embed and summarize
  handlers.
- `src/event_ingestion/ops.py` — queue metrics, DLQ peek and redrive.
- `sql/schema.sql`, `docker-compose.yml` — skeletons for PostgreSQL and LocalStack (not started by
  the scaffold).
- `tests/conftest.py` — `broker`, `repo`, `processed`, `make_event`, `localstack_url`, `postgres_dsn`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `tests/test_localstack.py` — the `integration` tests (duplicates, consumer crash, poison messages,
  outbox crash, FIFO, metrics).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design
needs it.

Tests marked `integration` need `docker compose up -d` (LocalStack and PostgreSQL) and are
deselected by default through `addopts`; run them with `uv run pytest -m integration`.

The ADR (SQS/SNS versus Kafka and RabbitMQ; modular monolith versus microservices) is a document
and goes in this README below the scaffold section; it is not scaffolded.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run pytest -m integration   # with docker compose up -d
uv run ruff format . && uv run ruff check .
uv run mypy
```
