# kubernetes, level 3 — LLM service and gateway on Kubernetes

The level 3 project of the `kubernetes` skill in the tracker.

## Project

Deploying an LLM service and gateway to Kubernetes: (1) a Helm chart deploys the app with a
ConfigMap, a Secret from an external store (not git), probes and requests/limits; (2) an HPA on
in-flight requests scales from 2 to N replicas under a load test and back without errors; (3) a
rolling update under load with long streams finishes with zero broken streams, confirmed by
measurement; (4) manifests for a GPU node pool with a taint, a toleration and the device plugin for
a self-hosted model, with a README explaining pod scheduling.

**Stack:** Kubernetes (kind), Helm, External Secrets Operator, Prometheus Adapter or KEDA, FastAPI
+ SSE, `prometheus-client`, `anthropic` (default model `claude-opus-5-5`), uv.

## Scaffold

The Python part is the thing being deployed plus the measurement tool; the rest is manifests.

- `src/llm_gateway/settings.py` — `Settings` (env only, `SecretStr` key), `get_settings`.
- `src/llm_gateway/models.py` — `ChatRequest`, `ProbeStatus`, `StreamResult`.
- `src/llm_gateway/llm.py` — `TokenStreamer` protocol, `AnthropicStreamer` stub, `ProviderUnavailable`.
- `src/llm_gateway/lifecycle.py` — `StreamTracker`: in-flight count, drain, wait for drained.
- `src/llm_gateway/app.py` — `create_app`: `/startupz`, `/readyz`, `/livez`, SSE `/v1/chat/stream`, `/metrics`.
- `src/llm_gateway/server.py` — `shutdown_sequence` and `main` (SIGTERM handling).
- `src/llm_gateway/rollout_probe.py` — long-stream load probe and `summarize` for criteria 2 and 3.
- `Dockerfile`, `.dockerignore` — skeleton with TODO comments.
- `chart/` — Helm chart skeleton (`Chart.yaml`, values for default/dev/prod, templates for
  Deployment, Service, ConfigMap, ExternalSecret, HPA, PDB), all bodies are TODO comments.
- `gpu/` — device plugin, node pool, model server manifests (TODO skeletons) and `README.md` where
  you explain pod scheduling.
- `kind/kind-config.yaml` — kind cluster skeleton (create the cluster yourself).
- `ci/ci.yml` — CI skeleton (Python checks, `helm lint`, `helm template`). GitHub only runs
  `.github/workflows/` at a repository root, so when this project becomes its own repo, copy it to
  `.github/workflows/ci.yml`.
- `tests/conftest.py` — `FakeStreamer` (counts calls), `settings` and `registry` fixtures (working test
  infrastructure);
  `tests/manifests.py` — YAML loading helpers (working).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
  `test_manifests.py` helm tests need the `helm` binary (marker `helm`); `test_cluster.py` needs a
  kind cluster and kubectl (marker `cluster`). Both are deselected by default
  (`addopts = "-m 'not helm and not cluster'"`); run them with `uv run pytest -m helm` or
  `uv run pytest -m cluster`.

Deliverables outside the scaffold: the load-test results (scale-up/down timeline, zero broken
streams) and the written scheduling explanation in `gpu/README.md`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run pytest -m helm      # with helm installed
uv run pytest -m cluster   # with a kind cluster up
uv run ruff format . && uv run ruff check .
uv run mypy
```
