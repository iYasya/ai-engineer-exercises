"""Test plan: stale-permission window and top-k verification."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_revoked_access_still_returned_before_next_sync() -> None:
    pytest.skip(TODO)


def test_revoked_access_gone_after_sync_within_documented_window() -> None:
    pytest.skip(TODO)


def test_measure_stale_window_reports_seconds_and_syncs() -> None:
    """Also `revoked_at` and `gone_at`, the columns of the README table."""
    pytest.skip(TODO)


def test_measured_window_is_not_longer_than_the_target_window_in_the_readme() -> None:
    """One sync interval (or whatever target you state): record each measurement in the README
    table `change | revoked at | gone at | window s`."""
    pytest.skip(TODO)


def test_verify_with_source_drops_revoked_chunks_immediately() -> None:
    pytest.skip(TODO)


def test_verify_without_source_raises() -> None:
    pytest.skip(TODO)


def test_group_membership_revoke_needs_refreshed_principals() -> None:
    """Remove the user from a group with `set_group`; the window closes only with
    `refresh_principals`."""
    pytest.skip(TODO)


def test_measure_stale_window_times_out() -> None:
    pytest.skip(TODO)
