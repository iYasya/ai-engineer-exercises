# realtime-voice, level 3 — Appointment booking voice agent

The level 3 project of the `realtime-voice` skill in the tracker.

## Project

A voice agent for booking appointments over a bookings table in PostgreSQL (Docker) seeded with free
slots: (1) it works both in the browser (WebRTC) and over the phone (a Twilio trial number through
Media Streams as in task 6, or SIP) with one set of business logic; (2) every turn logs the latency
from the end of user speech to the agent's first audio, p50/p95 is shown on a dashboard (a generated
table), and the budget is broken down by stage (STT, first LLM token, first TTS audio frame); (3) on
interruption playback stops and the conversation history keeps only the part that was played,
checked by a test; (4) 20+ scenarios, whose user lines are synthesised (`say` or TTS) and go through
the real STT, run automatically, and success is checked by the final state of bookings in the DB.
(Paid STT/LLM/TTS and Realtime APIs, ~$5–10; Twilio trial credit and free `ngrok`.)

**Stack:** Python asyncio, pydantic, the `anthropic` SDK for the chat model; STT,
TTS and the WebRTC/Twilio stacks sit behind Protocols (add `pipecat`/`livekit-agents`/`aiortc` or a
speech provider SDK yourself when you pick one).

## Scaffold

- `src/booking_voice/models.py` — `AudioChunk`, `Slot`, `Booking`, `ToolCall`, `ToolResult`, `HistoryItem`, `Turn`.
- `src/booking_voice/settings.py` — model ids and their roles (env-overridable, already working):
  `CHAT_MODEL` (default `claude-opus-5-5`: the booking agent is the quality-critical role; set
  `BOOKING_CHAT_MODEL=claude-haiku-5-5` to trade quality for the latency budget), `STT_MODEL`
  (`gpt-transcribe`, used by your STT adapter), `DATABASE_URL`.
- `src/booking_voice/bookings.py` — `BookingStore` protocol, `FakeBookingStore` (seeded in-memory, with a
  `latency` knob for the 2-3 s tool; test infrastructure, already working) and `PgBookingStore`
  (stub, PostgreSQL via the `bookings` table in `docker/init.sql`).
- `docker-compose.yml`, `docker/init.sql` — PostgreSQL (pinned tag) with a `bookings` table seeded with
  free slots for tomorrow (relative to `current_date`), for the `integration` tests only; never started by the default run.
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
- `src/booking_voice/scenarios.py` — `Scenario`, `load_scenarios`, `run_scenario(scenario, model=, stt=, tts=, store=)`:
  caller lines are synthesised by `tts` (`say` or a TTS API) and go through the real `stt`.
- `tests/conftest.py` — working fakes: `ScriptedChatModel`, `FakeStt`, `FakeTts` (100 ms of audio per word),
  `FakeSpeechDetector`, `InMemoryTransport`, fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_integration.py` holds
  `integration` (PostgreSQL via Docker, SIP) and `live` (real Claude API via `AnthropicChatModel`, the
  scenarios with synthesised voice through real STT) tests, deselected by default via `addopts`;
  run them with `uv run pytest -m integration` or `-m live`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
The phone channel needs a Twilio trial number (verified numbers only) and `ngrok` for the Media
Streams webhook. Export the Twilio and provider keys as environment variables (nothing in the scaffold
reads a `.env` file); never commit them. The latency budget numbers, the dashboard and the 20+ scenario texts are yours to write.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
