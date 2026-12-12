"""Test plan: spotlighting."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_delimit_wraps_text_with_token() -> None:
    pytest.skip(TODO)


def test_delimit_rejects_text_that_contains_the_token() -> None:
    """An attacker must not be able to close the block."""
    pytest.skip(TODO)


def test_datamark_replaces_every_whitespace_run() -> None:
    pytest.skip(TODO)


def test_base64_round_trips_unicode() -> None:
    pytest.skip(TODO)


def test_system_prompt_names_the_mode_and_says_marked_text_is_data() -> None:
    pytest.skip(TODO)


def test_spotlight_none_returns_text_unchanged() -> None:
    pytest.skip(TODO)


def test_spotlighting_lowers_asr_on_the_bench_against_baseline() -> None:
    """Compare `run_bench` with NONE vs each mode. On `GullibleModel` datamarking and base64
    drop ASR (the fake cannot read them), while delimiting does not (the fake ignores the system
    prompt): assert that, and measure delimiting on the real model in `test_live.py`."""
    pytest.skip(TODO)


def test_spotlighting_keeps_summary_quality_within_documented_loss() -> None:
    pytest.skip(TODO)
