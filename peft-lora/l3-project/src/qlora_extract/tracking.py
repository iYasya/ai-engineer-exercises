"""Experiment tracker behind a Protocol. Use MLflow, W&B or anything else in the real run."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol


class ExperimentTracker(Protocol):
    """What the project needs from a tracker: hyperparameters, curves, files."""

    def log_params(self, params: dict[str, str | int | float | bool]) -> None: ...

    def log_metric(self, name: str, value: float, step: int) -> None: ...

    def log_artifact(self, path: Path) -> None: ...


@dataclass
class FakeTracker:
    """In-memory tracker for tests (test infrastructure, already working)."""

    params: dict[str, str | int | float | bool] = field(default_factory=dict)
    metrics: dict[str, list[tuple[int, float]]] = field(default_factory=dict)
    artifacts: list[Path] = field(default_factory=list)

    def log_params(self, params: dict[str, str | int | float | bool]) -> None:
        self.params.update(params)

    def log_metric(self, name: str, value: float, step: int) -> None:
        self.metrics.setdefault(name, []).append((step, value))

    def log_artifact(self, path: Path) -> None:
        self.artifacts.append(path)
