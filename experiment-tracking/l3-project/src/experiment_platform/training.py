"""Training of the model that every run and every trial tracks."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from sklearn.pipeline import Pipeline

from experiment_platform.data import Dataset
from experiment_platform.models import Metrics, TrainConfig


@dataclass(frozen=True, slots=True)
class TrainedModel:
    pipeline: Pipeline
    metrics: Metrics  # at least "accuracy" and "roc_auc" on the held-out split


# (stage, held-out roc_auc after that boosting stage) -> None. May raise `optuna.TrialPruned`
# to stop training early; that is how the search reports intermediate values to `MedianPruner`.
StageCallback = Callable[[int, float], None]


def train(
    config: TrainConfig, dataset: Dataset, *, on_stage: StageCallback | None = None
) -> TrainedModel:
    """Fit a `Pipeline` (scaler plus `GradientBoostingClassifier`) and evaluate it on a held-out
    split.

    With `on_stage`, call it once per boosting stage, in order, with the 1-based stage number and
    the held-out roc_auc of the model truncated to that stage; an exception it raises propagates
    unchanged. The simple way: after `fit`, iterate
    `pipeline[-1].staged_predict_proba(pipeline[:-1].transform(X_heldout))`. Note that inside a
    `monitor` fit callback `predict_proba` does not work yet (later entries of `estimators_` are
    still unfitted); to prune during `fit` you must sum the per-stage tree outputs yourself.

    Fully deterministic: the same `config` and `dataset` give identical metrics, which is what
    makes reproduction within a tolerance possible. Split and model both use `config.seed`.
    """
    raise NotImplementedError
