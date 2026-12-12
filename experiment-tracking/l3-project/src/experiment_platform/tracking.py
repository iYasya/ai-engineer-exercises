"""Criterion 1: every run logs params, metrics, git commit, data version and environment."""

from __future__ import annotations

from pathlib import Path

from mlflow import MlflowClient

from experiment_platform.data import Dataset
from experiment_platform.models import DataRef, TrainConfig
from experiment_platform.training import StageCallback


def run_tracked(
    client: MlflowClient,
    experiment: str,
    config: TrainConfig,
    data: DataRef,
    dataset: Dataset,
    repo: Path,
    *,
    parent_run_id: str | None = None,
    on_stage: StageCallback | None = None,
) -> str:
    """Train with `config` and log everything needed to reproduce it; return the run id.

    Logs: every `TrainConfig` field as a param; the metrics from `training.train` (also per
    boosting stage as a `train_loss` series with `step`); tags `TAG_GIT_COMMIT`, `TAG_GIT_DIRTY`,
    `TAG_DATA_VERSION` (DVC hash, else file sha256), `TAG_DATA_PATH`, `TAG_ENVIRONMENT`; and the
    fitted pipeline as a model artifact with a signature and an input example. With
    `parent_run_id` the run is nested under that run. The run is ended as FAILED if training
    raises. Creates the experiment if it does not exist.

    `on_stage` is passed to `training.train`. If it raises `optuna.TrialPruned`, the run is tagged
    `pruned=true`, ended as KILLED (not FAILED) and the exception is re-raised to the caller.
    """
    raise NotImplementedError
