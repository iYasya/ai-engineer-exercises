"""Device selection and seeding: the only place that knows which hardware is in use."""

from __future__ import annotations

import torch

from tabular_classifier.config import DeviceName


def resolve_device(name: DeviceName) -> torch.device:
    """Map a config value to a `torch.device`.

    `"auto"` prefers cuda, then mps, then cpu. An explicit name that is not available
    (e.g. `"cuda"` on a machine without a GPU) raises `RuntimeError` instead of silently falling
    back to the CPU.
    """
    raise NotImplementedError


def seed_everything(seed: int) -> None:
    """Seed Python's `random`, NumPy and torch (CPU and, when present, CUDA) so that two calls
    with the same seed make the following computation repeat exactly."""
    raise NotImplementedError
