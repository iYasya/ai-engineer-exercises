"""Emitting product events: sink protocol, an in-memory fake and the emitter stub."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime
from typing import Protocol

from ai_metrics.models import ProductEvent


class EventSink(Protocol):
    """Where events go (a warehouse table, an HTTP collector, PostHog...)."""

    def send(self, event: ProductEvent) -> None: ...


class InMemorySink:
    """Test infrastructure: keeps events in order. Works as is."""

    def __init__(self) -> None:
        self.events: list[ProductEvent] = []

    def send(self, event: ProductEvent) -> None:
        self.events.append(event)


class EventEmitter:
    """Backend-side emitter bound to one feature and one prompt/model version pair."""

    def __init__(
        self,
        sink: EventSink,
        *,
        feature: str,
        prompt_version: str,
        model_version: str,
        clock: Callable[[], datetime],
        id_factory: Callable[[], str],
    ) -> None:
        self._sink = sink
        self._feature = feature
        self._prompt_version = prompt_version
        self._model_version = model_version
        self._clock = clock
        self._id_factory = id_factory

    def suggestion_shown(
        self, *, user_id: str, segment: str, trace_id: str, suggestion_id: str
    ) -> ProductEvent:
        """Build `ai_suggestion_shown` with the bound feature and versions and send it.

        Raises ValueError when `trace_id` is empty: an event that cannot join a trace is a bug.
        Returns the event that was sent. The sink is called exactly once.
        """
        raise NotImplementedError

    def suggestion_decided(
        self,
        *,
        user_id: str,
        segment: str,
        trace_id: str,
        suggestion_id: str,
        ai_text: str,
        final_text: str | None,
    ) -> ProductEvent:
        """Emit the outcome of a suggestion.

        `final_text is None` -> `ai_suggestion_dismissed`; `final_text == ai_text` ->
        `ai_suggestion_accepted`; otherwise `ai_suggestion_edited` with both texts.
        Same ValueError rule for an empty `trace_id`.
        """
        raise NotImplementedError

    def task_completed(
        self,
        *,
        user_id: str,
        segment: str,
        trace_id: str,
        task_id: str,
        duration_seconds: float,
        used_ai: bool,
    ) -> ProductEvent:
        """Emit `task_completed`. Raises ValueError when `duration_seconds < 0`."""
        raise NotImplementedError


def parse_event(payload: dict[str, object]) -> ProductEvent:
    """Validate a raw JSON payload (what the frontend posts) into a typed event.

    Raises pydantic.ValidationError for an unknown `name`, missing `trace_id` or extra fields.
    """
    raise NotImplementedError
