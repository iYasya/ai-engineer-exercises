"""Dagster (or Airflow 3) wiring. Needs the `orchestrator` extra; not imported by the unit tests.

TODO (see the README for the layout):
- one asset per source (`documents`, `issues`, `docs_files`) with a `DailyPartitionsDefinition`,
  calling `load_incremental` for the latest partition and `backfill` for a requested range;
- a downstream asset per source that depends on its loader and calls `process_downstream`,
  so a failed loader only blocks its own downstream asset;
- `RetryPolicy` on the assets (Dagster `retry_policy=`) built from `orchestration.RetryPolicy`;
- a sensor on the MinIO bucket whose cursor is the last processed `LastModified`;
- `Definitions(assets=[...], sensors=[...])` exposed as `defs` for `dagster dev`.
Airflow alternative: DAG with `@task` per source and `Asset("kb_documents")` as the outlet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from dagster import Definitions


def build_definitions() -> Definitions:
    """Build the `Definitions` above (import `dagster` inside this function, it is an extra).

    Three loader assets with a `DailyPartitionsDefinition` and a Dagster `RetryPolicy`, one
    downstream asset per loader, and the MinIO sensor. Expose `defs = build_definitions()` at
    module level once it is implemented, for `dagster dev -m kb_pipeline.dagster_defs`.
    """
    raise NotImplementedError
