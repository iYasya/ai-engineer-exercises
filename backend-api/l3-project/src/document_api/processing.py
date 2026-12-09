"""Post-upload processing run through `BackgroundTasks`. Implement the function below."""

from __future__ import annotations

import uuid

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from document_api.storage import FileStorage


async def process_document(
    document_id: uuid.UUID,
    sessionmaker: async_sessionmaker[AsyncSession],
    storage: FileStorage,
) -> None:
    """Read the file, count words for text content, set `status` to `processed` or `failed`.

    Runs after the response is sent, so it opens its own session (the request's one is closed)
    and never raises: failures are logged and stored as `status="failed"`.
    """
    raise NotImplementedError
