"""Engine, session factory and the transaction helper. Implement the functions below."""

from __future__ import annotations

from collections.abc import AsyncIterator
from datetime import datetime
from typing import Any

from sqlalchemy import DateTime
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    # Every `Mapped[datetime]` column is `timestamptz`, not a naive `timestamp`.
    type_annotation_map: dict[Any, Any] = {datetime: DateTime(timezone=True)}


def make_engine(database_url: str, *, echo: bool = False) -> AsyncEngine:
    """Create the async engine for a `postgresql+asyncpg://…` URL.

    Enable `pool_pre_ping`. Never connects at call time.
    """
    raise NotImplementedError


def make_sessionmaker(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    """`expire_on_commit=False`, so returned ORM objects stay readable after commit."""
    raise NotImplementedError


async def session_scope(
    sessionmaker: async_sessionmaker[AsyncSession],
) -> AsyncIterator[AsyncSession]:
    """One unit of work: a session inside `session.begin()`.

    Commits when the block finishes, rolls back and re-raises on an exception, always closes.
    Meant to be wrapped with `contextlib.asynccontextmanager` by the caller or used as a
    FastAPI-style dependency.
    """
    raise NotImplementedError
    yield  # pragma: no cover - makes this an async generator
