"""Test plan: the assistant end to end with a scripted model."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_authenticate_builds_user_context_from_claims() -> None:
    pytest.skip(TODO)


def test_invalid_token_never_reaches_retrieval() -> None:
    pytest.skip(TODO)


def test_answer_uses_only_chunks_the_user_can_see() -> None:
    pytest.skip(TODO)


def test_nothing_retrieved_answers_without_calling_model() -> None:
    pytest.skip(TODO)


def test_forbidden_chunk_text_never_appears_in_the_prompt() -> None:
    pytest.skip(TODO)
