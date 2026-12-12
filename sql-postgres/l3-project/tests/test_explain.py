"""Test plan: key queries use their indexes according to `EXPLAIN`.

Seed enough rows (thousands here; `scripts/seed.py` seeds the 1,000,000 of the README table) and
run `ANALYZE documents`; for tiny tables the planner rightly prefers a sequential scan. Run
`EXPLAIN (FORMAT JSON)` on the statement from `queries.py` and walk the plan for node types.
`SET enable_seqscan = off` is a last resort, not a proof.
"""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_owner_documents_page_uses_composite_index_without_sort_node() -> None:
    pytest.skip(TODO)


def test_owner_documents_page_is_faster_with_index_than_without() -> None:
    """EXPLAIN ANALYZE before and after the composite index: Seq Scan becomes Index Scan."""
    pytest.skip(TODO)


def test_metadata_contains_uses_gin_index_bitmap_scan() -> None:
    pytest.skip(TODO)


def test_metadata_search_without_gin_index_falls_back_to_seq_scan() -> None:
    pytest.skip(TODO)


def test_latest_document_per_user_plan_uses_composite_index() -> None:
    pytest.skip(TODO)
