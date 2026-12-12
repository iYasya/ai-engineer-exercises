"""Test plan: criterion 4, new index and atomic alias switch under load."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_switch_alias_uses_a_single_update_call() -> None:
    pytest.skip(TODO)


def test_switch_alias_returns_old_index_and_alias_points_to_new() -> None:
    pytest.skip(TODO)


def test_switch_alias_raises_when_alias_missing() -> None:
    pytest.skip(TODO)


def test_rollout_copies_all_documents_before_switching() -> None:
    pytest.skip(TODO)


def test_rollout_failure_leaves_alias_on_old_index() -> None:
    """Use `engine.fail_next(1, only="reindex")` to break the copy."""
    pytest.skip(TODO)


def test_load_test_counts_failures() -> None:
    pytest.skip(TODO)


def test_load_test_counts_empty_responses_as_failures() -> None:
    """A search that returns an empty list is counted in `LoadResult.empty`."""
    pytest.skip(TODO)


def test_load_test_polls_about_every_50_ms() -> None:
    pytest.skip(TODO)


def test_no_request_fails_during_switch_under_load() -> None:
    """FakeSearchEngine alias switch while LoadTest runs: 0 errors and 0 empty responses."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_no_request_fails_during_real_switch_under_load() -> None:
    """integration"""
    pytest.skip(TODO)
