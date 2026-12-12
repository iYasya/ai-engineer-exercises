"""The model pipelines and their persistence: preprocessing + estimator are ONE artifact."""

from __future__ import annotations

from pathlib import Path

from sklearn.pipeline import Pipeline

from churn_scoring.models import ColumnSpec


def build_model_pipeline(spec: ColumnSpec) -> Pipeline:
    """Unfitted `Pipeline([("prep", ...), ("model", ...)])` with a gradient boosting classifier
    (`HistGradientBoostingClassifier`, early stopping on). `predict_proba` on raw rows (a
    DataFrame with `spec.features`) must work with no manual preprocessing."""
    raise NotImplementedError


def build_baseline_pipeline(spec: ColumnSpec) -> Pipeline:
    """Unfitted `Pipeline` with the same kind of preprocessing and a `LogisticRegression`
    (scaled numerics, so it converges). This is the model the boosted model must beat."""
    raise NotImplementedError


def save_artifact(pipeline: Pipeline, path: Path) -> None:
    """Persist the fitted pipeline as a single file (e.g. `joblib.dump`) and create parent dirs.

    Raises `ValueError` if `pipeline` is not fitted (so an untrained artifact is never saved).
    """
    raise NotImplementedError


def load_artifact(path: Path) -> Pipeline:
    """Load a pipeline written by `save_artifact`. Raises `FileNotFoundError` if missing.
    Only load files you wrote yourself: joblib/pickle executes code on load."""
    raise NotImplementedError
