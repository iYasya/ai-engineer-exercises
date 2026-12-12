from __future__ import annotations

from typing import TYPE_CHECKING

from retrain_pipeline.models import Model

if TYPE_CHECKING:
    from fastapi import FastAPI


def create_app(model: Model, model_version: str) -> FastAPI:
    """FastAPI app with `POST /predict`. The body is a list of raw rows (same shape as the
    training input); the response is `{"model_version": ..., "scores": [...]}` in order.
    Features must come from `features.build_matrix(rows, model.feature_params)`, never from code
    duplicated in the endpoint. Invalid rows return 422 naming the field. Import `fastapi` inside
    the function."""
    raise NotImplementedError
