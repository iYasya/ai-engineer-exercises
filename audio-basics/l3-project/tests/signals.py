"""Working test infrastructure: deterministic synthetic signals (no files, no network)."""

from __future__ import annotations

import numpy as np

from audio_prep.models import Float32Array, Int16Array, SpeechSegment


def sine(freq: float, seconds: float, rate: int, amplitude: float = 0.5) -> Float32Array:
    t = np.arange(int(seconds * rate)) / rate
    return (amplitude * np.sin(2 * np.pi * freq * t)).astype(np.float32)


def sweep(f0: float, f1: float, seconds: float, rate: int, amplitude: float = 0.5) -> Float32Array:
    """Linear chirp from `f0` to `f1` Hz."""
    t = np.arange(int(seconds * rate)) / rate
    phase = 2 * np.pi * (f0 * t + (f1 - f0) * t**2 / (2 * seconds))
    return (amplitude * np.sin(phase)).astype(np.float32)


def to_pcm16(samples: Float32Array) -> Int16Array:
    return np.clip(np.round(samples * 32768), -32768, 32767).astype(np.int16)


def speech_with_pauses(rate: int = 16_000) -> tuple[Int16Array, list[SpeechSegment]]:
    """Tone bursts (stand-in for speech) over low noise; returns audio and ground truth."""
    rng = np.random.default_rng(0)
    truth = [SpeechSegment(0.5, 1.5), SpeechSegment(2.5, 3.0)]
    audio = (0.003 * rng.standard_normal(int(4 * rate))).astype(np.float32)
    for seg in truth:
        a, b = int(seg.start * rate), int(seg.end * rate)
        audio[a:b] += sine(220, seg.end - seg.start, rate, 0.3)[: b - a]
    return to_pcm16(audio), truth
