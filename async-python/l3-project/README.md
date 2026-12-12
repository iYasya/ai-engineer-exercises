# async-python, level 3 — Async HTTP client

The level 3 project of the `async-python` skill in the tracker.

## Project

An async HTTP client on `httpx2` and `asyncio`: (1) it takes a list of URLs and runs the requests in parallel with a concurrency limit; (2) every attempt has a timeout, and timeouts, 5xx and transport errors are retried with exponential backoff and jitter (4xx is not retried); (3) one failing URL does not fail the batch, and the client returns one result per URL in input order; (4) it collects timing stats (p50/p95, success and failure counts, retries); (5) at least 15 `pytest` unit tests never touch the network (`httpx2.MockTransport`), and a demo script runs 50 URLs against the local go-httpbin from Task 1 (`/delay/1`, `/delay/5`, `/status/503`) and prints the stats; (6) the code passes `ruff` and `mypy --strict` and is published on GitHub.

**Stack:** `httpx2` (`import httpx2`), `asyncio`, `pytest`.

## Scaffold

- `src/async_http_client/models.py` — public types (config, per-URL result, stats). Adjust them if your design needs it.
- `src/async_http_client/client.py` — `fetch_all` and `summarize` with their contract in docstrings; they raise `NotImplementedError`.
- `scripts/demo.py` — a stub of the demo for (5): 50 URLs against the local go-httpbin from Task 1, prints the stats.
- `tests/conftest.py` — the `mock_client(handler)` fixture for network-free tests.
- `tests/test_client.py` — a test plan: every test is skipped until you write it.

Deliverable outside the scaffold (6): the repository is published on GitHub.

Done when no test is skipped, there are at least 15 of them, the demo prints the stats for 50 URLs, the code is
on GitHub and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
uv run python scripts/demo.py   # needs go-httpbin from Task 1 running
```
