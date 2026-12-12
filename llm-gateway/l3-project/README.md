# llm-gateway, level 3 — Internal multi-team LLM gateway

The level 3 project of the `llm-gateway` skill in the tracker.

## Project

An internal LLM gateway for several teams: (1) one OpenAI-compatible endpoint, provider keys live only
in the gateway, and applications use virtual keys; (2) team budgets and RPM/TPM limits hold consistently
across 2+ replicas, confirmed by tests; (3) routing with fallback and cooldown between two deployments is
shown by a fault-injection test; (4) there is a usage and cost report per key, an audit log and a
documented p95 gateway overhead.

**Stack:** FastAPI, pydantic, `httpx` (upstream calls), `redis` (asyncio client plus a Lua script),
PostgreSQL via `psycopg` (async) behind Protocols; the `openai` SDK (dev only) as the compatibility
client. Tests use in-memory stores and a fault-injecting upstream; Redis and PostgreSQL only behind
the `integration` marker.

**Outside the scaffold:** the documented p95 overhead and the load-test results (k6 or Locust) are
documents you write; `LiteLLM Proxy` from the skill tasks is the off-the-shelf comparison, not code here.

## Scaffold

The focus is what the platform layer adds: virtual keys, limits that are global across replicas, deployment
routing with cooldown, access policy and audit. Provider retries, backoff and timeouts are the
`llm-reliability` gateway's job, and multi-tenant quota/route policy inside one app is the
`ai-system-design` skeleton's; neither is repeated here.

- `src/team_gateway/models.py` — OpenAI-shaped request, response and chunk types.
- `src/team_gateway/keys.py` — `VirtualKey`, `KeyLimits`, `KeyStore` protocol, `PostgresKeyStore`, `KeyService`
  (issue, authenticate).
- `src/team_gateway/limits.py` — `BucketStore` protocol, `InMemoryBucketStore`, `RedisBucketStore` and `TAKE_LUA`,
  `RateLimiter` (reserve / settle, overrun via `charge`), `SpendStore`, `InMemorySpendStore`, `RedisSpendStore`, `TeamBudget`,
  `BudgetLedger` (key and team budgets), `RateLimited`, `BudgetExceeded`.
- `src/team_gateway/pricing.py` — token estimate and cost.
- `src/team_gateway/routing.py` — `Deployment`, `RoutingSettings`, `Router` with strategies and cooldown.
- `src/team_gateway/upstream.py` — `Upstream` protocol, `UpstreamError`, `HttpUpstream` (httpx client + provider
  keys from the environment by `api_key_ref`).
- `src/team_gateway/policy.py` — `check_model_access`, `ModelNotAllowed`.
- `src/team_gateway/audit.py` — `AuditRecord`, `AuditSink`, `PostgresAuditSink`, `usage_report`, `overhead_percentile`.
- `src/team_gateway/gateway.py` — `Gateway.complete` / `stream`: the pipeline and its ordering.
- `src/team_gateway/app.py` — `create_app` and the error mapping, `build_app_from_env` (replica wiring); `overhead.py` — `measure_overhead`.
- `deploy/docker-compose.yml`, `Dockerfile` — skeletons for two replicas with Redis and PostgreSQL.
- `tests/fakes.py` — working test infrastructure: `FakeClock`, `FixedRandom`, `DictKeyStore`, `ListAuditSink`,
  `FaultyUpstream` (per-deployment outages, a scripted `UpstreamError` per deployment, latency, a stream that breaks).
- `tests/conftest.py` — fixtures built on those fakes. Replicas in a test share one `BucketStore` and one `SpendStore`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_integration.py` carries the
  `integration` marker (real Redis and PostgreSQL via Docker) and `test_live.py` the `live` marker; both are
  deselected by default through `addopts`; run them with `uv run pytest -m integration`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
`InMemoryBucketStore` and `InMemorySpendStore` are yours to write too: they are the references the Redis
versions must match.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
