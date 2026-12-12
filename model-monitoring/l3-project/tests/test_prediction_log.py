"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_log_stores_version_features_score_and_time() -> None:
    pytest.skip(TODO)


def test_duplicate_request_id_rejected() -> None:
    pytest.skip(TODO)


def test_log_does_not_mutate_features() -> None:
    pytest.skip(TODO)


def test_late_label_joins_to_prediction() -> None:
    pytest.skip(TODO)


def test_label_for_unknown_request_rejected() -> None:
    pytest.skip(TODO)


def test_first_label_wins() -> None:
    pytest.skip(TODO)
