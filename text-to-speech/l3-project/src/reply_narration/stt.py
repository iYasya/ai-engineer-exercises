"""STT round-trip check: synthesise, transcribe back, compare with the expected text."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

import httpx2


class SttClient(Protocol):
    """Speech-to-text over PCM16 mono audio."""

    async def transcribe(self, pcm: bytes, sample_rate: int) -> str: ...


class HttpSttClient:
    """Real `SttClient` over a provider's HTTP transcription API (used by `live` tests only).

    The round-trip STT is a choice you make and name here: this adapter targets OpenAI
    `gpt-transcribe` (`/v1/audio/transcriptions`; the round-trip needs only text, no word
    timestamps). The alternative is local `faster-whisper` `small` behind the same `SttClient`
    protocol (add `faster-whisper` yourself if you pick it; its tests go under the `heavy`
    marker).

    Wraps `pcm` (PCM16 mono, `sample_rate`) in a WAV container with the stdlib `wave` module,
    uploads it with the shared `client` to `base_url` as multipart form data with `model`, and
    returns the transcript text. Transport errors and non-2xx statuses raise `RuntimeError`.
    """

    def __init__(self, client: httpx2.AsyncClient, base_url: str, api_key: str, model: str) -> None:
        self._client = client
        self._base_url = base_url
        self._api_key = api_key
        self._model = model

    async def transcribe(self, pcm: bytes, sample_rate: int) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class RoundTripResult:
    """`wer` is the word error rate in [0, inf): 0.0 means a perfect round trip."""

    expected: str
    transcript: str
    wer: float


def word_error_rate(reference: str, hypothesis: str) -> float:
    """Word-level edit distance divided by the number of reference words.

    Case and punctuation are ignored. An empty reference with an empty hypothesis is 0.0;
    an empty reference with a non-empty hypothesis is `ValueError`.
    """
    raise NotImplementedError


async def round_trip(
    pcm: bytes, sample_rate: int, expected: str, stt: SttClient
) -> RoundTripResult:
    """Transcribe `pcm` and compare it with `expected` (the normalised text that was spoken)."""
    raise NotImplementedError
