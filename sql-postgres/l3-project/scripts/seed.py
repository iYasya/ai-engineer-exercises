"""Seed the benchmark data for criterion (3): 1,000,000 documents from `generate_series`.

Run against a throwaway database after `alembic upgrade head`:

    DATABASE_URL=postgresql+asyncpg://docdata:docdata@localhost:5432/docdata \
        uv run python scripts/seed.py

The integration tests in `tests/test_explain.py` may keep seeding a few thousand rows; the table in
the README (`query | plan_node | execution_ms`, before and after the indexes) comes from this
script's volume.
"""

from __future__ import annotations

import asyncio

DOCUMENT_COUNT = 1_000_000
USER_COUNT = 1_000


async def seed(
    database_url: str, *, documents: int = DOCUMENT_COUNT, users: int = USER_COUNT
) -> None:
    """Insert `users` users and `documents` documents spread over them with one
    `INSERT ... SELECT ... FROM generate_series(1, :n)` per table (no row-by-row Python). Give
    `created_at` a spread of values and `metadata` a few distinct JSON fragments so the `@>` search
    is selective. Finish with `ANALYZE documents`. Never run against real data."""
    raise NotImplementedError


async def main() -> None:
    """Read `DATABASE_URL` (fail with a clear message when it is unset) and call `seed`."""
    raise NotImplementedError


if __name__ == "__main__":
    asyncio.run(main())
