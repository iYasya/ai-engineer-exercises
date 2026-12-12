"""The trace id travels in message attributes (not in the body) from the API to every consumer."""

from __future__ import annotations

from collections.abc import Mapping
from contextvars import ContextVar

current_trace_id: ContextVar[str | None] = ContextVar("current_trace_id", default=None)


def new_trace_id() -> str:
    """A fresh trace id (hex string)."""
    raise NotImplementedError


def message_attributes(event_type: str, trace_id: str) -> dict[str, str]:
    """The string attributes to publish with an event: at least `event_type` (the SNS filter
    policy key) and `trace_id`."""
    raise NotImplementedError


def trace_id_from(attributes: Mapping[str, str]) -> str:
    """The trace id of a received message; a new one if the attribute is missing, so a consumer
    never fails because of tracing."""
    raise NotImplementedError
