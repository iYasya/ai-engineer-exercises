"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_predict_returns_label_and_probability_in_input_order() -> None:
    pytest.skip(TODO)


def test_predict_empty_input_returns_empty_list() -> None:
    pytest.skip(TODO)


def test_predict_uses_one_batched_call() -> None:
    pytest.skip(TODO)


def test_padding_does_not_change_a_texts_result() -> None:
    pytest.skip(TODO)


def test_from_hub_loads_pinned_revision_only() -> None:
    """`FakeHub` + `load_backend` returning `KeywordBackend`: the folder passed in is the
    snapshot at the pushed commit hash."""
    pytest.skip(TODO)


def test_from_hub_rejects_branch_name() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_padded_batch_matches_single_text_results_for_mixed_lengths() -> None:
    """Right padding + attention mask: a short text gets the same probabilities alone and in a
    batch with a long one (within float tolerance). Encoders pad on the right."""
    pytest.skip(TODO)
