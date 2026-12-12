"""Fixtures for the integration tests: a real PostgreSQL, schema created by Alembic.

The database comes from `DATABASE_URL` (a `postgresql+asyncpg://` URL of a throwaway database)
or, when it is unset, from a `testcontainers` PostgreSQL container (needs Docker). Everything here
is test infrastructure and works as is; the tests that use it carry the `integration` marker.
"""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import AsyncIterator, Iterator
from pathlib import Path

import pytest
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def database_url() -> Iterator[str]:
    """`postgresql+asyncpg://` URL of an empty PostgreSQL database."""
    if url := os.environ.get("DATABASE_URL"):
        yield url
        return
    from testcontainers.community.postgres import PostgresContainer

    with PostgresContainer("postgres:17", driver="asyncpg") as container:
        yield container.get_connection_url()


def alembic(database_url: str, *args: str) -> subprocess.CompletedProcess[str]:
    """Run `alembic -x url=<database_url> <args>` in the project root."""
    return subprocess.run(
        [sys.executable, "-m", "alembic", "-x", f"url={database_url}", *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.fixture
async def engine(database_url: str) -> AsyncIterator[AsyncEngine]:
    """An engine on a database migrated to `head`; downgraded to `base` after the test."""
    upgraded = alembic(database_url, "upgrade", "head")
    assert upgraded.returncode == 0, upgraded.stderr
    engine = create_async_engine(database_url)
    yield engine
    await engine.dispose()
    downgraded = alembic(database_url, "downgrade", "base")
    assert downgraded.returncode == 0, downgraded.stderr


@pytest.fixture
def sessionmaker(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(engine, expire_on_commit=False)


@pytest.fixture
async def session(sessionmaker: async_sessionmaker[AsyncSession]) -> AsyncIterator[AsyncSession]:
    async with sessionmaker() as session:
        yield session
