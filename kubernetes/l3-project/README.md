# kubernetes, level 3 — FastAPI LLM gateway on a local kind cluster

The level 3 project of the `kubernetes` skill in the tracker.

## Project

Deploying the FastAPI LLM gateway from task 1 (SSE streaming) to a local kind cluster: (1) a Helm chart with `values-dev.yaml` and `values-prod.yaml` deploys the gateway with a ConfigMap, the provider key from Vault through External Secrets Operator (no Secret in git or in the rendered chart), startup/readiness/liveness probes and requests/limits; (2) an HPA or KEDA scaler on the in-flight-requests metric scales from 2 to at least 4 replicas under k6 (50 VUs, 5 min) and back to 2 afterwards with 0 failed requests, recorded as a table: minute | replicas | in-flight requests | p95 latency | errors; (3) `kubectl rollout restart` during 20+ concurrent streams of 60 s or longer ends with 0 broken streams, as reported by the rollout probe (started, completed, broken, refused); (4) manifests for a GPU node pool (the NVIDIA device plugin, a taint, a model-server pod with `nvidia.com/gpu: 1`, a toleration and a nodeSelector) and a `gpu/README.md` explaining why the pod lands only on GPU nodes and why in kind it stays Pending with `Insufficient nvidia.com/gpu`. Load tests and rollouts use a fake provider that streams tokens with a delay; only a smoke test calls the real API (Paid API, ~$0.1; no GPU needed).

**Stack:** Kubernetes (kind), Helm, External Secrets Operator, Prometheus Adapter or KEDA, FastAPI
+ SSE, `prometheus-client`, `anthropic` (default model `claude-opus-5-5`; load tests and rollouts use the fake provider), k6, uv.

## Scaffold

The Python part is the thing being deployed plus the measurement tool; the rest is manifests.

- `src/llm_gateway/settings.py` — `Settings` (env only; `LLM_PROVIDER` is `anthropic` or `fake`, and `ANTHROPIC_API_KEY`, a `SecretStr`, is required only for `anthropic`), `get_settings`.
- `src/llm_gateway/models.py` — `ChatRequest`, `ProbeStatus`, `StreamResult`.
- `src/llm_gateway/llm.py` — `TokenStreamer` protocol, `AnthropicStreamer` stub, `ScriptedStreamer` (working: streams tokens with a delay, selected by `LLM_PROVIDER=fake` through `build_streamer`), `ProviderUnavailable`.
- `src/llm_gateway/lifecycle.py` — `StreamTracker`: in-flight count, drain, wait for drained.
- `src/llm_gateway/app.py` — `create_app`: `/startupz`, `/readyz`, `/livez`, SSE `/v1/chat/stream`, `/metrics`.
- `src/llm_gateway/server.py` — `shutdown_sequence` and `main` (SIGTERM handling).
- `src/llm_gateway/rollout_probe.py` — long-stream load probe and `summarize` for criteria 2 and 3.
- `Dockerfile`, `.dockerignore` — skeleton with TODO comments.
- `chart/` — Helm chart skeleton (`Chart.yaml`, values for default/dev/prod, templates for
  Deployment, Service, ConfigMap, ExternalSecret, HPA, PDB), all bodies are TODO comments.
- `gpu/` — device plugin, node pool, model server manifests (TODO skeletons) and `README.md` where
  you explain pod scheduling.
- `load/k6.js` — k6 skeleton for the HPA test (50 VUs, 5 min) with TODO comments.
- `kind/kind-config.yaml` — kind cluster skeleton (create the cluster yourself).
- `ci/ci.yml` — CI skeleton (Python checks, `helm lint`, `helm template`). GitHub only runs
  `.github/workflows/` at a repository root, so when this project becomes its own repo, copy it to
  `.github/workflows/ci.yml`.
- `tests/conftest.py` — `FakeStreamer` (counts calls), `settings` and `registry` fixtures (working test
  infrastructure);
  `tests/manifests.py` — YAML loading helpers (working).
- `tests/test_live.py` — the one paid smoke test of `build_streamer` against the real Anthropic API (marker `live`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
  `test_manifests.py` helm tests need the `helm` binary (marker `helm`); `test_cluster.py` needs a
  kind cluster and kubectl (marker `cluster`); `test_live.py` is the one smoke test against the real
  API (marker `live`, paid). All three are deselected by default
  (`addopts = "-m 'not helm and not cluster and not live'"`); run them with `uv run pytest -m helm`,
  `uv run pytest -m cluster` or `uv run pytest -m live`.

Deliverables outside the scaffold: the scale table from the k6 run (columns `minute | replicas |
in-flight requests | p95 latency | errors`), the rollout probe report (started, completed, broken,
refused) and the written scheduling explanation in `gpu/README.md`. Load tests and rollouts run
with `LLM_PROVIDER=fake`; only a smoke test uses the real API.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run pytest -m helm      # with helm installed
uv run pytest -m cluster   # with a kind cluster up
uv run ruff format --check . && uv run ruff check .
uv run mypy
```
