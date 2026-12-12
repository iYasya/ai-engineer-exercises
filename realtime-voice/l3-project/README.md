# realtime-voice, level 3 — Appointment booking voice agent

The level 3 project of the `realtime-voice` skill in the tracker.

## Project

A voice agent for booking appointments: (1) it works both in the browser (WebRTC) and over the
phone (SIP or Twilio) with one set of business logic; (2) every turn logs the latency from the end of
user speech to the agent's first audio, p50/p95 is shown on a dashboard, and the budget is broken
down by stage; (3) on interruption playback stops and the conversation history keeps only the part
that was played, checked by a test; (4) 20+ scenarios with a synthesised voice run automatically, and
success is checked by the final state of bookings in the DB.

**Stack:** Python asyncio, pydantic, the `anthropic` SDK (`claude-opus-5-5`) for the chat model; STT,
TTS and the WebRTC/Twilio stacks sit behind Protocols (add `pipecat`/`livekit-agents`/`aiortc` or a
speech provider SDK yourself when you pick one).

## Scaffold

- `src/booking_voice/models.py` — `AudioChunk`, `Slot`, `Booking`, `ToolCall`, `ToolResult`, `HistoryItem`, `Turn`.
- `src/booking_voice/bookings.py` — `BookingStore` protocol and `FakeBookingStore` (seeded in-memory, with a
  `latency` knob for the 2-3 s tool; test infrastructure, already working).
- `src/booking_voice/agent.py` — `ChatModel` protocol (text deltas and `ToolCall`s), `AnthropicChatModel`
  (the real adapter), `BookingAgent` (transport-independent logic and the tool loop).
- `src/booking_voice/history.py` — `ConversationHistory.truncate_to_played`, `heard_text`.
- `src/booking_voice/transport.py` — `VoiceTransport` protocol (with its `audio_format`), `SpeechDetector`
  protocol (VAD injected into adapters), `MarkTracker`, `TwilioTransport` over a `TextSocket`,
  `WebRtcTransport` over an `RtcPeer`, Twilio message helpers.
- `src/booking_voice/speech.py` — `SpeechToText`, `TextToSpeech` (synthesises in the transport's format) protocols.
- `src/booking_voice/call_session.py` — `CallSession.run`: events to turns, barge-in, latency marks
  (injectable `clock`).
- `src/booking_voice/latency.py` — `LatencyBudget`, `LatencyLog`, `render_dashboard`.
- `src/booking_voice/scenarios.py` — `Scenario`, `load_scenarios`, `run_scenario(scenario, model=, stt=, tts=, store=)`.
- `tests/conftest.py` — working fakes: `ScriptedChatModel`, `FakeStt`, `FakeTts` (100 ms of audio per word),
  `FakeSpeechDetector`, `InMemoryTransport`, fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_integration.py` holds
  `integration` (SIP/PostgreSQL) and `live` (real Claude API via `AnthropicChatModel`) tests, deselected by default via `addopts`;
  run them with `uv run pytest -m integration` or `-m live`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
The latency budget numbers, the dashboard and the 20+ scenario texts are yours to write.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
