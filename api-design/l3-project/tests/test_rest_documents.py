"""Test plan: documents resource, pagination, errors, ETag (use `client`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_create_returns_201_with_location_and_etag() -> None:
    pytest.skip(TODO)


def test_unknown_document_is_404_problem_json_with_request_id() -> None:
    pytest.skip(TODO)


def test_invalid_body_is_422_problem_json_without_internals() -> None:
    pytest.skip(TODO)


def test_delete_returns_204_then_404() -> None:
    pytest.skip(TODO)


def test_cursor_pages_cover_every_document_once() -> None:
    pytest.skip(TODO)


def test_next_cursor_is_opaque_and_a_tampered_cursor_is_422() -> None:
    pytest.skip(TODO)


def test_filter_and_sort_are_stable_across_pages() -> None:
    pytest.skip(TODO)


def test_cursor_survives_inserts_while_paging_but_offset_does_not() -> None:
    """Insert rows between two pages: keyset has no duplicates or gaps, `offset_paginate` does."""
    pytest.skip(TODO)


def test_get_with_matching_if_none_match_is_304() -> None:
    pytest.skip(TODO)


def test_patch_with_stale_if_match_is_412_and_does_not_overwrite() -> None:
    pytest.skip(TODO)


def test_patch_without_if_match_is_428() -> None:
    pytest.skip(TODO)


def test_classification_endpoint_returns_a_label_and_404_for_unknown() -> None:
    pytest.skip(TODO)
