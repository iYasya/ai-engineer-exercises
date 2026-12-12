"""Checkpoints: everything needed to continue a run or to run inference."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tabular_classifier.models import EpochMetrics


@dataclass(frozen=True)
class Checkpoint:
    """What `save_checkpoint` writes and `load_checkpoint` returns.

    The file must contain only tensors and plain Python containers (dict, list, tuple, int, float,
    str, None), because it is read back with `weights_only=True`: store the model and optimizer
    `state_dict`s, the epoch, the seed, history as plain dicts, the RNG states, and the
    preprocessing (feature names, mean, std) and architecture arguments that inference needs.

    NumPy objects are NOT allowed: `weights_only=True` refuses a NumPy array (such as
    `Splits.mean`/`Splits.std`) and `np.random.get_state()`. Convert arrays to tensors or lists,
    and NumPy's RNG state to plain values (or a tensor), before saving.
    """

    epoch: int  # number of completed epochs
    seed: int  # `config.seed` of the run (the project lists it in the checkpoint)
    model_state: dict[str, Any]
    optimizer_state: dict[str, Any]
    history: list[EpochMetrics]
    rng_state: dict[str, Any]
    architecture: dict[str, Any]
    preprocessing: dict[str, Any]


def save_checkpoint(checkpoint: Checkpoint, path: Path) -> None:
    """Write atomically (temp file + rename), so a crash mid-write never leaves a corrupt file at
    `path`. Creates parent folders."""
    raise NotImplementedError


def load_checkpoint(path: Path, map_location: str = "cpu") -> Checkpoint:
    """Read a checkpoint with `torch.load(..., weights_only=True)`.

    Raises `FileNotFoundError` for a missing file and `ValueError` for a file that is not a valid
    checkpoint (missing keys, or content `weights_only` refuses to unpickle).
    """
    raise NotImplementedError
