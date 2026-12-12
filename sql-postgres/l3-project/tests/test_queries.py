"""Test plan for JSONB search and the report queries."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_metadata_contains_matches_nested_fragment() -> None:
    pytest.skip(TODO)


def test_metadata_contains_does_not_match_other_value_or_key() -> None:
    pytest.skip(TODO)


def test_metadata_empty_fragment_matches_all_owner_documents() -> None:
    pytest.skip(TODO)


def test_metadata_search_never_returns_other_users_documents() -> None:
    pytest.skip(TODO)


def test_latest_document_per_user_returns_one_row_per_user() -> None:
    pytest.skip(TODO)


def test_latest_document_per_user_breaks_created_at_ties_by_id() -> None:
    pytest.skip(TODO)


def test_latest_document_per_user_skips_users_without_documents() -> None:
    pytest.skip(TODO)


def test_document_counts_includes_users_with_zero_documents() -> None:
    pytest.skip(TODO)


def test_document_counts_having_filters_small_users() -> None:
    pytest.skip(TODO)


def test_document_counts_ordered_by_count_then_email() -> None:
    pytest.skip(TODO)
