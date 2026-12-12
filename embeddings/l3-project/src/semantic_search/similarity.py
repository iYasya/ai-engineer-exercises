"""Cosine similarity and top-k, by hand in NumPy (no sklearn, no sentence-transformers here)."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

Matrix = NDArray[np.floating]


def cosine_similarity(query: Matrix, matrix: Matrix) -> NDArray[np.float32]:
    """Scores of one `(d,)` query against `(n, d)` rows; shape `(n,)`, values in `[-1, 1]`.

    Must not assume the inputs are normalised. A zero vector scores 0 against everything.
    Shape mismatch raises `ValueError`.
    """
    raise NotImplementedError


def top_k(scores: NDArray[np.float32], k: int) -> list[int]:
    """Indices of the `k` highest scores, best first; ties break by lower index.

    `k` larger than `len(scores)` returns all; `k <= 0` raises `ValueError`.
    """
    raise NotImplementedError
