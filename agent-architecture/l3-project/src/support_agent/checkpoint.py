"""Durable state. A run is saved after every node and loaded by `run_id` after a restart."""

from __future__ import annotations

from typing import Protocol

from support_agent.models import AgentState

SCHEMA_SQL = """
-- TODO: table(s) for checkpoints: run_id, step, state jsonb, created_at (one row per step or
-- upsert of the latest; decide and note why). Index it for "latest state of run_id".
"""


class Checkpointer(Protocol):
    async def save(self, state: AgentState) -> None: ...

    async def load(self, run_id: str) -> AgentState | None:
        """The latest saved state of `run_id`, or None for an unknown run."""
        ...


class InMemoryCheckpointer:
    """Working reference for unit tests (it round-trips through JSON, like a real store)."""

    def __init__(self) -> None:
        self._rows: dict[str, str] = {}

    async def save(self, state: AgentState) -> None:
        self._rows[state.run_id] = state.model_dump_json()

    async def load(self, run_id: str) -> AgentState | None:
        raw = self._rows.get(run_id)
        return None if raw is None else AgentState.model_validate_json(raw)


class PostgresCheckpointer:
    """Stores states in PostgreSQL through `psycopg`. Implement `save`/`load` and `setup`."""

    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    async def setup(self) -> None:
        """Create the schema from `SCHEMA_SQL` if it does not exist. Idempotent."""
        raise NotImplementedError

    async def save(self, state: AgentState) -> None:
        """Persist the state atomically. Saving the same step twice must not duplicate it."""
        raise NotImplementedError

    async def load(self, run_id: str) -> AgentState | None:
        raise NotImplementedError
