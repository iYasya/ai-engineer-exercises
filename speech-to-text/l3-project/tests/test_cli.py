"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_transcribe_writes_json_and_srt() -> None:
    """Monkeypatch `build_engine` (a `ScriptedEngine`) and `probe_duration`; use `tmp_path`."""
    pytest.skip(TODO)


def test_eval_prints_one_row_per_configured_engine() -> None:
    pytest.skip(TODO)


def test_missing_audio_or_short_manifest_exits_2() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_probe_duration_reads_real_file_with_ffprobe() -> None:
    pytest.skip(TODO)
