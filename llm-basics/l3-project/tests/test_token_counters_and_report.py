"""Test plan for the tokenizer comparison. Local `tokenizer.json` files and
`FakeAnthropicClient` keep everything offline."""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.conftest import FakeAnthropicClient


@pytest.mark.live
def test_tiktoken_counter_counts_english_text() -> None:
    """`get_encoding` downloads the BPE file on first use, hence `live`."""
    pytest.skip("TODO")


@pytest.mark.live
def test_ukrainian_costs_more_tokens_per_word_than_english() -> None:
    """Holds for every counter you compare; assert it on one real tiktoken encoding
    (tokens per word, from `build_report`)."""
    pytest.skip("TODO")


def test_pieces_join_back_to_the_original_english_text() -> None:
    """Offline: train a tiny BPE `tokenizers.Tokenizer` on a few sentences, save it to
    `tmp_path / "tokenizer.json"` and load it with `HfTokenizerCounter`. ASCII text only (see
    the `pieces` contract for multi-byte characters)."""
    pytest.skip("TODO")


def test_hf_counter_loads_a_local_tokenizer_json() -> None:
    """Same tiny trained tokenizer saved under `tmp_path`; nothing is downloaded."""
    pytest.skip("TODO")


def test_anthropic_counter_sends_text_and_returns_the_reported_count(
    fake_anthropic: FakeAnthropicClient,
) -> None:
    pytest.skip("TODO")


def test_anthropic_counter_has_no_pieces() -> None:
    pytest.skip("TODO")


def test_load_prices_parses_the_config() -> None:
    pytest.skip("TODO")


def test_load_prices_rejects_unfilled_as_of_placeholder() -> None:
    pytest.skip("TODO")


def test_load_prices_accepts_zero_for_a_self_hosted_model_and_rejects_negative() -> None:
    pytest.skip("TODO")


def test_build_report_has_a_row_per_counter_and_text() -> None:
    pytest.skip("TODO")


def test_build_report_cost_is_tokens_times_price() -> None:
    pytest.skip("TODO")


def test_build_report_context_share_is_tokens_over_window() -> None:
    pytest.skip("TODO")


def test_build_report_requires_at_least_three_counters() -> None:
    pytest.skip("TODO")


def test_build_report_names_the_counter_missing_a_price() -> None:
    pytest.skip("TODO")


def test_build_report_tokens_per_word_is_tokens_over_whitespace_words() -> None:
    pytest.skip("TODO")


def test_render_markdown_has_the_documented_columns_and_one_line_per_row() -> None:
    """Header `tokenizer | language | tokens | tokens_per_word | cost_usd | context_share`."""
    pytest.skip("TODO")


def test_load_paragraphs_reads_the_english_and_ukrainian_files(tmp_path: Path) -> None:
    pytest.skip("TODO")


def test_load_paragraphs_raises_when_a_file_is_missing(tmp_path: Path) -> None:
    pytest.skip("TODO")


@pytest.mark.live
def test_anthropic_count_tokens_live_matches_expected_order_of_magnitude() -> None:
    """Calls the real API (needs ANTHROPIC_API_KEY); run with `pytest -m live`."""
    pytest.skip("TODO")
