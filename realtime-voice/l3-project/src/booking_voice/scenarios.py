"""Automated scenarios: synthesised caller speech in, final DB state checked."""

from __future__ import annotations

from dataclasses import dataclass

from booking_voice.agent import ChatModel
from booking_voice.bookings import BookingStore
from booking_voice.models import Booking
from booking_voice.speech import SpeechToText, TextToSpeech


@dataclass(frozen=True)
class Scenario:
    name: str
    caller_lines: list[str]
    expected_bookings: list[Booking]  # confirmed bookings expected in the store afterwards
    interrupt_after_line: int | None = None


@dataclass(frozen=True)
class ScenarioResult:
    name: str
    passed: bool
    detail: str


def load_scenarios() -> list[Scenario]:
    """Return 20+ scenarios: happy path, slot taken, cancellation, interruption, silence,
    unclear speech, tool slower than the budget."""
    raise NotImplementedError


async def run_scenario(
    scenario: Scenario,
    *,
    model: ChatModel,
    stt: SpeechToText,
    tts: TextToSpeech,
    store: BookingStore,
) -> ScenarioResult:
    """Speak `caller_lines` through `tts` into a CallSession (a `BookingAgent` over `model` and
    `store`, transcribed by `stt`) over a fake transport, then compare the confirmed bookings in
    `store.all_bookings()` with `expected_bookings` by slot and customer. Success depends only on
    final DB state, never on the agent's wording."""
    raise NotImplementedError
