"""Test plan: normalisation and the pronunciation dictionary (the task asks for 30 unit tests;
parametrise freely)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_integers_and_decimals_are_spelled_out() -> None:
    pytest.skip(TODO)


def test_amount_with_currency_reads_units_and_cents() -> None:
    pytest.skip(TODO)


def test_dates_are_read_as_words() -> None:
    pytest.skip(TODO)


def test_phone_number_is_read_in_digit_groups() -> None:
    pytest.skip(TODO)


def test_abbreviations_are_expanded() -> None:
    pytest.skip(TODO)


def test_whitespace_is_collapsed_and_empty_input_stays_empty() -> None:
    pytest.skip(TODO)


def test_normalisation_is_idempotent() -> None:
    pytest.skip(TODO)


def test_unsupported_language_raises_value_error() -> None:
    pytest.skip(TODO)


def test_dictionary_has_at_least_10_terms() -> None:
    """The pronunciation dictionary you ship covers 10+ domain terms."""
    pytest.skip(TODO)


def test_replies_file_has_20_replies_and_every_term_is_in_the_dictionary() -> None:
    """Reads tests/data/replies.jsonl."""
    pytest.skip(TODO)


def test_dictionary_replaces_whole_words_only() -> None:
    pytest.skip(TODO)


def test_dictionary_prefers_the_longer_term() -> None:
    pytest.skip(TODO)


def test_dictionary_leaves_text_without_terms_unchanged() -> None:
    pytest.skip(TODO)
