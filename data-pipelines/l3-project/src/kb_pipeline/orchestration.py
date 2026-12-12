"""Orchestration logic that does not depend on Dagster or Airflow.

The Dagster assets (or Airflow DAG tasks) in `dagster_defs.py` should be thin wrappers around
these functions, so the behaviour is unit-testable without an orchestrator.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

from kb_pipeline.models import SourceRun
from kb_pipeline.sources import Source
from kb_pipeline.warehouse import Warehouse, WatermarkStore


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int = 3
    backoff_seconds: float = 0.0  # tests keep this 0; real runs use exponential backoff


def run_with_retries[T](
    fn: Callable[[], T],
    policy: RetryPolicy,
    sleep: Callable[[float], None],
) -> tuple[T, int]:
    """Call `fn` until it succeeds or `policy.max_attempts` is used up.

    Returns `(result, attempts_used)`. Retries only `SourceError`; any other exception propagates
    at once. After the last failed attempt re-raises the last `SourceError`. `sleep` is injected so
    tests do not wait; back off exponentially from `policy.backoff_seconds`.
    """
    raise NotImplementedError


def process_downstream(source: str, warehouse: Warehouse) -> int:
    """The downstream step for one source (chunk and embed in the real pipeline; here: count the
    source's rows and return it). Reads only `source`'s rows."""
    raise NotImplementedError


def run_pipeline(
    sources: Sequence[Source],
    warehouse: Warehouse,
    watermarks: WatermarkStore,
    policy: RetryPolicy = RetryPolicy(),
    sleep: Callable[[float], None] = lambda _seconds: None,
) -> list[SourceRun]:
    """Load every source incrementally with retries, then process each loaded source downstream.

    Sources are independent: if one still fails after its retries it gets a `FAILED` `SourceRun`
    (with `error` and `attempts`), its watermark stays put, and the other sources are loaded and
    processed as usual. A failed source has no downstream step (`downstream_processed == 0`).
    Returns one `SourceRun` per input source, in input order. Never raises for a source failure.
    """
    raise NotImplementedError
