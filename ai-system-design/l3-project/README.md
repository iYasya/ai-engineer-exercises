# ai-system-design, level 3 — Multi-tenant knowledge assistant skeleton

The level 3 project of the `ai-system-design` skill in the tracker.

## Project

An architecture review of your own AI system (for example, an enterprise knowledge assistant): a design
doc in English with requirements, load and cost estimates, a component diagram and the sequence of the
main request; ADRs for at least three key decisions (vector store, multi-tenancy, model routing) with the
alternatives considered; a working skeleton that backs those decisions: an LLM gateway with per-tenant
quotas, routing and fallback, background ingestion through a queue, and tracing from the API to the LLM
and the database; and a section on limitations, failure points and what changes at 10 times the load.

**Stack:** FastAPI, pydantic, `anthropic` async SDK (default model `claude-opus-5-5`), an in-memory
queue/vector store/LLM in tests, Redis and PostgreSQL only behind the `integration` marker.

**Outside the scaffold:** the design doc, the ADRs, the estimates, the diagrams and the limitations
section are documents you write in `docs/`; nothing here templates them.

## Scaffold

The focus is multi-tenancy (tenant context, quotas, isolation) and routing policy. Provider retries and
backoff are the `llm-reliability` gateway's job and are not repeated here.

- `src/knowledge_assistant/tenancy.py` — `Plan`, `TenantContext`, contextvar `current()`, `resolve_tenant`.
- `src/knowledge_assistant/quotas.py` — `QuotaEnforcer` (reserve / settle), `QuotaStore`, `QuotaExceeded`.
- `src/knowledge_assistant/routing.py` — `choose_route` policy, `RoutingConfig`, `Route`.
- `src/knowledge_assistant/llm.py` — `LlmClient` protocol, request/response types, `AnthropicLlm` adapter.
- `src/knowledge_assistant/gateway.py` — `Gateway.complete`: quota, route, fallback, settle, trace.
- `src/knowledge_assistant/ingestion.py` — `Job`, `JobQueue`, `VectorStore`, `Embedder`, `IngestionWorker`.
- `src/knowledge_assistant/tracing.py` — `Tracer`, `Span`, `inject`/`extract` across the queue.
- `src/knowledge_assistant/adapters.py` — `RedisJobQueue` and `PgVectorStore` stubs for the `integration` tests.
- `src/knowledge_assistant/api.py` — `Deps`, request models, `create_app` with `/ask`, `/documents`, `/jobs/{id}`.
- `tests/fakes.py` — working test infrastructure: `ScriptedLlm`, `InMemoryQuotaStore`, `InMemoryQueue`,
  `InMemoryVectorStore` (tenant-filtered cosine search), `HashEmbedder`, `FakeClock`, `CollectingSink`, `DictDirectory`, plans.
- `tests/conftest.py` — fixtures built on those fakes (tenants `acme` and `tiny`, API keys `key-acme` and `key-tiny`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_integration.py` carries the
  `integration` marker (real Redis and PostgreSQL via Docker); it and the `live` marker are deselected by
  default through `addopts`; run them with `uv run pytest -m integration`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
