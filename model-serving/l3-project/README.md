# model-serving, level 3 — Self-hosted LLM endpoint

The level 3 project of the `model-serving` skill in the tracker.

## Project

A self-hosted endpoint for `Qwen/Qwen2.5-1.5B-Instruct` (or another model of up to 8B that fits the
GPU) on a rented L4 or RTX 4090: (1) docker compose with a pinned vLLM image version, a weight-cache
volume and a healthcheck on `/health` starts with one command; (2) the API is protected by a key and
exposed through an nginx reverse proxy with timeouts and buffering off for streaming, and the Task 1
client script moves to it by changing only `base_url`, the key and the model name; (3) a Prometheus
and Grafana dashboard shows `vllm:num_requests_running`, `vllm:num_requests_waiting`,
`vllm:kv_cache_usage_perc` and p95 TTFT from `vllm:time_to_first_token_seconds`; (4) a load-test
report on 200 ShareGPT prompts with a table `concurrency, requests, p50 TTFT, p95 TTFT, error rate`
for concurrency 1, 2, 4 … 128 and the maximum concurrency at which p95 TTFT ≤ 1 s with < 1% errors.
(Rented GPU, ~$5–10 in total.)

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

Deliverables outside the scaffold: the load-test report from a real run of `llm-loadtest` (200 ShareGPT
prompts, the table `concurrency, requests, p50 TTFT, p95 TTFT, error rate` and the max concurrency at
the SLO, with the numbers behind it). The defaults for `find_max_concurrency` (`DEFAULT_SLO`, `DEFAULT_CANDIDATES` in
`loadtest.py`) are the SLO p95 TTFT ≤ 1 s with < 1% errors and the doubling concurrency steps 1, 2, 4 … 128. The `/metrics` scraper loop for the load test is yours to write; tests never call a real server.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
