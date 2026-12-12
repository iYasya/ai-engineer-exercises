"""Fixtures: a deterministic fake backend and an in-memory Hub. No network, no torch."""

from __future__ import annotations

import math
from collections.abc import Sequence
from pathlib import Path

import pytest

from ticket_classifier.config import TrainConfig
from ticket_classifier.hub import FakeHub

LABELS = ["billing", "bug", "feature_request"]


class KeywordBackend:
    """A `SequenceClassifier` driven by keywords, independent of batch composition."""

    def __init__(self, labels: Sequence[str] = LABELS) -> None:
        self.labels = list(labels)
        self.calls: list[list[str]] = []

    def predict_proba(self, texts: Sequence[str]) -> list[list[float]]:
        self.calls.append(list(texts))
        rows: list[list[float]] = []
        for text in texts:
            scores = [2.0 if label.split("_")[0] in text.lower() else 0.0 for label in self.labels]
            exp = [math.exp(s) for s in scores]
            rows.append([e / sum(exp) for e in exp])
        return rows


@pytest.fixture
def backend() -> KeywordBackend:
    return KeywordBackend()


@pytest.fixture
def hub(tmp_path: Path) -> FakeHub:
    return FakeHub(tmp_path / "hub-cache")


@pytest.fixture
def config(tmp_path: Path) -> TrainConfig:
    return TrainConfig(
        base_model="distilbert/distilbert-base-uncased",
        base_model_revision="a" * 40,
        dataset_id="acme/tickets",
        dataset_revision="b" * 40,
        labels=LABELS,
        max_length=128,
        seed=42,
        learning_rate=2e-5,
        num_epochs=1,
        batch_size=8,
        output_dir=tmp_path / "out",
    )


@pytest.fixture
def model_dir(tmp_path: Path) -> Path:
    folder = tmp_path / "model"
    folder.mkdir()
    (folder / "config.json").write_text("{}")
    (folder / "model.safetensors").write_bytes(b"weights")
    return folder
