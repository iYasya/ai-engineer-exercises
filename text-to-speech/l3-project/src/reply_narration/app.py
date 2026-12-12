"""HTTP layer."""

from __future__ import annotations

from fastapi import FastAPI

from reply_narration.config import Settings
from reply_narration.metrics import Metrics
from reply_narration.service import NarrationService


def create_app(settings: Settings, service: NarrationService, metrics: Metrics) -> FastAPI:
    """Build the app with:

    - `POST /narrate` — JSON body `{text, voice?, speed?, audio_format?}`; streams the audio with
      `StreamingResponse` and the right `Content-Type`: for PCM16 (little-endian, as produced)
      `audio/pcm;rate=<sample_rate>;channels=1` plus an `X-Sample-Rate` header (not
      `audio/L16`, which RFC 2586 defines as big-endian), `audio/ogg` for Opus.
      Empty text is 422; all providers failing before the first byte is 502. `StreamingResponse`
      sends the status line before it pulls the first chunk, so pull the first chunk yourself
      before building the response, then stream it followed by the rest.
    - `GET /metrics` — `metrics.snapshot()` as JSON, including p50/p95 TTFA and the cache hit
      rate. `metrics` is the same instance the service records into.
    - A log line per request with the TTFA in milliseconds (the service measures it with its
      `Clock`; log it where it is recorded or read it back from there).

    The service and metrics are passed in, so tests can inject fakes without a network.
    """
    raise NotImplementedError


def build_app_from_env() -> FastAPI:
    """Factory for `uvicorn reply_narration.app:build_app_from_env --factory`.

    Reads `Settings()` from the environment, builds one shared `httpx2.AsyncClient` (closed on
    app shutdown via the lifespan), the provider chain with `build_provider_chain`, an
    `LruAudioStore(settings.cache_max_entries)`, the pronunciation dictionary, `Metrics` and a
    monotonic `Clock`, then returns `create_app(settings, service, metrics)`."""
    raise NotImplementedError
