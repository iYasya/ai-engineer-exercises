"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_cli_writes_wav_segments_json_and_prints_report() -> None:
    """Inject a fake `Vad`; monkeypatch decoding so no ffmpeg is needed."""
    pytest.skip(TODO)


def test_cli_returns_2_on_missing_input() -> None:
    pytest.skip(TODO)


def test_cli_returns_2_on_usage_error() -> None:
    pytest.skip(TODO)
