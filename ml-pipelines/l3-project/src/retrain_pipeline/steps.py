"""Pipeline steps. Each is a pure-ish function of its inputs so it can be cached and rerun alone."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from retrain_pipeline.config import PipelineConfig, RetryConfig
from retrain_pipeline.models import DateRange, EvalReport, Model, RawRow
from retrain_pipeline.protocols import DataSource


def ingest(
    source: DataSource,
    window: DateRange,
    retry: RetryConfig,
    sleep: Callable[[float], None],
) -> list[RawRow]:
    """Fetch rows for `window`, retrying `TransientError` up to `retry.attempts` times with
    `retry.backoff_seconds` growth, calling `sleep` between attempts (injected so tests do not
    wait). Other errors propagate at once. After the last failed attempt re-raise the last error.
    Same window and same source data produce the same rows in the same order."""
    raise NotImplementedError


def validate(rows: Sequence[RawRow], config: PipelineConfig) -> None:
    """Check the data and raise `ValidationFailed` listing every violation (not only the first):
    fewer than `config.min_rows` rows, missing required columns, null labels, duplicate
    `entity_id`, events outside `config.window`. Returns None when the data is fine."""
    raise NotImplementedError


def train(rows: Sequence[RawRow], seed: int) -> Model:
    """Fit `features.fit_feature_params` on `rows`, build the matrix with `features.build_matrix`
    and train a model that carries those params as `feature_params`. Deterministic for a fixed
    `seed` and identical rows. scikit-learn is in the `ml` extra: import it inside this function
    (tests for it are marked `heavy`)."""
    raise NotImplementedError


def evaluate(model: Model, eval_rows: Sequence[RawRow], model_version: str) -> EvalReport:
    """Score `eval_rows` and return the overall metric plus one `SegmentMetric` per `segment`
    value. The eval set is fixed: callers pass the same rows for candidate and champion."""
    raise NotImplementedError


def content_hash(*parts: object) -> str:
    """Stable hex digest of the inputs of a step (data, params, code version), used as the cache
    key. Equal inputs give equal hashes across processes; any change gives a different hash."""
    raise NotImplementedError
