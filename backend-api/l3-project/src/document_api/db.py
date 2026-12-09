"""Engine, session factory and the session dependency. Implement the functions below."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


def make_engine(database_url: str) -> AsyncEngine:
    """Create the async engine.

    `postgresql+asyncpg://…` in the app, `sqlite+aiosqlite://` in tests.
    """
    raise NotImplementedError


def make_sessionmaker(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    """`expire_on_commit=False`, so returned ORM objects stay readable after commit."""
    raise NotImplementedError


def get_sessionmaker(request: Request) -> async_sessionmaker[AsyncSession]:
    """FastAPI dependency: the sessionmaker `create_app` stored on `app.state`.

    Background tasks use it to open their own session. Tests override it.
    """
    raise NotImplementedError


async def get_session(
    sessionmaker: Annotated[async_sessionmaker[AsyncSession], Depends(get_sessionmaker)],
) -> AsyncIterator[AsyncSession]:
    """FastAPI dependency: one session per request.

    Commits when the handler succeeds, rolls back on an exception, always closes.
    Used with `scope="function"` (see `deps.SessionDep`), so it commits before the response
    is sent and before background tasks run. Tests replace it with `app.dependency_overrides`.
    """
    raise NotImplementedError
    yield  # pragma: no cover - makes this an async generator
