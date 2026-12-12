"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_model_card_contains_test_split_metrics() -> None:
    pytest.skip(TODO)


def test_model_card_describes_data_with_pinned_revision() -> None:
    pytest.skip(TODO)


def test_model_card_lists_hyperparameters_and_limitations() -> None:
    pytest.skip(TODO)


def test_model_card_without_limitations_raises() -> None:
    pytest.skip(TODO)


def test_model_card_rejects_non_test_split_metrics() -> None:
    pytest.skip(TODO)


def test_publish_run_pushes_dataset_then_model_privately() -> None:
    pytest.skip(TODO)


def test_publish_run_does_not_push_model_when_card_fails() -> None:
    pytest.skip(TODO)


def test_download_at_pinned_revision_returns_published_files() -> None:
    pytest.skip(TODO)


def test_download_with_branch_name_raises() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_publish_and_reload_on_real_hub() -> None:
    """`HfHubClient` against a private throwaway repo; reload at the returned commit hash."""
    pytest.skip(TODO)
