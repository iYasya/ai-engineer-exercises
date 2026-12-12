# data-quality, level 3 — Knowledge-base quality layer

The level 3 project of the `data-quality` skill in the tracker.

## Project

A quality layer for the knowledge-base pipeline from the data-pipelines project (its sources, the `raw_documents → parsed_text → chunks` assets of data-pipelines Task 3 and an embeddings table as the index, as in data-pipelines Task 5): (1) every boundary (raw data, parsed text, chunks) has versioned checks (schema, uniqueness, freshness, volume, text quality), and a failing blocking check stops publishing to the index; (2) every source has an ODCS data contract in the repository, and CI fails on an incompatible schema change; (3) lineage from the source table to the index is visible in Marquez or a similar UI; (4) rejected records go to a quarantine table with the check name, version and reason, and a daily report shows counts per check.

**Stack:** plain Python checks (Pandera or Great Expectations optional, your choice), pydantic and
PyYAML for ODCS, OpenLineage events to Marquez. No LLM calls. The pipeline is the one from the
data-pipelines project; tests use synthetic rows.

## Scaffold

- `src/kb_quality/models.py` — `Boundary`, `CheckSpec`, `CheckResult`, `QuarantineEntry`, `BoundaryReport`.
- `src/kb_quality/checks.py` — one stub per check kind (schema, unique, freshness, volume, text quality).
- `src/kb_quality/registry.py` — `SuiteRegistry` (versioned suites) and `default_registry`.
- `src/kb_quality/gate.py` — `QualityGate.run_boundary` and `require_publishable`, `PublishBlocked`.
- `src/kb_quality/quarantine.py` — `QuarantineStore` Protocol, `InMemoryQuarantine` (working fake) and
  the `SqliteQuarantine` table stub.
- `src/kb_quality/contracts.py` — ODCS loading, schema and version comparison, `check_repository` and the CLI `main` for CI.
- `src/kb_quality/lineage.py` — `LineageSink` Protocol, `to_openlineage` and the `MarquezLineage` sink
  (stubs), `InMemoryLineage` fake (events work, graph queries are stubs), `StepRun`, `lineage_path`.
- `src/kb_quality/report.py` — `build_daily_report` (per UTC day, every registered check gets a line).
- `contracts/documents.odcs.yaml`, `issues.odcs.yaml`, `docs_files.odcs.yaml` — contract skeletons, one per
  data-pipelines source (`documents`, `issues`, `docs_files`); `ci/contracts.yml` — CI skeleton. GitHub only
  runs workflows from the repository root, so copy it to `.github/workflows/` and set
  `working-directory`. It runs `python -m kb_quality.contracts`, which needs the `__main__` block calling `main`.
- `tests/conftest.py` — fixed clock, `good_rows`, `dirty_rows` (six known defects), fakes.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

The Marquez compose file and the written choice of blocking vs warning
checks are yours and live outside the scaffold. Tests marked `integration` (Marquez) are deselected
by default: `uv run pytest -m integration`.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
