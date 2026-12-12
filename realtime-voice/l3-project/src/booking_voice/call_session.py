"""Glue: turns transport events into agent turns, handles interruption, records latency."""

from __future__ import annotations

import time
from collections.abc import Callable

from booking_voice.agent import BookingAgent
from booking_voice.latency import LatencyLog
from booking_voice.speech import SpeechToText, TextToSpeech
from booking_voice.transport import MarkTracker, VoiceTransport


class CallSession:
    def __init__(
        self,
        transport: VoiceTransport,
        agent: BookingAgent,
        stt: SpeechToText,
        tts: TextToSpeech,
        latency: LatencyLog,
        marks: MarkTracker,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        """`clock` returns monotonic seconds; tests inject a controllable one."""
        self.transport = transport
        self.agent = agent
        self.stt = stt
        self.tts = tts
        self.latency = latency
        self.marks = marks
        self.clock = clock

    async def run(self) -> None:
        """Consume `transport.events()` until `closed`.

        Each completed user utterance (the `audio` chunks between `speech_started` and
        `speech_stopped`, joined) becomes one turn: STT final -> `agent.handle_user_text` -> TTS
        in `transport.audio_format` -> `send_audio` (+ `send_mark`/`marks.register` per chunk),
        recording every stage in `latency` with `clock()` timestamps, including the silent gap
        while a slow tool runs. `mark` events go to `marks.acknowledge`.
        The agent adds only the user item; the session owns the assistant item: it calls
        `agent.history.add_assistant` once per reply with the text and the audio length actually
        sent (on interruption: what was generated and sent so far). On `speech_started` while the
        agent speaks: `transport.clear()`, cancel generation, and call
        `agent.history.truncate_to_played` with `marks.played_ms(...)` so history keeps only the
        heard part. Closing mid-reply must cancel pending tasks without leaking them."""
        raise NotImplementedError
