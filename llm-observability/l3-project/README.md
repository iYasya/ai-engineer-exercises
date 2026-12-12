# llm-observability, level 3 — Observability stack for an LLM service

The level 3 project of the `llm-observability` skill in the tracker.

## Project

An observability stack for the FastAPI LLM service from Tasks 1–3 with `/chat`, `/chat/stream` and background jobs through `/jobs`: (1) docker compose with the app, an OTel Collector, a trace backend (Jaeger, Tempo or Langfuse), Prometheus and Grafana starts with one command; (2) every LLM call is a span following the GenAI semantic conventions, linked to the HTTP request and the background job in one trace; (3) a Grafana dashboard with p50/p95 latency, TTFT, input and output tokens and cost per feature and model, and error rate per provider, with no `user_id` label; (4) tail sampling keeps every error trace and every trace longer than 10 s plus 5% of the rest, emails and phone numbers in prompt content are masked before they reach the backend, and Prometheus alerts fire when the error rate exceeds 5% over 5 minutes or the hourly cost exceeds a set limit (for example, $1). (Paid API, < $0.1.)

**Stack:** OpenTelemetry Python SDK, FastAPI, OTel Collector (contrib), Jaeger, Prometheus, Grafana,
docker compose, pydantic. LLM calls go through `anthropic` (default model `claude-opus-5-5`) behind an
`LlmClient` protocol.

## Scaffold

- `src/llm_obs/models.py` — `LlmRequest`, `LlmResponse`, `StreamChunk`, `Usage`, `LlmError`.
- `src/llm_obs/llm.py` — the `LlmClient` protocol, `AnthropicLlm` (the real adapter, stub) and `FakeLlm`
  (working fake: echo, fixed usage, optional failure).
- `src/llm_obs/config.py` — `Settings`, `PriceConfig` (`from_yaml`, `cost_usd`).
- `src/llm_obs/telemetry.py` — `setup_telemetry`: providers, OTLP exporters.
- `src/llm_obs/genai.py` — `traced_complete`, `traced_stream`: the GenAI span.
- `src/llm_obs/propagation.py` — `Job`, `InMemoryQueue` (working), `enqueue`, `run_worker_once`.
- `src/llm_obs/metrics.py` — `LlmMetrics`: duration, TTFT, token and cost instruments.
- `src/llm_obs/logs.py` — `JsonTraceFormatter`.
- `src/llm_obs/redaction.py` — `redact`, the reference for the Collector masking.
- `src/llm_obs/app.py` — `create_app`: `/chat`, `/chat/stream`, `/jobs`, `/healthz`; `build_app_from_env`:
  the compose wiring (OTLP exporters, `AnthropicLlm`, a worker loop in the lifespan).
- `src/llm_obs/infra_checks.py` — validators for the Collector config, alert rules and dashboard.
- `infra/` — skeletons with TODO comments: `docker-compose.yml`, `Dockerfile`, `otel-collector.yaml`,
  `prometheus.yml`, `alerts.yml`, `prices.yaml` (placeholder prices), Grafana provisioning and `dashboards/llm.json`.
- `tests/conftest.py` — in-memory span exporter (`SpanRecorder`), `InMemoryMetricReader`, `FakeLlm`,
  `InMemoryQueue`, settings and price fixtures (test infrastructure, already working).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Not scaffolded: the thresholds are fixed by the project (error rate above 5% over 5 minutes, traces
longer than 10 s, 5% of the rest); only the hourly cost limit is yours to choose (the project suggests
$1). The dashboard queries, and a short note on why `user_id` is a span attribute and not a metric
label, are yours to write. `check_collector_config` checks the 10 s latency policy and the 5%
probabilistic policy; the alert test checks the 0.05 error ratio.

Tests marked `integration` need Docker (`docker compose up`) and are deselected by default
(`addopts = -m 'not integration'`); run them with `uv run pytest -m integration`. Nothing in the
default run touches the network or a real LLM.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run ruff format --check . && uv run ruff check .
uv run mypy
docker compose -f infra/docker-compose.yml up -d   # the one-command start, by hand
```
