# testing, level 3 — Test suite for the Document Management API

The level 3 project of the `testing` skill in the tracker.

**Requires the `backend-api` skill.** The code under test is
[`backend-api/l3-project`](../../backend-api/l3-project), installed here as an editable path dependency.
In the backend-api scaffold the stubs raise `NotImplementedError`, so finish that project first: without a
working backend-api there is nothing to test, and the integration tests cannot pass.

## Project

A test suite for the Document Management API from the backend-api level 3 project (the scaffold installs it as a path dependency): (1) at least 25 tests; (2) unit tests for services and security with autospecced repositories and storage (`create_autospec`, `AsyncMock`); (3) integration tests on a real PostgreSQL in a Testcontainers container with a rollback after each test; (4) the suite passes with networking disabled (`pytest-socket`, localhost only for the integration tests); (5) branch coverage of `document_api` is at least 80% (`fail_under = 80`).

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
