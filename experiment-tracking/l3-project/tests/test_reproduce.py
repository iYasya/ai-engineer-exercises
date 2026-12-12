"""Criterion 2: retrain a registered version from logged information."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_reproduce_matches_logged_metrics_within_tolerance() -> None:
    """Assert `report.tolerance == 0.001` (the default) and every deviation <= 0.001."""
    pytest.skip(TODO)


def test_reproduce_uses_data_version_resolved_by_resolver() -> None:
    """"""
    pytest.skip(TODO)


def test_reproduce_detects_drift_when_data_changed() -> None:
    """Resolver returns a different file."""
    pytest.skip(TODO)


def test_reproduce_report_lists_deviation_per_metric() -> None:
    """"""
    pytest.skip(TODO)


def test_reproduce_unknown_version_raises_lookup_error() -> None:
    """"""
    pytest.skip(TODO)


def test_reproduce_run_missing_data_tag_raises_lookup_error() -> None:
    """"""
    pytest.skip(TODO)


def test_reproduce_does_not_write_to_original_run() -> None:
    """"""
    pytest.skip(TODO)


def test_reproduce_warns_when_git_commit_differs() -> None:
    """"""
    pytest.skip(TODO)


@pytest.mark.dvc
def test_reproduce_against_real_dvc_checkout() -> None:
    """Real `dvc checkout` of an older data version."""
    pytest.skip(TODO)
