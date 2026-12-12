"""Model ids and connection settings, in one place (overridable from the environment)."""

from __future__ import annotations

import os

# Booking agent: the quality-critical role, so Opus. Set BOOKING_CHAT_MODEL=claude-haiku-5-5 to
# get a faster first token when the latency budget needs it.
CHAT_MODEL = os.environ.get("BOOKING_CHAT_MODEL", "claude-opus-5-5")
# Speech to text (OpenAI): `gpt-transcribe`; word timestamps exist only on deprecated `whisper-1`.
STT_MODEL = os.environ.get("BOOKING_STT_MODEL", "gpt-transcribe")
DATABASE_URL = os.environ.get(
    "BOOKING_DATABASE_URL", "postgresql://booking:booking@localhost:5432/booking"
)
