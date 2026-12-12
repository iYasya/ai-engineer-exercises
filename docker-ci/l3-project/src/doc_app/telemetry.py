"""Request-id propagation, JSON logging and Prometheus metrics hooks.

One request id travels from the API through the queued job into the worker: the API takes it from
`X-Request-ID` (or makes one), puts it on the `IngestJob`, and the worker binds it again, so every
JSON log line of one upload carries the same `request_id`.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

from doc_app.models import LlmUsage

request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)


def configure_logging(level: str) -> None:
    """Switch the root logger to one JSON object per line (timestamp, level, message, and
    `request_id` from `request_id_var` when one is bound). Idempotent."""
    raise NotImplementedError


def new_request_id() -> str:
    """A fresh random request id (used when the caller sent no `X-Request-ID`)."""
    raise NotImplementedError


@contextmanager
def bind_request_id(request_id: str) -> Iterator[None]:
    """`with bind_request_id(job.request_id):` makes the id current for logs and for
    `current_request_id()` (set on enter, reset on exit, also on an exception)."""
    raise NotImplementedError
    yield  # pragma: no cover - makes this a generator for `contextmanager`


def current_request_id() -> str | None:
    """The bound request id, or `None` outside a request or job."""
    raise NotImplementedError


def record_llm_call(model: str, usage: LlmUsage, *, ok: bool) -> None:
    """Record a latency histogram, input/output token counters and a cost counter on the
    `prometheus_client` registry, labelled by `model` and `ok`. Must not include prompt text or
    secrets in any label."""
    raise NotImplementedError


def start_metrics_server(port: int) -> None:
    """Serve the registry on `port` from the worker process (`prometheus_client.start_http_server`),
    because the LLM calls happen in the worker. The API and the worker are separate processes with
    separate registries, so the LLM metrics are on the worker's metrics port; the API's `/metrics`
    shows only the API process's own metrics."""
    raise NotImplementedError
