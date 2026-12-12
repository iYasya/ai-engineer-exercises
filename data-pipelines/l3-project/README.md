# data-pipelines, level 3 — Knowledge-Base Ingestion Pipeline

The level 3 project of the `data-pipelines` skill in the tracker.

## Project

A pipeline that fills the knowledge base of an LLM assistant from three sources: the sql-postgres `documents` table in PostgreSQL, the issues of `fastapi/fastapi` from the GitHub REST API (as in Task 1; CI uses recorded fixtures) and the FastAPI docs Markdown pages in a MinIO bucket: (1) incremental loading: a rerun with no source changes loads 0 rows for each source, proven by a test; (2) data is partitioned by day, and a backfill of any date range gives the same row counts and content hashes as the incremental load and as a repeat of the same backfill; (3) orchestration in Dagster or Airflow with retries and a MinIO sensor with a cursor (after a restart no file is skipped or processed twice), where a failure of one source does not block downstream processing of the others; (4) everything runs locally with docker compose (orchestrator, PostgreSQL, MinIO), and CI runs the pipeline twice on a fixture dataset.

**Stack:** Python with `pydantic`; real backends via `psycopg`, `httpx2`, `boto3` (extra `backends`);
Dagster or Airflow 3 (extra `orchestrator`, Dagster by default); PostgreSQL and MinIO in docker compose.
dlt and DuckDB/Parquet from the skill's tasks are optional here. No LLM is called.

## Scaffold

- `src/kb_pipeline/models.py` — `Record` (rejects naive `updated_at`, normalises it to UTC), `LoadStats`,
  `SourceRun`, `RunStatus`.
- `src/kb_pipeline/hashing.py` — `content_hash`, `partition_fingerprint`, `snapshot`.
- `src/kb_pipeline/sources.py` — `Source` protocol, `SourceError`; `FakeSource` is working test
  infrastructure (mutable records, `delete`, `fail_next(n)`, call counter; `upsert` needs your
  `content_hash`); `DocumentsTableSource` (source
  `documents`), `GithubIssuesSource` (`issues`), `DocsFilesSource` (`docs_files`, the MinIO bucket) are stubs.
- `src/kb_pipeline/warehouse.py` — `Warehouse` and `WatermarkStore` protocols, `InMemoryWarehouse` and
  `InMemoryWatermarks` (implement these first), `PostgresWarehouse`.
- `src/kb_pipeline/incremental.py` — `load_incremental`.
- `src/kb_pipeline/backfill.py` — `day_bounds`, `days_in_range`, `backfill`.
- `src/kb_pipeline/orchestration.py` — `RetryPolicy`, `run_with_retries`, `process_downstream`,
  `run_pipeline` (orchestrator-independent logic, so it is testable without Dagster).
- `src/kb_pipeline/dagster_defs.py` — `build_definitions` stub and a TODO outline of the assets,
  partitions, retries and sensor.
- `docker-compose.yml`, `Dockerfile`, `db/schema.sql` — TODO skeletons of the local stack.
- `ci/pipeline.yml` — a TODO CI skeleton. GitHub only runs workflows from the repo root
  `.github/workflows`, so copy it there and set `working-directory: data-pipelines/l3-project`.
- `tests/conftest.py` — `at`, `documents`, `issues`, `docs_files` (fake sources), `warehouse`, `watermarks`.
- `tests/fixtures/` — to be created by you for the integration tests and CI: a few `documents` rows,
  recorded GitHub issues pages (with the `Link` pagination header) and 3–5 FastAPI docs Markdown pages.
  The default unit run needs only the recorded issues pages (for the `Link`-pagination test) and never calls the GitHub API.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_sources.py` holds
  the offline `Link`-pagination test of the GitHub source and runs by default; `test_integration.py`
  is marked `integration` (it holds the MinIO sensor test too) and is deselected by default (needs
  `docker compose up -d --wait`); run it with `uv run pytest -m integration`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
