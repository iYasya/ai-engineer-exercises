# api-design, level 3 — AI Document Service with three contracts

The level 3 project of the `api-design` skill in the tracker.

## Project

An AI Document Service with three contracts. A public REST API v1 designed from an OpenAPI schema:
cursor pagination, `Idempotency-Key` for expensive LLM operations, 202 Accepted with a job resource
and signed webhooks, RFC 9457 errors, ETags with optimistic concurrency and a deprecation policy. An
internal gRPC inference service with streaming responses, deadlines and cancellation, and `buf
breaking` in CI blocks incompatible `.proto` changes. A GraphQL BFF for the frontend with
DataLoader, complexity limits and a subscription for the answer stream. Contract tests check the
REST API against its OpenAPI schema (Schemathesis), and the README explains why each contract got
its style.

**Stack:** FastAPI, grpcio (`grpc.aio`) + buf, Strawberry GraphQL, Schemathesis, anthropic SDK
(`claude-opus-5-5`, behind a port; tests use a fake).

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
  `problems.py`, `webhooks.py` (signing, delivery, `WebhookTarget` passed to `create_app`).
- `src/doc_service/grpc_api/` — `service.py` (handler, status mapping, interceptor, `serve`) and
  `client.py`. The handler works on plain Python types so it is testable without generated code.
- `src/doc_service/graphql_bff/schema.py` — Strawberry types, `Context` with a DataLoader, union
  mutation result, subscription, query limits and `build_schema(production=...)`.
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

The README section explaining why each contract got its style (REST public, gRPC internal
streaming, GraphQL for the frontend) and the compatible / breaking change rules.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
(cd proto && buf lint && buf breaking --against '../../../.git#branch=main,subdir=api-design/l3-project/proto')
```
