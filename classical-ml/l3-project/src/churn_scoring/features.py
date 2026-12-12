"""Preprocessing: one `ColumnTransformer` that is part of the model pipeline."""

from __future__ import annotations

from sklearn.compose import ColumnTransformer

from churn_scoring.models import ColumnSpec


def build_preprocessor(spec: ColumnSpec) -> ColumnTransformer:
    """Return an unfitted `ColumnTransformer` over `spec.features`.

    Branches: numeric -> imputer (+ scaler where the model needs it); categorical -> imputer +
    `OneHotEncoder(handle_unknown="ignore")`; high-cardinality -> `TargetEncoder` (it uses
    internal cross-fitting inside `fit_transform`, so it is only safe *inside* the pipeline).
    The `id_like` columns are inputs to the pipeline but you decide here what happens to them
    (the project asks you to show they get no real importance); do not silently drop them.
    Must not fail on a category unseen at fit time, and must keep column names available through
    `get_feature_names_out`.
    """
    raise NotImplementedError
