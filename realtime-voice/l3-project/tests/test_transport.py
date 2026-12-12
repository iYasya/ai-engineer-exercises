"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_twilio_media_message_is_base64_with_stream_sid() -> None:
    pytest.skip(TODO)


def test_parse_twilio_media_mark_and_stop() -> None:
    pytest.skip(TODO)


def test_parse_twilio_rejects_malformed_and_unknown_events() -> None:
    pytest.skip(TODO)


def test_mark_tracker_counts_only_acknowledged_audio() -> None:
    pytest.skip(TODO)


def test_mark_tracker_ignores_unknown_mark() -> None:
    pytest.skip(TODO)


def test_audio_chunk_duration_for_pcm16_and_mulaw() -> None:
    pytest.skip(TODO)


def test_twilio_transport_reads_start_and_maps_media_mark_stop() -> None:
    """Drive `TwilioTransport` over a fake `TextSocket`; `stop` ends with a `closed` event."""
    pytest.skip(TODO)


def test_twilio_transport_sends_media_mark_and_clear_with_stream_sid() -> None:
    pytest.skip(TODO)


def test_webrtc_transport_emits_mark_once_playout_passes_it() -> None:
    """Fake `RtcPeer` with a controllable `played_samples()`."""
    pytest.skip(TODO)


def test_webrtc_transport_clear_flushes_playout_and_drops_pending_marks() -> None:
    pytest.skip(TODO)
