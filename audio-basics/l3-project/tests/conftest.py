from __future__ import annotations

import pytest

from audio_prep.models import Int16Array, SpeechSegment
from tests.signals import speech_with_pauses


@pytest.fixture
def speech_clip() -> tuple[Int16Array, list[SpeechSegment]]:
    """4 s of 16 kHz PCM16 with two tone bursts over low noise, plus the ground-truth segments."""
    return speech_with_pauses()
