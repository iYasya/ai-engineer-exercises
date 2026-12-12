"""Durable state: the run is saved after every step and loaded by `run_id` after a restart."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from research_system.models import RunState


class RunStore(Protocol):
    async def save(self, state: RunState) -> None:
        """Persist the full state atomically; a crash mid-save must not corrupt the previous
        saved state. Saving the same state twice is harmless."""
        ...

    async def load(self, run_id: str) -> RunState | None:
        """The latest saved state, or None for an unknown run."""
        ...

    async def unfinished(self) -> list[str]:
        """Run ids whose status is RUNNING or AWAITING_APPROVAL, oldest first."""
        ...


class InMemoryRunStore:
    """Working reference for unit tests (round-trips through JSON, like a real store).
    `fail_next_save` simulates a crash right before a save."""

    def __init__(self) -> None:
        self._rows: dict[str, str] = {}
        self.fail_next_save = False

    async def save(self, state: RunState) -> None:
        if self.fail_next_save:
            self.fail_next_save = False
            raise OSError("simulated crash before save")
        self._rows[state.run_id] = state.model_dump_json()

    async def load(self, run_id: str) -> RunState | None:
        raw = self._rows.get(run_id)
        return None if raw is None else RunState.model_validate_json(raw)

    async def unfinished(self) -> list[str]:
        states = [RunState.model_validate_json(raw) for raw in self._rows.values()]
        return [s.run_id for s in states if s.status in {"running", "awaiting_approval"}]


class SqliteRunStore:
    """Survives a process restart (stdlib `sqlite3`, no Docker). Implement every method; the
    schema (one row per run, upserted) is created lazily and idempotently."""

    def __init__(self, path: Path) -> None:
        self.path = path

    async def save(self, state: RunState) -> None:
        raise NotImplementedError

    async def load(self, run_id: str) -> RunState | None:
        raise NotImplementedError

    async def unfinished(self) -> list[str]:
        raise NotImplementedError
