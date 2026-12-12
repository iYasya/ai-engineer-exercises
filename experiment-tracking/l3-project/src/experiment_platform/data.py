"""Seeded synthetic tabular data so nothing needs a download. Working test infrastructure."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from sklearn.datasets import make_classification


@dataclass(frozen=True, slots=True)
class Dataset:
    X: NDArray[np.float64]
    y: NDArray[np.int64]


def make_dataset(seed: int = 0, n_rows: int = 600) -> Dataset:
    X, y = make_classification(
        n_samples=n_rows, n_features=8, n_informative=4, flip_y=0.05, random_state=seed
    )
    return Dataset(X=X.astype(np.float64), y=y.astype(np.int64))


def write_dataset(dataset: Dataset, path: Path) -> None:
    """Write `dataset` as CSV: feature columns first, label last. `%.17g` round-trips float64
    exactly, so a run trained on the in-memory data and a rerun from the file see equal values."""
    path.parent.mkdir(parents=True, exist_ok=True)
    table = np.column_stack([dataset.X, dataset.y])
    np.savetxt(path, table, delimiter=",", fmt="%.17g")


def read_dataset(path: Path) -> Dataset:
    table = np.loadtxt(path, delimiter=",", ndmin=2)
    return Dataset(X=table[:, :-1].astype(np.float64), y=table[:, -1].astype(np.int64))
