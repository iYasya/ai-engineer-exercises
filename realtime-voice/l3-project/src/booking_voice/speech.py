"""STT and TTS behind Protocols; deterministic fakes live in tests/conftest.py."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Protocol

from booking_voice.models import AudioChunk, AudioFormat


class SpeechToText(Protocol):
    async def transcribe(self, audio: AudioChunk) -> str:
        """Final transcript of one utterance. Real adapter: OpenAI `gpt-transcribe`
        (`settings.STT_MODEL`); word timestamps exist only on the deprecated `whisper-1`."""
        ...


class TextToSpeech(Protocol):
    def synthesize(self, text: str, audio_format: AudioFormat) -> AsyncIterator[AudioChunk]:
        """Stream audio for `text` in `audio_format` (the transport's format: providers emit
        8 kHz mu-law for telephony natively); also used to synthesise scenario caller speech."""
        ...
