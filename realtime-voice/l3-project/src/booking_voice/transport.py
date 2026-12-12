"""One interface for every way audio reaches the agent; adapters hold no business logic."""

from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass
from typing import Literal, Protocol

from booking_voice.models import AudioChunk, AudioFormat


@dataclass(frozen=True)
class TransportEvent:
    kind: Literal["audio", "speech_started", "speech_stopped", "mark", "closed"]
    audio: AudioChunk | None = None
    mark_name: str | None = None


class VoiceTransport(Protocol):
    @property
    def audio_format(self) -> AudioFormat:
        """The format of inbound `audio` events and the only format `send_audio` accepts;
        `CallSession` asks TTS for this format, so business logic never hard-codes a transport."""
        ...

    def events(self) -> AsyncIterator[TransportEvent]: ...
    async def send_audio(self, chunk: AudioChunk) -> None: ...
    async def clear(self) -> None:
        """Drop audio queued but not yet played (barge-in)."""
        ...

    async def send_mark(self, name: str) -> None:
        """Ask the peer to echo `name` back as a `mark` event once preceding audio has played."""
        ...


class SpeechDetector(Protocol):
    """Stateful VAD the transports run on inbound audio (Twilio and raw WebRTC send no speech
    events). Injected, so tests can drive the transports with fake audio."""

    def update(self, chunk: AudioChunk) -> Literal["speech_started", "speech_stopped"] | None:
        """Feed the next inbound chunk; return an edge when speech starts or stops, else `None`."""
        ...


class MarkTracker:
    """Tracks which sent audio has really been played, via `mark` echoes (Twilio) or a playback
    clock (WebRTC)."""

    def register(self, name: str, item_id: str, audio_ms: int) -> None:
        raise NotImplementedError

    def acknowledge(self, name: str) -> None:
        """Called on a mark echo. Unknown names are ignored."""
        raise NotImplementedError

    def played_ms(self, item_id: str) -> int:
        """Milliseconds of `item_id` confirmed played so far."""
        raise NotImplementedError


class TextSocket(Protocol):
    """The WebSocket slice the Twilio adapter needs (Starlette/`websockets` both fit)."""

    async def receive_text(self) -> str:
        """Next text frame; raises `EOFError` when the socket is closed."""
        ...

    async def send_text(self, data: str) -> None: ...


class TwilioTransport:
    """`VoiceTransport` over a Twilio Media Streams WebSocket (8 kHz mu-law, bidirectional).

    Reads `connected`/`start` itself (keeps `streamSid`), maps `media`/`mark`/`stop` with
    `parse_twilio_message`, and ends with a `closed` event. Twilio sends no speech events: run
    the injected `detector` on the inbound audio to emit `speech_started`/`speech_stopped`.
    `audio_format` is `MULAW_8K`; `send_audio` accepts only that (`ValueError` otherwise);
    `clear` sends `{"event": "clear"}`; `send_mark` sends a `mark` message. No business logic."""

    audio_format = AudioFormat.MULAW_8K

    def __init__(self, socket: TextSocket, detector: SpeechDetector) -> None:
        raise NotImplementedError

    def events(self) -> AsyncIterator[TransportEvent]:
        raise NotImplementedError

    async def send_audio(self, chunk: AudioChunk) -> None:
        raise NotImplementedError

    async def clear(self) -> None:
        raise NotImplementedError

    async def send_mark(self, name: str) -> None:
        raise NotImplementedError


class RtcPeer(Protocol):
    """The slice of a WebRTC stack (aiortc, LiveKit, Pipecat transport) the adapter needs."""

    async def recv_audio(self) -> bytes | None:
        """Next inbound PCM16 24 kHz mono frame; `None` when the peer has disconnected."""
        ...

    async def send_audio(self, pcm: bytes) -> None:
        """Queue PCM16 24 kHz mono audio for playout."""
        ...

    async def flush_playout(self) -> None:
        """Drop queued audio that has not been played yet."""
        ...

    def played_samples(self) -> int:
        """Samples actually played out so far (the playback clock)."""
        ...


class WebRtcTransport:
    """`VoiceTransport` over a browser WebRTC peer (PCM16 24 kHz).

    Emits `audio` events for inbound frames plus `speech_started`/`speech_stopped` from the
    injected `detector`, and `closed` when `recv_audio` returns `None`. WebRTC has no mark echo:
    `send_mark` records the position in the sent stream and the transport emits the `mark` event
    itself once `played_samples()` passes it. `clear` calls `flush_playout` and drops pending
    marks. `audio_format` is `PCM16_24K`; `send_audio` accepts only that (`ValueError`
    otherwise)."""

    audio_format = AudioFormat.PCM16_24K

    def __init__(self, peer: RtcPeer, detector: SpeechDetector) -> None:
        raise NotImplementedError

    def events(self) -> AsyncIterator[TransportEvent]:
        raise NotImplementedError

    async def send_audio(self, chunk: AudioChunk) -> None:
        raise NotImplementedError

    async def clear(self) -> None:
        raise NotImplementedError

    async def send_mark(self, name: str) -> None:
        raise NotImplementedError


def twilio_media_message(stream_sid: str, mulaw_audio: bytes) -> str:
    """JSON text for a Twilio Media Streams outbound `media` message (base64 payload).
    Includes `streamSid`; `mulaw_audio` must be 8 kHz mu-law."""
    raise NotImplementedError


def parse_twilio_message(raw: str | bytes) -> TransportEvent:
    """Map an inbound Twilio message (`media`, `mark`, `stop`) to a TransportEvent.
    Raises ValueError for malformed JSON or an unknown `event`. `start`/`connected` are
    handled outside this function."""
    raise NotImplementedError
