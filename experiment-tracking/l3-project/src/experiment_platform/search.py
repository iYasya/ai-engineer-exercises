"""Criterion 3: a hyperparameter search of 30+ trials, each trial a nested MLflow run."""

from __future__ import annotations

from pathlib import Path

from mlflow import MlflowClient

from experiment_platform.models import DataRef, SearchResult, TrainConfig


def run_search(
    client: MlflowClient,
    experiment: str,
    base: TrainConfig,
    data: DataRef,
    repo: Path,
    *,
    n_trials: int = 30,
    seed: int = 0,
) -> SearchResult:
    """Optuna study (TPE sampler seeded with `seed`, `MedianPruner`) maximising held-out roc_auc.

    One parent run for the study and one nested run per trial through `run_tracked`, whose
    `on_stage` callback calls `trial.report(value, stage)` and raises `optuna.TrialPruned` when
    `trial.should_prune()`; pruned trials keep their run with a `pruned` tag. Search space covers
    at least `n_estimators`, `max_depth` and `learning_rate`. Raises `ValueError` if
    `n_trials < 30`.
    """
    raise NotImplementedError


def best_trial_config(client: MlflowClient, parent_run_id: str, base: TrainConfig) -> TrainConfig:
    """Rebuild the `TrainConfig` of the best trial from the logged params of its nested run only
    (not from the in-memory study), so that retraining it reproduces the logged metric."""
    raise NotImplementedError
