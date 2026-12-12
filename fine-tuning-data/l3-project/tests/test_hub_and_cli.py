"""Versioned dataset, card, publishing and the one-command build."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_same_splits_give_the_same_version() -> None:
    """Deterministic bytes and hash."""
    pytest.skip(TODO)


def test_changed_example_changes_the_version() -> None:
    """Hash sensitivity."""
    pytest.skip(TODO)


def test_dataset_files_have_messages_only_without_customer_ids() -> None:
    """Published JSONL format."""
    pytest.skip(TODO)


def test_card_contains_sizes_report_and_version() -> None:
    """Dataset card content."""
    pytest.skip(TODO)


def test_publish_creates_private_repo_and_uploads_files_and_card() -> None:
    """Use FakeHub: one commit with the three JSONL files and README.md, tagged with the version."""
    pytest.skip(TODO)


def test_publish_twice_is_idempotent() -> None:
    """No error, same commit hash, same tag."""
    pytest.skip(TODO)


def test_build_runs_the_whole_pipeline_with_fakes() -> None:
    """FakeTokenizer and FakeHub."""
    pytest.skip(TODO)


def test_build_without_hub_but_with_repo_id_raises() -> None:
    """ValueError."""
    pytest.skip(TODO)


def test_show_example_prints_mask_with_only_assistant_tokens() -> None:
    """Script output."""
    pytest.skip(TODO)


@pytest.mark.live
def test_publish_to_real_private_hub_repo() -> None:
    """marked live: `HfDatasetHub`, needs HF_TOKEN; the tag resolves to the uploaded files."""
    pytest.skip(TODO)
