"""Append-only release log: who changed what and when."""

from __future__ import annotations

from datetime import datetime
from typing import Protocol

from llm_release.models import ReleaseEvent


class ReleaseLog(Protocol):
    def append(self, event: ReleaseEvent) -> None: ...

    def events(self) -> list[ReleaseEvent]:
        """Oldest first."""
        ...


class JsonlReleaseLog:
    """One JSON object per line in a file. Append-only: no method edits or deletes a line.
    `events()` skips nothing and raises on a corrupt line."""

    def __init__(self, path: str) -> None:
        raise NotImplementedError

    def append(self, event: ReleaseEvent) -> None:
        raise NotImplementedError

    def events(self) -> list[ReleaseEvent]:
        raise NotImplementedError


def who_changed(log: ReleaseLog, since: datetime) -> list[str]:
    """One line per event since `since`: `<iso time> <actor> <action> <detail>`."""
    raise NotImplementedError
