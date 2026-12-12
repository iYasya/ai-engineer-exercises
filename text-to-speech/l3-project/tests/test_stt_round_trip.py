"""Test plan: STT round-trip check, using `FakeTtsProvider` + `FakeStt`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_word_error_rate_is_zero_for_identical_text_ignoring_case_and_punctuation() -> None:
    pytest.skip(TODO)


def test_word_error_rate_counts_substitutions_insertions_deletions() -> None:
    pytest.skip(TODO)


def test_word_error_rate_empty_reference_rules() -> None:
    pytest.skip(TODO)


async def test_round_trip_of_normalised_text_has_zero_wer() -> None:
    pytest.skip(TODO)


async def test_domain_term_without_dictionary_entry_fails_the_round_trip() -> None:
    """Use `FakeStt(override=...)` to model the STT mishearing a brand name; with the dictionary
    entry applied, the check passes."""
    pytest.skip(TODO)


@pytest.mark.live
async def test_round_trip_with_real_tts_and_stt_providers() -> None:
    """`ApiTtsProvider` (PCM16) into the STT client named in `HttpSttClient`'s docstring: the 20
    replies of `tests/data/replies.jsonl` give WER <= 0.1, and every dictionary term of a reply
    appears in its transcript."""
    pytest.skip(TODO)
