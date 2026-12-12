# model-serving, level 3 — Self-hosted LLM endpoint

The level 3 project of the `model-serving` skill in the tracker.

## Project

A self-hosted LLM endpoint for internal services: (1) docker compose with a pinned vLLM version, a
weight-cache volume and a healthcheck starts with one command; (2) the API is protected by a key and
exposed through a reverse proxy with timeouts, and an existing app moves to it by changing only
`base_url` and the model name; (3) a Prometheus and Grafana dashboard shows running/waiting requests,
KV cache usage and TTFT; (4) a load-test report gives the maximum concurrency at which p95 TTFT stays
within a set SLO.

**Stack:** vLLM (OpenAI-compatible server), Docker Compose, nginx, Prometheus, Grafana, the official
`openai` Python client. No torch or other ML package is needed in the Python project; the model runs
only inside the container.

## Scaffold

- `deploy/docker-compose.yml`, `deploy/nginx.conf`, `deploy/prometheus.yml`,
  `deploy/grafana/dashboard.json` — skeletons with TODO comments; you fill them in.
- `src/llm_endpoint/models.py` — `RequestSample`, `StepResult`, `Slo`, `StepSummary`.
- `src/llm_endpoint/config.py` — `EndpointSettings`, `settings_from_env`, `build_client` (criterion 2).
- `src/llm_endpoint/deploy_checks.py` — `check_compose`, `check_proxy_conf`, `check_dashboard`,
  `check_prometheus_config`: static rules over the deploy files (criteria 1–3).
- `src/llm_endpoint/metrics.py` — `parse_engine_snapshot` for vLLM's `/metrics` text.
- `src/llm_endpoint/loadtest.py` — `TokenStreamer` Protocol, `OpenAIStreamer` (real adapter stub), `measure_request`, `run_step`,
  `percentile`, `summarize`, `find_max_concurrency`, `render_report`, `main` (the `llm-loadtest`
  command; criterion 4).
- `src/llm_endpoint/fakes.py` — `FakeClock` and `ScriptedStreamer` (test infrastructure, already working;
  records prompts and peak in-flight streams, can fail or hang after N chunks).
- `tests/conftest.py` — `clock`, `streamer_factory`, `deploy_dir` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `tests/test_stack_integration.py` — marked `integration` (needs Docker and a GPU), deselected by
  default via `addopts`; run it with `uv run pytest -m integration`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Deliverables outside the scaffold: the load-test report from a real run of `llm-loadtest` (max
concurrency at the SLO, with the numbers behind it). The `/metrics` scraper loop for the load test is yours to write; tests never call a real server.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
