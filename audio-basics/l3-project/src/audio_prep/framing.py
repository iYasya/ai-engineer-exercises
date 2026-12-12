"""Streaming PCM16 bytes -> 20 ms float32 frames."""

from __future__ import annotations

from collections.abc import Iterable, Iterator

from audio_prep.models import FRAME_BYTES, Float32Array


def pcm16_to_float32(data: bytes) -> Float32Array:
    """Convert little-endian PCM16 bytes to float32 in [-1, 1] (divide by 32768).

    Raises `ValueError` when `len(data)` is odd.
    """
    raise NotImplementedError


class FrameSplitter:
    """Stateful splitter: feed arbitrary byte chunks, get whole 20 ms frames back.

    Invariants: every emitted frame has exactly `frame_bytes` bytes; concatenating all emitted
    frames plus the `flush()` remainder reproduces the input exactly (no gaps, no duplicates);
    a sample is never split across frames even if a chunk ends mid-sample.
    """

    def __init__(self, frame_bytes: int = FRAME_BYTES) -> None:
        """Raises `ValueError` unless `frame_bytes` is a positive even number."""
        raise NotImplementedError

    def feed(self, chunk: bytes) -> list[bytes]:
        """Buffer `chunk` (any length, may be empty) and return all complete frames."""
        raise NotImplementedError

    def flush(self) -> bytes:
        """Return the buffered remainder (shorter than one frame, possibly empty) and reset."""
        raise NotImplementedError


def iter_frames(chunks: Iterable[bytes], pad_last: bool = False) -> Iterator[Float32Array]:
    """Generator over a chunked PCM16 stream yielding float32 frames of `FRAME_BYTES // 2` samples.

    A trailing partial frame is zero-padded to full length when `pad_last` is true, otherwise
    dropped. Must work lazily (does not consume the whole input before the first frame).
    """
    raise NotImplementedError
