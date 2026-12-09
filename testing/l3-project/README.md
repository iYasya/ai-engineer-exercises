# testing, level 3 — Test suite for the Document Management API

The level 3 project of the `testing` skill in the tracker. The code under test is
[`backend-api/l3-project`](../../backend-api/l3-project), installed here as an editable path dependency.

## Project

A test suite for your API or async client: at least 25 tests, unit tests with external services mocked
and integration tests on a real PostgreSQL in a container, the suite passes without internet access,
and branch coverage is at least 80%.

**Stack:** pytest, pytest-asyncio, `unittest.mock` (`create_autospec`, `AsyncMock`), testcontainers,
pytest-socket, pytest-cov.

## Scaffold

- `pyproject.toml` — `document-api` from `../../backend-api/l3-project`; `--disable-socket` for every test;
  coverage of `document_api` with branches and `fail_under = 80`.
- `tests/conftest.py` — `settings` with a `tmp_path` storage dir.
- `tests/unit/conftest.py` — autospecced `UserRepository`, `DocumentRepository` and storage.
- `tests/integration/conftest.py` — a PostgreSQL container per session, a rolled-back transaction per test,
  `app` with `dependency_overrides` and `client`; marks the folder `integration` and allows localhost sockets only.
- `tests/unit/test_*.py`, `tests/integration/test_*.py` — a test plan: every test is skipped until you write it.

Done when no test is skipped, there are at least 25 of them, `uv run pytest --cov` passes with Wi-Fi off
(Docker running, image pulled), and the lint checks pass.

```bash
uv sync
uv run pytest -m "not integration"   # unit only, no Docker
uv run pytest --cov                  # everything + branch coverage ≥ 80%
uv run ruff format . && uv run ruff check .
uv run mypy
```
