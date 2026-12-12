"""OpenTelemetry tracing, metrics and structured logging hooks."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager

from opentelemetry.trace import Span

from doc_app.models import LlmUsage


def configure_logging(level: str) -> None:
    """Switch the root logger to one JSON object per line (timestamp, level, message, and
    `trace_id` when a span is active). Idempotent."""
    raise NotImplementedError


def configure_telemetry(service_name: str, otlp_endpoint: str | None) -> None:
    """Install `opentelemetry.sdk` tracer and meter providers. With `otlp_endpoint=None` spans
    and metrics stay in-process (no exporter, no network), so tests and a bare laptop work."""
    raise NotImplementedError


def span(name: str, **attributes: str | int | float) -> AbstractContextManager[Span]:
    """Start a span named `name` as a child of the current one."""
    raise NotImplementedError


def inject_trace_context() -> dict[str, str]:
    """W3C trace headers for the current span, to put on an `IngestJob`."""
    raise NotImplementedError


@contextmanager
def extract_trace_context(carrier: dict[str, str]) -> Iterator[None]:
    """`with extract_trace_context(job.trace_context):` makes the carried W3C context current
    (attach on enter, detach on exit), so a worker span opened inside is a child of the API
    request span. An empty or invalid carrier starts a new trace instead of failing."""
    raise NotImplementedError
    yield  # pragma: no cover - makes this a generator for `contextmanager`


def record_llm_call(model: str, usage: LlmUsage, *, ok: bool) -> None:
    """Record latency histogram, input/output token counters and cost counter, labelled by
    `model` and `ok`. Must not include prompt text or secrets in any attribute."""
    raise NotImplementedError
