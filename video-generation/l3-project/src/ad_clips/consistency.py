"""CLIP-based temporal consistency: similarity of neighbouring frames."""

from __future__ import annotations

import hashlib
from typing import Protocol

import numpy as np
from numpy.typing import NDArray

from ad_clips.models import Frame


class FrameEmbedder(Protocol):
    """Maps frames to embedding vectors (a CLIP image encoder in the real implementation)."""

    def embed(self, frames: list[Frame]) -> NDArray[np.float32]:
        """Shape (len(frames), dim). Vectors need not be normalised."""
        ...


class FakeFrameEmbedder:
    """Test infrastructure (already working): a deterministic 8-dim embedding from the mean of
    each colour channel and a hash of the frame, so equal frames embed equally."""

    def embed(self, frames: list[Frame]) -> NDArray[np.float32]:
        rows = []
        for f in frames:
            means = f.reshape(-1, 3).mean(axis=0)
            h = hashlib.sha256(f.tobytes()).digest()[:5]
            rows.append([*means, *(b / 255 for b in h)])
        return np.asarray(rows, dtype=np.float32)


class ClipEmbedder:
    """Real CLIP image embedder (`gpu` extra, lazy imports, model download = network)."""

    def __init__(self, model_id: str, revision: str) -> None:
        raise NotImplementedError

    def embed(self, frames: list[Frame]) -> NDArray[np.float32]:
        raise NotImplementedError


def neighbour_similarity(frames: list[Frame], embedder: FrameEmbedder) -> list[float]:
    """Cosine similarity of every pair of adjacent frames: `len(frames) - 1` values.

    Raises `ValueError` for fewer than two frames.
    """
    raise NotImplementedError


def consistency_score(frames: list[Frame], embedder: FrameEmbedder) -> float:
    """The mean of `neighbour_similarity`; a drop in the minimum signals flicker."""
    raise NotImplementedError
