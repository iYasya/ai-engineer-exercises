"""Criterion 2: retrain any registered model version from its logged information."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from mlflow import MlflowClient

from experiment_platform.models import ReproductionReport


class DataResolver(Protocol):
    """Gives back the dataset file for a logged data version (real one: `dvc checkout`)."""

    def checkout(self, data_version: str) -> Path:
        """Return the path of the dataset at `data_version`. Raise `LookupError` if unknown."""
        ...


def reproduce_version(
    client: MlflowClient,
    resolver: DataResolver,
    model_name: str,
    version: str,
    repo: Path,
    *,
    tolerance: float = 0.001,
) -> ReproductionReport:
    """Retrain registered `model_name` `version` using only what its source run logged.

    Reads the run's params (rebuilding a `TrainConfig`), its data version tag (resolved through
    `resolver`) and compares the retrained metrics with the logged ones (each deviation must be
    within `tolerance`, 0.001 by default). Does not log into the original run. Warns (does not
    fail) if the logged git commit differs from `repo`'s HEAD.
    Raises `LookupError` for an unknown version or a run missing required tags.
    """
    raise NotImplementedError
