"""Incremental load: read only what changed since the watermark, merge, then advance."""

from __future__ import annotations

from kb_pipeline.models import LoadStats
from kb_pipeline.sources import Source
from kb_pipeline.warehouse import Warehouse, WatermarkStore


def load_incremental(source: Source, warehouse: Warehouse, watermarks: WatermarkStore) -> LoadStats:
    """One incremental run for one source.

    1. `since = watermarks.get(source.name)`; fetch records newer than it.
    2. Skip records whose `content_hash` and `day` already match the warehouse
       (`Warehouse.get_versions`; counted as `unchanged`); merge the rest (`inserted` / `updated`).
       Same content with a newer `updated_at` on another day is an update (the row moves partition),
       otherwise incremental and backfill results would disagree.
    3. Advance the watermark to the max `updated_at` fetched, only after the merge succeeded.

    A rerun with no source changes returns `loaded == 0` and fetches nothing new. If `fetch` or
    `merge` raises, the watermark must not move, so the next run retries the same window and no
    record is lost. Two records sharing the boundary timestamp must both be loaded exactly once.
    Errors propagate to the caller (the orchestrator decides about retries).
    """
    raise NotImplementedError
