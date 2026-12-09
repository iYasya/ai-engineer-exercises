# async-python, level 3 — Async HTTP client

The level 3 project of the `async-python` skill in the tracker.

## Task

An async HTTP client on `httpx2` and `asyncio`:

- takes a list of URLs and runs the requests in parallel with a concurrency limit;
- has a timeout and retry with exponential backoff and jitter;
- handles per-URL errors without failing the whole batch and returns a result for each;
- collects timing stats: p50/p95, success and failure counts, retries;
- has at least 15 `pytest` unit tests that never touch the network (`httpx2.MockTransport`);
- passes `ruff` and `mypy --strict`.

**Stack:** `httpx2` (`import httpx2`), `asyncio`, `pytest`.

## Scaffold

- `src/async_http_client/models.py` — public types (config, per-URL result, stats). Adjust them if your design needs it.
- `src/async_http_client/client.py` — `fetch_all` and `summarize` with their contract in docstrings; they raise `NotImplementedError`.
- `tests/conftest.py` — the `mock_client(handler)` fixture for network-free tests.
- `tests/test_client.py` — a test plan: every test is skipped until you write it.

Done when no test is skipped, there are at least 15 of them and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
