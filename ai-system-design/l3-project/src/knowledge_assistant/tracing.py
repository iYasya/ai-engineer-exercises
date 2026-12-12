"""Spans from the API through the gateway to the LLM and the stores, tied by one trace id."""

from __future__ import annotations

from contextlib import AbstractContextManager
from dataclasses import dataclass, field
from typing import Protocol


@dataclass(slots=True)
class Span:
    trace_id: str
    span_id: str
    parent_id: str | None
    name: str  # "api.chat" | "gateway.complete" | "llm.call" | "vector.search" | "queue.job" ...
    tenant_id: str
    start_s: float
    end_s: float | None = None
    attributes: dict[str, str | int | float | bool] = field(default_factory=dict)
    error: str | None = None


class SpanSink(Protocol):
    def export(self, span: Span) -> None: ...


class Tracer:
    def __init__(self, sink: SpanSink) -> None:
        self._sink = sink

    def span(
        self, name: str, **attributes: str | int | float | bool
    ) -> AbstractContextManager[Span]:
        """Open a child of the current span (or a root span) tagged with the current tenant.

        On exit set `end_s` and export; if the body raised, record `error` and re-raise.
        The trace id is carried across async calls with a contextvar, and across the queue
        by `Tracer.inject` / `Tracer.extract`.
        """
        raise NotImplementedError

    def inject(self) -> dict[str, str]:
        """Return the current trace id and span id as a dict to store in a queue job."""
        raise NotImplementedError

    def extract(self, carrier: dict[str, str]) -> AbstractContextManager[None]:
        """Make the carrier's trace the parent of spans opened inside the `with` block."""
        raise NotImplementedError
