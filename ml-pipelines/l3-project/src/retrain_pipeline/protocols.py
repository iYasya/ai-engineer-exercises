"""Ports for everything external. The real adapters (PostgreSQL, a model registry, S3) are
`integration`; tests use the in-memory fakes in `tests/conftest.py`."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from typing import Protocol

from retrain_pipeline.models import DateRange, Model, Prediction, RawRow


class DataSource(Protocol):
    def fetch(self, window: DateRange) -> list[RawRow]:
        """Raw rows whose event date is inside `window`. May raise `TransientError`."""
        ...


class ModelRegistry(Protocol):
    def register(self, model: Model, version: str, metrics: dict[str, float]) -> str:
        """Store `model` under `version` and return that version. Registering an existing
        version again is a no-op (idempotent)."""
        ...

    def get_by_alias(self, alias: str) -> tuple[str, Model] | None:
        """`(version, model)` behind an alias such as `champion`, or None if unset."""
        ...

    def set_alias(self, alias: str, version: str) -> None: ...


class StepStore(Protocol):
    """Keeps step outputs by `(step, input_hash)` so an unchanged step is skipped and a step run
    on its own (`run_pipeline(only=...)`) can load the outputs of the steps before it."""

    def get(self, step: str, input_hash: str) -> str | None:
        """Output reference of an earlier identical run, or None."""
        ...

    def put(self, step: str, input_hash: str, output: object) -> str:
        """Persist `output` (rows, a model, a report) and index it under `(step, input_hash)`;
        return its reference. Putting the same key again replaces the entry."""
        ...

    def load(self, output_ref: str) -> object:
        """The output stored under a reference returned by `put`; `KeyError` if unknown."""
        ...


class PredictionStore(Protocol):
    def read_entities(self, score_date: date) -> list[RawRow]:
        """Rows to score for `score_date`."""
        ...

    def upsert(self, predictions: Sequence[Prediction]) -> int:
        """Insert or update by `(entity_id, score_date)`; return the number of rows written."""
        ...
