"""Working fixtures. `dataset_csv` writes a small deterministic, separable CSV (no network);
`config` points a `TrainConfig` at it with a temporary checkpoint folder, on the CPU."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pandas as pd
import pytest
from sklearn.datasets import make_classification

from tabular_classifier.config import TrainConfig


@pytest.fixture
def dataset_csv(tmp_path: Path) -> Path:
    features, labels = make_classification(
        n_samples=300,
        n_features=6,
        n_informative=4,
        n_redundant=0,
        n_classes=3,
        n_clusters_per_class=1,
        class_sep=2.0,
        random_state=123,
    )
    frame = pd.DataFrame(features, columns=[f"f{i}" for i in range(6)])
    frame["label"] = labels
    path = tmp_path / "dataset.csv"
    frame.to_csv(path, index=False)
    return path


@pytest.fixture
def config(dataset_csv: Path, tmp_path: Path) -> TrainConfig:
    return replace(
        TrainConfig(data_path=dataset_csv),
        epochs=4,
        batch_size=32,
        device="cpu",
        checkpoint_dir=tmp_path / "checkpoints",
    )
