"""Test plan: incremental sync, throttling, restart (use `FakeSource`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_initial_sync_follows_all_pages_and_indexes_documents() -> None:
    pytest.skip(TODO)


def test_second_sync_fetches_only_changes() -> None:
    pytest.skip(TODO)


def test_deleted_document_is_removed_from_index() -> None:
    pytest.skip(TODO)


def test_429_waits_retry_after_then_continues() -> None:
    pytest.skip(TODO)


def test_throttle_without_retry_after_backs_off_exponentially() -> None:
    """`throttle_next(3, retry_after_s=None)`: the recorded sleeps double (1, 2, 4) and the sync
    still completes."""
    pytest.skip(TODO)


def test_429_gives_up_after_max_retries() -> None:
    pytest.skip(TODO)


def test_resumes_from_saved_token_after_restart() -> None:
    pytest.skip(TODO)


def test_token_not_saved_when_run_fails_midway() -> None:
    pytest.skip(TODO)


def test_acl_change_replaces_chunk_principals() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_source_delta_against_a_real_drive_or_confluence_space() -> None:
    """`DriveSourceClient` (Changes API, `startPageToken`) against a test Google Drive folder, or
    your Confluence Cloud Free adapter against a test space (needs an account and a token)."""
    pytest.skip(TODO)
