"""Experiment configuration: one TOML file drives training on CPU and GPU alike."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

DeviceName = Literal["auto", "cpu", "cuda", "mps"]


@dataclass(frozen=True)
class TrainConfig:
    """Everything a run depends on. Nothing in the code may hard-code a device or a seed.

    `data_path` is a CSV with numeric feature columns and one integer class column `target_column`.
    `test_size` and `val_size` are fractions of the whole file; the split is stratified and
    derived from `seed` only.
    """

    data_path: Path
    target_column: str = "label"
    hidden_sizes: tuple[int, ...] = (64, 32)
    dropout: float = 0.1
    learning_rate: float = 1e-3
    batch_size: int = 64
    epochs: int = 20
    seed: int = 0
    test_size: float = 0.2
    val_size: float = 0.2
    device: DeviceName = "auto"
    checkpoint_dir: Path = Path("checkpoints")
    num_workers: int = 0


def load_config(path: Path) -> TrainConfig:
    """Read a TOML file (use `tomllib`) into a `TrainConfig`.

    Relative `data_path` and `checkpoint_dir` are resolved against the config file's folder.
    Raises `FileNotFoundError` if the file is missing and `ValueError` for an unknown key, a wrong
    type or an out-of-range value (fractions not in (0, 1), `epochs < 1`,
    `val_size + test_size >= 1`).
    """
    raise NotImplementedError
