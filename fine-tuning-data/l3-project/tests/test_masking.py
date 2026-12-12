"""Chat template rendering and loss mask (project: rendered example with mask)."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_render_ends_every_assistant_reply_with_eos() -> None:
    """Uses FakeTokenizer."""
    pytest.skip(TODO)


def test_render_without_generation_prompt_has_no_dangling_assistant_header() -> None:
    """add_generation_prompt False."""
    pytest.skip(TODO)


def test_labels_cover_only_assistant_tokens_and_eos() -> None:
    """Everything else is -100."""
    pytest.skip(TODO)


def test_labels_and_input_ids_have_equal_length() -> None:
    """Invariant."""
    pytest.skip(TODO)


def test_system_and_user_tokens_are_fully_masked() -> None:
    """No leak of prompt tokens into the loss."""
    pytest.skip(TODO)


def test_render_masked_shows_token_id_and_label_per_line() -> None:
    """Format of the printed view."""
    pytest.skip(TODO)


@pytest.mark.heavy
def test_hand_mask_matches_trl_assistant_only_loss() -> None:
    """marked heavy: needs a real tokenizer and trl."""
    pytest.skip(TODO)
