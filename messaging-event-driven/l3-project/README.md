# messaging-event-driven, level 3 — Event-driven document ingestion

The level 3 project of the `messaging-event-driven` skill in the tracker.

## Project

Event-driven ingestion of 20 FastAPI docs Markdown pages: (1) the API (a modular monolith) stores the document and its event in one transaction (transactional outbox), and a relay publishes events to an SNS FIFO topic `document-events` (`MessageGroupId` = document id); (2) filter policies route `document.uploaded` to a FIFO parse queue and `document.parsed` to standard embed and summarize queues, and a new queue subscribes without changing the producer; (3) consumers are idempotent (a processed-event table in the same transaction as the effect), have a DLQ after 3 receives with a `StartMessageMoveTask` redrive, cap concurrency to the LLM rate limit with backoff on a 429, and send `ChangeMessageVisibility` heartbeats for long calls; (4) a trace id travels in message attributes from the API to every consumer, and `/metrics` shows each queue's and DLQ's depth (`ApproximateNumberOfMessages`, `ApproximateNumberOfMessagesNotVisible`) and message age at receive (now − `SentTimestamp`); (5) everything runs locally through LocalStack (free Hobby auth token) and PostgreSQL in Docker Compose, and integration tests cover duplicates, a consumer killed mid-message, a poison message and a crash between commit and publish; (6) the README has an ADR (context, options, decision, consequences): SQS/SNS versus Kafka and RabbitMQ, and modular monolith versus microservices. (Paid API, ~$1 for summaries; embeddings run locally with Ollama `nomic-embed-text`.)

**Stack:** boto3 against LocalStack (SNS, SQS), PostgreSQL (psycopg), Ollama `nomic-embed-text` for
embeddings (`httpx2`), `anthropic` Messages API for summaries (`claude-haiku-5-5`, a bulk role; the
id is `SUMMARY_MODEL` in `handlers.py`). The 20 pages are FastAPI docs Markdown (`docs/en/docs` of
the FastAPI repository); fetching them is not part of the tests.

## Scaffold

- `src/event_ingestion/events.py` — `DocumentEvent` envelope (`to_body`, `from_body`).
- `src/event_ingestion/tracing.py` — trace id helpers and the message attributes.
- `src/event_ingestion/broker.py` — the `Broker` protocol, `Topology` / `QueueSpec`,
  `DEFAULT_TOPOLOGY` (topic `document-events`, queues `parse` (FIFO), `embed`, `summarize`);
  received `Message`s carry `sent_timestamp` (SQS `SentTimestamp`).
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
- `src/event_ingestion/handlers.py` — the `ProcessingStore` port, `OllamaEmbedder` and the parse,
  embed and summarize handlers; `SUMMARY_MODEL`, `SUMMARY_MAX_TOKENS`, `SUMMARY_EFFORT` and `EMBEDDING_MODEL` constants.
- `src/event_ingestion/ops.py` — queue depth, message age at receive (`QueueSample.receive_age_seconds`;
  SQS has no age attribute, `ApproximateAgeOfOldestMessage` is a CloudWatch metric), DLQ peek and
  redrive.
- `sql/schema.sql`, `docker-compose.yml`, `.env.example` — skeletons for PostgreSQL, LocalStack
  (pinned tag, `LOCALSTACK_AUTH_TOKEN` from `.env`) and Ollama with an init step that pulls the
  model (not started by the scaffold).
- `tests/conftest.py` — `broker`, `repo`, `processed`, `make_event`, `localstack_url`, `postgres_dsn`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `tests/test_localstack.py` — the `integration` tests (duplicates, consumer crash, poison messages,
  outbox crash, FIFO, metrics).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design
needs it.

LocalStack needs an auth token since 2026.03; the free Hobby plan covers non-commercial use. Create
an account at https://app.localstack.cloud, copy the token, then `cp .env.example .env` and paste it
into `LOCALSTACK_AUTH_TOKEN` (`.env` is gitignored).

Tests marked `integration` need `docker compose up -d` (LocalStack and PostgreSQL) and are
deselected by default through `addopts`; run them with `uv run pytest -m integration`.

The ADR (SQS/SNS versus Kafka and RabbitMQ; modular monolith versus microservices) is a document
and goes in this README below the scaffold section; it is not scaffolded.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
uv run pytest -m integration   # with docker compose up -d
```
