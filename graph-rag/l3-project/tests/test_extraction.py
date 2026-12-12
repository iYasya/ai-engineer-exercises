"""Test plan: Extraction. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_chunking_is_stable_and_ids_are_deterministic() -> None:
    pytest.skip(TODO)


def test_empty_document_gives_no_chunks() -> None:
    pytest.skip(TODO)


def test_types_outside_the_schema_are_dropped() -> None:
    pytest.skip(TODO)


def test_relation_with_unknown_endpoint_is_dropped() -> None:
    pytest.skip(TODO)


def test_chunk_without_entities_gives_empty_result() -> None:
    pytest.skip(TODO)


def test_one_failing_chunk_does_not_lose_the_others() -> None:
    pytest.skip(TODO)
