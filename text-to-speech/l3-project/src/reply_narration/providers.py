"""TTS providers behind one Protocol: a remote API and a local open model."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Protocol

import httpx2

from reply_narration.config import Settings
from reply_narration.models import VoiceSettings


class ProviderError(Exception):
    """A provider failed: network error, non-2xx status, timeout or a model load error.

    Only this error triggers the fallback; programming errors (`TypeError`, ...) must propagate.
    """


class TtsProvider(Protocol):
    """Turns text into a stream of audio chunks in `settings.audio_format` at
    `settings.sample_rate` (the rate the HTTP layer advertises in `Content-Type`)."""

    name: str

    def synthesize(self, text: str, settings: VoiceSettings) -> AsyncIterator[bytes]:
        """Yield audio chunks as soon as they are produced; never buffer the whole clip.

        Raises `ProviderError` (before or in the middle of the stream) on provider failure.
        Empty `text` is a `ValueError`.
        """
        ...


class ApiTtsProvider:
    """A remote TTS API (OpenAI, ElevenLabs, Cartesia...) called over HTTP with streaming."""

    name = "api"

    def __init__(
        self,
        client: httpx2.AsyncClient,
        base_url: str,
        api_key: str,
        model: str,
        timeout_s: float,
    ) -> None:
        self._client = client
        self._base_url = base_url
        self._api_key = api_key
        self._model = model
        self._timeout_s = timeout_s

    def synthesize(self, text: str, settings: VoiceSettings) -> AsyncIterator[bytes]:
        """Send the text, `model`, `settings.voice`/`speed` and the output format (raw PCM at
        `settings.sample_rate` or Opus) and stream the response body in chunks; a provider
        that cannot produce the requested rate or format is a `ProviderError`. Map every httpx2
        error and non-2xx status to `ProviderError`, so the caller never sees transport
        exceptions."""
        raise NotImplementedError


class LocalTtsProvider:
    """A local open model (Kokoro or Piper) running on CPU.

    The model library and weights are not project dependencies. Import them lazily inside
    `synthesize`, and raise `ProviderError` if they are missing.
    """

    name = "local"

    def __init__(self, model_path: str) -> None:
        self._model_path = model_path

    def synthesize(self, text: str, settings: VoiceSettings) -> AsyncIterator[bytes]:
        """Run inference off the event loop (thread executor) and yield PCM16 chunks at
        `settings.sample_rate`: the models have a fixed native rate (Kokoro 24 kHz, Piper voices
        often 22.05 kHz), so resample when it differs, or the client plays at the wrong pitch.

        Opus is not required from the local model: raise `ProviderError` for formats it cannot
        produce, so the fallback chain can skip it.
        """
        raise NotImplementedError


def build_provider(
    kind: str,
    client: httpx2.AsyncClient,
    api_key: str,
    base_url: str,
    api_model: str,
    model_path: str,
    timeout_s: float,
) -> TtsProvider:
    """Create the provider named by config (`"api"` or `"local"`). Unknown kind is `ValueError`."""
    raise NotImplementedError


def build_provider_chain(settings: Settings, client: httpx2.AsyncClient) -> list[TtsProvider]:
    """The ordered chain for `NarrationService`: `settings.primary_provider`, then
    `settings.fallback_provider` when set and different. Switching providers is a config change
    only. Raises `ValueError` when primary and fallback are the same kind."""
    raise NotImplementedError
