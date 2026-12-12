"""OpenLineage events for pipeline steps, behind a small Protocol."""

from __future__ import annotations

import enum
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Protocol


class EventType(enum.StrEnum):
    START = "START"
    COMPLETE = "COMPLETE"
    FAIL = "FAIL"


@dataclass(frozen=True)
class DatasetRef:
    namespace: str
    name: str  # e.g. "kb.documents_raw", "kb.chunks", "kb.embeddings" (the index table)


@dataclass(frozen=True)
class LineageEvent:
    event_type: EventType
    event_time: datetime
    run_id: str
    job_name: str  # the pipeline step, e.g. "parse_documents"
    inputs: tuple[DatasetRef, ...] = ()
    outputs: tuple[DatasetRef, ...] = ()


class LineageSink(Protocol):
    """Where events go. The real one posts OpenLineage JSON to Marquez (`integration`)."""

    def emit(self, event: LineageEvent) -> None: ...


def to_openlineage(event: LineageEvent, *, job_namespace: str, producer: str) -> dict[str, Any]:
    """The OpenLineage `RunEvent` JSON for `event`: `eventType`, `eventTime` (ISO 8601 with
    offset), `run.runId` (a UUID), `job.{namespace,name}`, `inputs`/`outputs` as
    `{namespace, name}`, `producer` and `schemaURL`. Raises `ValueError` for a naive time."""
    raise NotImplementedError


class MarquezLineage:
    """The real `LineageSink`: POSTs `to_openlineage(event)` to `{base_url}/api/v1/lineage`
    (stdlib `urllib.request` is enough; `integration` only). Raises on a non-2xx answer;
    `StepRun` decides whether that breaks the step."""

    def __init__(self, base_url: str, job_namespace: str, producer: str) -> None:
        self.base_url = base_url
        self.job_namespace = job_namespace
        self.producer = producer

    def emit(self, event: LineageEvent) -> None:
        raise NotImplementedError


class InMemoryLineage:
    """Working fake: keeps events and answers graph questions from them."""

    def __init__(self) -> None:
        self.events: list[LineageEvent] = []

    def emit(self, event: LineageEvent) -> None:
        self.events.append(event)

    def downstream(self, source: DatasetRef) -> set[DatasetRef]:
        """All datasets reachable from `source` through COMPLETE events (inputs -> outputs).
        Must terminate on cycles."""
        raise NotImplementedError


class StepRun:
    """Wraps one pipeline step: START on enter, COMPLETE on a clean exit, FAIL on an exception
    (which is re-raised). A sink error must not break the step; decide what to do with it."""

    def __init__(
        self,
        sink: LineageSink,
        now: Callable[[], datetime],
        run_id: str,
        job_name: str,
        inputs: Sequence[DatasetRef],
        outputs: Sequence[DatasetRef],
    ) -> None:
        raise NotImplementedError

    def __enter__(self) -> StepRun:
        raise NotImplementedError

    def __exit__(self, *exc: object) -> None:
        raise NotImplementedError


def lineage_path(
    events: Sequence[LineageEvent], source: DatasetRef, target: DatasetRef
) -> list[str]:
    """Job names on one path from `source` to `target` (e.g. parse -> chunk -> publish), or `[]`
    when the target is not downstream. This is what the Marquez graph must show."""
    raise NotImplementedError
