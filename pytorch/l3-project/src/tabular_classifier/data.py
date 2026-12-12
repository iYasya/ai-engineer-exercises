"""Tabular CSV -> stratified splits -> `Dataset` and `DataLoader`s."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
import torch
from torch.utils.data import DataLoader, Dataset

from tabular_classifier.config import TrainConfig


class TabularDataset(Dataset[tuple[torch.Tensor, torch.Tensor]]):
    """Features as float32 `(n, n_features)`, labels as int64 `(n,)`.

    `__getitem__(i)` returns `(features_row, label)`. Must not depend on the device.
    """

    def __init__(self, features: npt.NDArray[np.float32], labels: npt.NDArray[np.int64]) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def __getitem__(self, index: int) -> tuple[torch.Tensor, torch.Tensor]:
        raise NotImplementedError


@dataclass(frozen=True)
class Splits:
    train: TabularDataset
    val: TabularDataset
    test: TabularDataset
    feature_names: list[str]
    mean: npt.NDArray[np.float32]  # fitted on train only
    std: npt.NDArray[np.float32]  # fitted on train only, never 0

    @property
    def n_classes(self) -> int:
        raise NotImplementedError


def load_splits(config: TrainConfig) -> Splits:
    """Read the CSV, split stratified into train/val/test from `config.seed`, standardise the
    features with the mean and std of the train part only (no test statistics leak in).

    Raises `FileNotFoundError` for a missing file and `ValueError` when the target column is
    missing, a feature column is non-numeric or contains NaN, or a class has too few rows to be
    split three ways. Same file and same seed give identical splits.
    """
    raise NotImplementedError


def make_loader(
    dataset: TabularDataset,
    config: TrainConfig,
    *,
    shuffle: bool,
    generator_seed: int,
) -> DataLoader[tuple[torch.Tensor, torch.Tensor]]:
    """A `DataLoader` with `config.batch_size` and `config.num_workers`.

    Shuffling must be driven by a `torch.Generator` seeded with `generator_seed`, so the batch
    order is reproducible and a resumed run can recreate the order of any epoch.
    """
    raise NotImplementedError
