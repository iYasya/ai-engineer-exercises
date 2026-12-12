# ai-system-design, level 3 — Multi-tenant knowledge assistant skeleton

The level 3 project of the `ai-system-design` skill in the tracker.

## Project

An architecture review of a multi-tenant knowledge assistant over the FastAPI docs Markdown (two tenants, `acme` and `tiny`, each with its own pages): (1) a design doc in English with requirements, a load and cost table `feature | requests/day | input/output tokens | price | $/month` for a stated number of tenants and traffic, a Mermaid component diagram and a Mermaid sequence of the `/ask` request; (2) ADRs (context, options, decision, consequences) for the vector store, multi-tenancy and model routing, each with at least two alternatives; (3) a working skeleton that backs those decisions: an LLM gateway with per-tenant quotas (requests and tokens per minute, a daily budget), routing between a small and a large model and fallback on retryable errors; background ingestion through a queue with retries, a DLQ and no duplicate chunks after a crash; tenant isolation in search and job status; and one trace from the API through the gateway to the LLM and the vector store; (4) a section on limitations, failure points and what changes at 10 times the load, with the new numbers from the table in (1). (Paid API, ~$2; tests use a scripted LLM.)

**Stack:** FastAPI, pydantic, `httpx2`, `anthropic` async SDK (model ids in `llm.py`: `SMALL_MODEL`
`claude-haiku-5-5` for the bulk tier, `LARGE_MODEL` `claude-opus-5-5` for the main answers), an
in-memory queue/vector store/LLM in tests, Redis, PostgreSQL and a local Ollama
(`nomic-embed-text` embedder) only behind the `integration` marker.

**Corpus:** the FastAPI docs Markdown (the `docs/en/docs` folder of the `fastapi/fastapi`
repository). Give `acme` and `tiny` disjoint sets of pages (for example `acme`: the tutorial,
`tiny`: the advanced guide) so isolation is visible in answers. Downloading the pages is not part
of the default tests.

**Outside the scaffold (deliverables you write in `docs/`; nothing here templates them):**
- `docs/design.md`: the requirements, the load and cost table
  `feature | requests/day | input/output tokens | price | $/month`, the Mermaid component diagram
  and the Mermaid sequence of `/ask`.
- `docs/adr/`: three ADRs with the headings context, options, decision, consequences: vector
  store, multi-tenancy and model routing, each with at least two alternatives.
- `docs/limits.md`: limitations, failure points and what changes at 10 times the load, with the
  recalculated cost table (the same columns as the first table, with the new numbers).

## Scaffold

The focus is multi-tenancy (tenant context, quotas, isolation) and routing policy. Provider retries and
backoff are the `llm-reliability` gateway's job and are not repeated here.

- `src/knowledge_assistant/tenancy.py` — `Plan`, `TenantContext`, contextvar `current()`, `resolve_tenant`.
- `src/knowledge_assistant/quotas.py` — `QuotaEnforcer` (reserve / settle), `QuotaStore`, `QuotaExceeded`.
- `src/knowledge_assistant/routing.py` — `choose_route` policy, `RoutingConfig`, `Route`.
- `src/knowledge_assistant/llm.py` — `LlmClient` protocol, request/response types, `AnthropicLlm` adapter, `SMALL_MODEL` / `LARGE_MODEL`.
- `src/knowledge_assistant/gateway.py` — `Gateway.complete`: quota, route, fallback, settle, trace.
- `src/knowledge_assistant/ingestion.py` — `Job`, `JobQueue`, `VectorStore`, `Embedder`, `IngestionWorker`.
- `src/knowledge_assistant/tracing.py` — `Tracer`, `Span`, `inject`/`extract` across the queue.
- `src/knowledge_assistant/adapters.py` — `RedisJobQueue`, `PgVectorStore` and `OllamaEmbedder` (`nomic-embed-text`) stubs for the
  `integration` tests.
- `src/knowledge_assistant/api.py` — `Deps`, request models, `create_app` with `/ask`, `/documents`, `/jobs/{id}`.
- `tests/fakes.py` — working test infrastructure: `ScriptedLlm`, `InMemoryQuotaStore`, `InMemoryQueue`,
  `InMemoryVectorStore` (tenant-filtered cosine search), `HashEmbedder` (offline embedder), `FakeClock`, `CollectingSink`, `DictDirectory`, plans.
- `tests/conftest.py` — fixtures built on those fakes (tenants `acme` and `tiny`, API keys `key-acme` and `key-tiny`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_integration.py` carries the
  `integration` marker (real Redis and PostgreSQL via Docker, and a local Ollama); it and the `live`
  marker are deselected by
  default through `addopts`; run them with `uv run pytest -m integration`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
