"""Deterministic fakes: no network, no database, no sleeping."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime

import pytest

from retrain_pipeline.errors import TransientError
from retrain_pipeline.models import (
    DateRange,
    FeatureParams,
    FeatureVector,
    Model,
    Prediction,
    RawRow,
)


class ScriptedModel:
    """Scores each vector as the sum of its features: deterministic and dependency free."""

    def __init__(self, feature_params: FeatureParams | None = None) -> None:
        self._feature_params = feature_params or FeatureParams()

    @property
    def feature_params(self) -> FeatureParams:
        return self._feature_params

    def predict(self, features: Sequence[FeatureVector]) -> list[float]:
        return [float(sum(f)) for f in features]


class FakeSource:
    """Returns `rows` filtered by window; the first `fail_times` calls raise `TransientError`.
    `ingested_at` may be a `date` or a `datetime` (compared by its date); other rows are dropped."""

    def __init__(self, rows: list[RawRow], fail_times: int = 0) -> None:
        self.rows = rows
        self.fail_times = fail_times
        self.calls = 0

    def fetch(self, window: DateRange) -> list[RawRow]:
        self.calls += 1
        if self.calls <= self.fail_times:
            raise TransientError("scripted failure")
        return [r for r in self.rows if (d := _ingested_date(r)) and window.start <= d < window.end]


def _ingested_date(row: RawRow) -> date | None:
    value = row.get("ingested_at")
    if isinstance(value, datetime):
        return value.date()
    return value if isinstance(value, date) else None


class InMemoryRegistry:
    def __init__(self) -> None:
        self.models: dict[str, Model] = {}
        self.metrics: dict[str, dict[str, float]] = {}
        self.aliases: dict[str, str] = {}

    def register(self, model: Model, version: str, metrics: dict[str, float]) -> str:
        self.models.setdefault(version, model)
        self.metrics.setdefault(version, metrics)
        return version

    def get_by_alias(self, alias: str) -> tuple[str, Model] | None:
        version = self.aliases.get(alias)
        return None if version is None else (version, self.models[version])

    def set_alias(self, alias: str, version: str) -> None:
        if version not in self.models:
            raise KeyError(version)
        self.aliases[alias] = version


class InMemoryStepStore:
    """Index `(step, input_hash) -> ref` plus `ref -> output`; the ref is `"<step>/<hash>"`."""

    def __init__(self) -> None:
        self.data: dict[tuple[str, str], str] = {}
        self.outputs: dict[str, object] = {}

    def get(self, step: str, input_hash: str) -> str | None:
        return self.data.get((step, input_hash))

    def put(self, step: str, input_hash: str, output: object) -> str:
        ref = f"{step}/{input_hash}"
        self.outputs[ref] = output
        self.data[(step, input_hash)] = ref
        return ref

    def load(self, output_ref: str) -> object:
        return self.outputs[output_ref]


def scripted_train(rows: Sequence[RawRow], seed: int) -> Model:
    """A `train_fn` for `run_pipeline` that needs no `ml` extra: ignores the rows and the seed."""
    return ScriptedModel()


class InMemoryPredictionStore:
    """Keyed by `(entity_id, score_date)`, like the unique constraint in `sql/predictions.sql`."""

    def __init__(self, entities: dict[date, list[RawRow]]) -> None:
        self.entities = entities
        self.rows: dict[tuple[str, date], Prediction] = {}

    def read_entities(self, score_date: date) -> list[RawRow]:
        return list(self.entities.get(score_date, []))

    def upsert(self, predictions: Sequence[Prediction]) -> int:
        for p in predictions:
            self.rows[(p.entity_id, p.score_date)] = p
        return len(predictions)


@pytest.fixture
def model() -> ScriptedModel:
    return ScriptedModel()


@pytest.fixture
def registry() -> InMemoryRegistry:
    return InMemoryRegistry()


@pytest.fixture
def step_store() -> InMemoryStepStore:
    return InMemoryStepStore()


@pytest.fixture
def sleeps() -> list[float]:
    return []
