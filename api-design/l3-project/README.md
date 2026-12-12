# api-design, level 3 — AI Document Service with three contracts

The level 3 project of the `api-design` skill in the tracker.

## Project

An AI Document Service with three contracts over one in-memory store and an LLM port (the `anthropic` SDK; a fake LLM in tests): (1) a public REST API v1 written first as `openapi.yaml`: cursor pagination, `Idempotency-Key` on `POST /generations` (a retry makes no new LLM call), 202 Accepted with a `/jobs/{id}` resource, RFC 9457 errors and ETags with `If-Match` (412 on a stale version); (2) Schemathesis contract tests against the app pass with no failures; (3) an internal gRPC inference service with a unary `GetDocument` and a server-streaming `Summarize`, deadlines and cancellation that stop the LLM stream, domain errors mapped to status codes, and `buf breaking` in CI that fails on an incompatible `.proto` change; (4) a GraphQL BFF (Strawberry) for the frontend with a DataLoader (one store call per nesting level for 30 documents), depth and complexity limits, and a subscription that streams the answer; (5) a README table `style | p50_ms | p95_ms | request_bytes | response_bytes` for 1000 classification requests through each contract (as in Task 17) and 3–5 lines on why each contract got its style. (Paid API, ~$1; tests use the fake LLM.)

**Stack:** FastAPI, grpcio (`grpc.aio`) + buf, Strawberry GraphQL, Schemathesis, anthropic SDK behind a
port (`claude-opus-5-5` for answers, `claude-haiku-5-5` for the 1000 classification calls; ids in
`llm.py`; tests use a fake), `httpx2` for the test client.

## Scaffold

- `openapi.yaml` — REST v1 skeleton with TODOs; the source of truth you write first.
- `proto/docservice/inference/v1/inference.proto`, `proto/buf.yaml`, `proto/buf.gen.yaml` — the
  `DocumentService` skeleton (unary `GetDocument`, streaming `Summarize`), lint and breaking config.
- `ci/ci.yml` — CI skeleton with `buf lint` and a `buf breaking` TODO. GitHub only runs root
  `.github/workflows`, so copy it there (adjust `working-directory`) to wire it.
- `src/doc_service/models.py` — domain dataclasses and domain errors.
- `src/doc_service/store.py` — `Store` protocol and a working `InMemoryStore` (counts
  `chunks_for` / `conversations_for` calls, so tests can show N+1).
- `src/doc_service/llm.py` — `LlmClient` protocol, a working `FakeLlm` (call counter, records
  cancellation) and an `AnthropicLlm` stub.
- `src/doc_service/rest/` — `app.py` (routes and schemas), `pagination.py`, `idempotency.py`,
  `problems.py`. The classification route is the REST side of criterion (5).
- `src/doc_service/grpc_api/` — `service.py` (handler, status mapping, interceptor, `serve`) and
  `client.py`. The handler works on plain Python types so it is testable without generated code.
- `src/doc_service/graphql_bff/schema.py` — Strawberry types, `Context` with a DataLoader, a classify
  mutation, a subscription, query limits and `build_schema()`.
- `benchmarks/compare_styles.py` — stub that runs the classification through each contract and
  prints the README table (criterion 5); `tests/test_benchmark.py` plans its checks. By default
  it runs with `FakeLlm`, so the table measures framework overhead only; switch to `AnthropicLlm`
  (see the module docstring) to include model latency.
- `tests/conftest.py` — seeded `InMemoryStore` (30 documents), `FakeLlm`, ASGI `client`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

## Generated gRPC code

Generated code is not committed (`gen/` is gitignored). Generate it with either:

```bash
mkdir -p gen && uv run python -m grpc_tools.protoc -I proto --python_out=gen --grpc_python_out=gen \
  proto/docservice/inference/v1/inference.proto
# or, with buf installed: (cd proto && buf generate)
```

## Markers

`live` (needs a running server) is deselected by default via `addopts`; run it with
`uv run pytest -m live`.

## Deliverables outside the scaffold

The README table `style | p50_ms | p95_ms | request_bytes | response_bytes` (printed by
`benchmarks/compare_styles.py`) and the 3–5 lines on why each contract got its style (REST public,
gRPC internal streaming, GraphQL for the frontend).

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
(cd proto && buf lint && buf breaking --against '../../../.git#branch=main,subdir=api-design/l3-project/proto')
```
