"""Working fixtures. The app and service fixtures are yours: build them from these fakes."""

from __future__ import annotations

import pytest

from reply_narration.models import VoiceSettings
from tests.fakes import FakeClock, FakeStt, FakeTtsProvider, InMemoryAudioStore


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def primary(clock: FakeClock) -> FakeTtsProvider:
    return FakeTtsProvider(name="primary", clock=clock, chunk_delay_s=0.05)


@pytest.fixture
def fallback(clock: FakeClock) -> FakeTtsProvider:
    return FakeTtsProvider(name="fallback", clock=clock, chunk_delay_s=0.05)


@pytest.fixture
def store() -> InMemoryAudioStore:
    return InMemoryAudioStore()


@pytest.fixture
def stt() -> FakeStt:
    return FakeStt()


@pytest.fixture
def voice() -> VoiceSettings:
    return VoiceSettings(voice="test-voice")
