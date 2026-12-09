# llm-reliability, level 3 — LLM gateway

The level 3 project of the `llm-reliability` skill in the tracker.

## Project

An LLM gateway module for a backend: (1) one interface over two providers with streaming and
non-streaming modes; (2) timeouts, retries with backoff and fallback are configured by config;
(3) every call has a trace/log with usage and latency; (4) tests simulate 429, 5xx, timeout and a
broken stream.

**Stack:** `anthropic` and `openai` async SDKs (with their own retries off), pydantic, `asyncio`.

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

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
