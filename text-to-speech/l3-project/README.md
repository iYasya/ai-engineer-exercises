# text-to-speech, level 3 — Reply narration service

The level 3 project of the `text-to-speech` skill in the tracker.

## Project

A reply narration service: (1) an HTTP endpoint streams audio (PCM or Opus), and time to first audio is logged, with p50/p95 over 20+ requests visible in metrics; (2) text normalisation (task 3) and a pronunciation dictionary of 10+ domain terms are covered by tests, including an STT round-trip: 20 test replies containing those terms, synthesised and transcribed back by STT (a provider API or local `faster-whisper` `small`), have WER ≤ 0.1 and every term recognised correctly; (3) an API provider and a local model (Kokoro or Piper) are switched by config, with a fallback on provider errors; (4) repeated phrases are cached by a "text + voice + settings" key, and the hit rate is visible in metrics. (Paid TTS/STT APIs, < $0.5.)

**Stack:** Python, FastAPI, httpx2, pydantic-settings; a TTS provider API; a local open model (Kokoro or Piper); for the round-trip check STT
is a provider API (`gpt-transcribe` through `HttpSttClient`) or local `faster-whisper` `small` behind `SttClient`.

## Scaffold

- `src/reply_narration/models.py` — `AudioFormat`, `VoiceSettings`, the `Clock` protocol.
- `src/reply_narration/config.py` — `Settings` from `NARRATION_*` variables (working).
- `src/reply_narration/providers.py` — `TtsProvider` protocol, `ProviderError`, `ApiTtsProvider`,
  `LocalTtsProvider`, `build_provider`, `build_provider_chain` (config -> ordered fallback chain).
- `src/reply_narration/normalize.py` — `normalize_text`, `PronunciationDictionary`.
- `src/reply_narration/stt.py` — `SttClient` protocol, `HttpSttClient` (real adapter for `live` tests),
  `word_error_rate`, `round_trip`.
- `src/reply_narration/cache.py` — `AudioStore` protocol, `cache_key`, `LruAudioStore`.
- `src/reply_narration/metrics.py` — `Metrics` (TTFA p50/p95, hit rate, fallbacks), `MetricsSnapshot`.
- `src/reply_narration/service.py` — `NarrationService.narrate`: normalise, cache, provider chain, TTFA.
- `src/reply_narration/app.py` — `create_app(settings, service, metrics)` with `POST /narrate` and `GET /metrics`;
  `build_app_from_env` for `uv run uvicorn reply_narration.app:build_app_from_env --factory`.
- `tests/fakes.py` — working test infrastructure: `FakeTtsProvider` (text as UTF-8 bytes in chunks,
  configurable failures), `FakeStt` (decodes them back), `InMemoryAudioStore`, `FakeClock`.
- `tests/data/replies.jsonl` — 20 starter replies in the voice of a support assistant, each with the domain `terms` it
  contains (10 distinct terms; extend or replace them with your own replies and dictionary terms; the
  round-trip test reads this file).
- `tests/conftest.py` — fixtures over the fakes; build the service and app fixtures yourself.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design
needs it. Not scaffolded: the local-vs-API latency/RTF benchmark, the PCM-versus-MP3 playback
comparison, the sentence-splitting of a streaming LLM reply, SSML experiments and the voice-cloning
consent rules (a written document).

The Kokoro/Piper libraries are not declared dependencies; add them as an optional extra when you
implement `LocalTtsProvider` (import lazily). Markers, deselected by default via `addopts`: `live`
needs a real provider API key; `heavy` needs the local model and its weights.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
