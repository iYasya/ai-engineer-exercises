# inference-optimization, level 3 — Inference Optimization Report

The level 3 project of the `inference-optimization` skill in the tracker.

## Project

An inference optimization report for `Qwen/Qwen2.5-7B-Instruct` (or the model-serving skill's model)
in vLLM on a rented L4, under a workload with ShareGPT input/output lengths and a shared 2k-token
system prompt on part of the requests: (1) a reproducible, seeded benchmark harness with explicit
SLOs, p95 TTFT ≤ 2 s and p95 ITL ≤ 100 ms; (2) a baseline and at least three optimizations (for
example, prefix caching, quantization, n-gram speculative decoding, `--max-num-seqs`/`--max-num-batched-tokens`),
each changing one setting against the baseline; (3) a table `config, throughput,
goodput, p95 TTFT, p95 ITL, $ per 1M output tokens` at a stated GPU-hour price; (4) the final config
is locked in with a regression benchmark script that exits non-zero when goodput or p95 TTFT/ITL
breach the thresholds. (Rented GPU, ~$5–15 in total.)

**Stack:** `vllm serve` (OpenAI-compatible API) as the system under test, `httpx2` (pydantic's fork of httpx) for the streaming
client, pydantic. vLLM, torch and a GPU are not project dependencies: the server runs separately, and
only tests marked `live` need it.

## Scaffold

- `src/inference_report/models.py` — `LengthDistribution`, `Slo`, `RequestSpec`, `RequestResult`,
  `ServerConfig`, `ConfigReport`, and `PROJECT_SLO` (p95 TTFT 2 s, p95 ITL 100 ms: the project's targets;
  the test fixture uses different numbers). No other default numbers or prices: you fill them from your workload.
- `src/inference_report/workload.py` — `sample_requests`, `arrival_times` (seeded, Poisson).
- `src/inference_report/client.py` — `StreamingClient` Protocol; `FakeEngine`, a deterministic analytic
  engine with virtual time, a FIFO slot limit and optional prefix caching (test infrastructure, already
  working; can inject failed requests); `VllmStreamClient` stub for the live server.
- `src/inference_report/metrics.py` — percentile, TTFT, TPOT, ITL, SLO check, throughput, goodput, cost
  per 1M output tokens.
- `src/inference_report/harness.py` — `run_benchmark`, `summarize`, `ClientFactory`, `run_sweep`
  (baseline + at least three single-flag optimizations).
- `src/inference_report/report.py` — `best_config`, `render_table`.
- `src/inference_report/regression.py` — `Thresholds`, `RegressionSpec`, `load_spec`, `check_regression`,
  `run_regression`, the `inference-regression SPEC_JSON` CLI entry point.
- `tests/conftest.py` — `dist`, `slo`, `engine` and `engine_factory` (a fresh, stateful `FakeEngine`
  per call) fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked `live` need a
  running vLLM server and are deselected by default (`uv run pytest -m live` to run them).

Deliverables outside the scaffold: the written report (config table, curves, conclusions) and the
GPU-hour price and the ShareGPT file used. A CI job for the regression script would live in
`.github/workflows/` at the repository root, since GitHub does not read workflows from this folder.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
