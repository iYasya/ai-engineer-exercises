"""Inference from a saved checkpoint."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path


def predict(checkpoint_path: Path, features: Mapping[str, float], device: str = "cpu") -> int:
    """Return the predicted class for one row.

    Loads the checkpoint with `weights_only=True` (via `load_checkpoint`), rebuilds the `MLP` from
    the stored architecture, applies the stored standardisation, runs in eval mode under
    `torch.no_grad()`. Raises `ValueError` if `features` lacks a column the model was trained on
    or has an extra one. The same checkpoint and input give the same class on CPU and GPU.
    """
    raise NotImplementedError
