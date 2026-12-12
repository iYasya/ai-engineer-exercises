"""Shared value types and constants."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

import numpy as np
import numpy.typing as npt

TARGET_SAMPLE_RATE = 16_000
FRAME_MS = 20
FRAME_SAMPLES = TARGET_SAMPLE_RATE * FRAME_MS // 1000  # 320
FRAME_BYTES = FRAME_SAMPLES * 2  # PCM16 mono

Float32Array = npt.NDArray[np.float32]
Int16Array = npt.NDArray[np.int16]


@dataclass(frozen=True)
class SpeechSegment:
    """A span of speech, in seconds from the start of the recording. `start < end`."""

    start: float
    end: float


@dataclass(frozen=True)
class AudioReport:
    """Per-file statistics.

    `peak_dbfs` is the peak level in dB relative to full scale (0 dBFS = 32767; silence is
    `-inf`). `clipped_ratio` and `speech_ratio` are fractions in [0, 1].
    """

    duration_s: float
    peak_dbfs: float
    clipped_ratio: float
    speech_ratio: float


class Vad(Protocol):
    """Voice activity detector over PCM16 mono 16 kHz audio."""

    def detect(self, pcm: Int16Array) -> list[SpeechSegment]:
        """Return non-overlapping speech segments sorted by start time."""
        ...
