"""Sample-rate conversion done correctly (with an anti-aliasing filter)."""

from __future__ import annotations

from audio_prep.models import Float32Array


def resample(samples: Float32Array, source_rate: int, target_rate: int) -> Float32Array:
    """Resample mono float32 `samples` from `source_rate` to `target_rate`.

    Use a polyphase filter (`scipy.signal.resample_poly`) with the reduced up/down ratio, never
    sample dropping. Equal rates return an equal copy. The output length is
    `ceil(len(samples) * target_rate / source_rate)`.
    Raises `ValueError` for non-positive rates.
    """
    raise NotImplementedError


def naive_decimate(samples: Float32Array, factor: int) -> Float32Array:
    """Keep every `factor`-th sample with no filtering (the aliasing demo; not for production).

    Raises `ValueError` when `factor < 1`.
    """
    raise NotImplementedError
