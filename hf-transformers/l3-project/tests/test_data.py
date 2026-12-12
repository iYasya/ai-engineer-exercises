"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_tokenize_batch_returns_ids_mask_and_label_indices() -> None:
    pytest.skip(TODO)


def test_tokenize_batch_unknown_label_raises() -> None:
    pytest.skip(TODO)


def test_keep_short_enough_boundary_at_max_length() -> None:
    pytest.skip(TODO)


def test_token_length_histogram_writes_png() -> None:
    pytest.skip(TODO)


def test_token_length_histogram_rejects_empty_lengths() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_load_tickets_uses_pinned_dataset_revision() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_map_batched_with_num_proc_tokenizes_whole_dataset() -> None:
    pytest.skip(TODO)
