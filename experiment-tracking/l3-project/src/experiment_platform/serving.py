"""Criterion 4: serving resolves the model by alias only; switching the alias switches the model."""

from __future__ import annotations

from typing import Any

import numpy as np
from mlflow import MlflowClient
from numpy.typing import NDArray

from experiment_platform.registry import CHAMPION


def model_uri(model_name: str, alias: str = CHAMPION) -> str:
    """`models:/<name>@<alias>`. Never contains a version number."""
    raise NotImplementedError


class AliasModelServer:
    """Loads the model behind an alias and serves predictions without a restart or code deploy."""

    def __init__(self, client: MlflowClient, model_name: str, alias: str = CHAMPION) -> None:
        self._client = client
        self._model_name = model_name
        self._alias = alias
        self._loaded_version: str | None = None
        self._model: Any = None

    @property
    def loaded_version(self) -> str | None:
        return self._loaded_version

    def predict(self, rows: NDArray[np.float64]) -> NDArray[np.int64]:
        """Predict class labels. Before predicting, checks which version the alias points to and
        reloads only when it changed. Raises `LookupError` if the alias does not exist; keeps
        serving the previously loaded version if the registry is temporarily unreachable."""
        raise NotImplementedError
