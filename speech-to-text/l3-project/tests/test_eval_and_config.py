"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_settings_selects_engine() -> None:
    pytest.skip(TODO)


def test_missing_price_is_rejected() -> None:
    pytest.skip(TODO)


def test_build_engine_follows_config() -> None:
    pytest.skip(TODO)


def test_rtf_and_cost_are_logged() -> None:
    pytest.skip(TODO)


def test_eval_requires_at_least_20_wer_clips_and_5_der_segments() -> None:
    pytest.skip(TODO)


def test_load_rttm_parses_speaker_lines_into_turns() -> None:
    pytest.skip(TODO)


def test_eval_table_has_row_per_engine() -> None:
    """Two `ScriptedEngine`s with different scripts and one `ScriptedDiarizer`."""
    pytest.skip(TODO)


def test_eval_table_has_wer_der_rtf_and_cost_columns() -> None:
    """Header is `engine | WER | DER | RTF | $ per audio hour`; RTF comes from an injected clock."""
    pytest.skip(TODO)


def test_eval_is_reproducible() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_local_engine_transcribes_sample_clip() -> None:
    """Needs the `local` extra and a downloaded model."""
    pytest.skip(TODO)


@pytest.mark.live
def test_api_engine_returns_word_timestamps() -> None:
    """Needs a Deepgram API key (paid, well under $1 for the eval clips)."""
    pytest.skip(TODO)
