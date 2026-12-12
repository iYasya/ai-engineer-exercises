# llm-reliability, level 3 — LLM gateway

The level 3 project of the `llm-reliability` skill in the tracker.

## Project

An LLM gateway module for a backend: (1) one interface over two providers (Anthropic and OpenAI, or
Ollama as the second) with streaming and non-streaming modes; (2) connect/read timeouts, retries
with exponential backoff and jitter only for 429, 5xx and timeouts (honouring `retry-after`), and
fallback to the next route are set in config, and a fallback response is flagged; (3) every call
writes one trace with provider, model, prompt version, token usage, latency, attempts, status and
the provider's request id; (4) tests with a fake provider simulate 429, 5xx, a timeout and a stream
that breaks after the first chunk (raised as an error, not silently retried), and a live smoke run
makes one streaming and one non-streaming request on each provider. (Paid API, < $0.1.)

**Stack:** `anthropic` and `openai` async SDKs (with their own retries off), pydantic, `asyncio`.
Model ids live in config (`GatewayConfig.routes`, `DEFAULT_ANTHROPIC_MODEL`); the live smoke run uses
`claude-haiku-5-5` for Anthropic and `GATEWAY_OPENAI_MODEL` (environment variable) for OpenAI.

## Scaffold

- `src/llm_gateway/config.py` — `GatewayConfig`: routes (primary + fallbacks), `Timeouts`, `RetryPolicy`.
- `src/llm_gateway/errors.py` — the error taxonomy the retry and fallback logic works on.
- `src/llm_gateway/models.py` — `ChatRequest`, `ChatResponse`, `StreamChunk`, `TokenUsage`.
- `src/llm_gateway/providers/` — the `Provider` protocol and the Anthropic and OpenAI adapters.
- `src/llm_gateway/tracing.py` — `CallTrace`, `AttemptTrace`, the `Tracer` protocol, `LoggingTracer`.
- `src/llm_gateway/gateway.py` — `Gateway.complete` and `Gateway.stream`.
- `tests/conftest.py` — `FakeProvider` (scripted responses, 429/5xx/timeout errors, `BrokenStream`),
  `ok()`, `RecordingTracer`, `FakeSleep`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `tests/test_live.py` — the live smoke run (`live` marker, deselected by default; run it with
  `uv run pytest -m live` and `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GATEWAY_OPENAI_MODEL` set).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped, `uv run pytest -m live` passes once (one streaming and one non-streaming
request on each provider, a few cents), and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
