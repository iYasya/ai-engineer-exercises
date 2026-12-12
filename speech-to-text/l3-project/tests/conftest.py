"""Fixtures: a scripted three-minute two-speaker call, no audio and no models."""

from __future__ import annotations

import pytest

from call_transcriber.models import SpeakerTurn, Word


@pytest.fixture
def script_words() -> list[Word]:
    """One word per second for 180 s, alternating speakers every 10 s are in `script_turns`."""
    return [Word(text=f"w{i}", start=float(i), end=i + 0.9) for i in range(180)]


@pytest.fixture
def script_turns() -> list[SpeakerTurn]:
    return [
        SpeakerTurn(speaker="A" if i % 2 == 0 else "B", start=10.0 * i, end=10.0 * (i + 1))
        for i in range(18)
    ]
