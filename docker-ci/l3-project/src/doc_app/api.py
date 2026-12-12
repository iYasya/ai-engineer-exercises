"""FastAPI app: health, readiness, metrics and document upload that enqueues ingestion."""

from __future__ import annotations

from collections.abc import Awaitable, Callable

from fastapi import FastAPI, UploadFile

from doc_app.models import HealthResponse, UploadResponse
from doc_app.queue import JobQueue
from doc_app.store import DocumentStore

DependencyCheck = Callable[[], Awaitable[bool]]


def create_app(
    queue: JobQueue, store: DocumentStore, checks: dict[str, DependencyCheck]
) -> FastAPI:
    """Build the app with injected dependencies (no globals, so tests pass fakes).

    Routes:
    - `GET /health/live` - liveness: 200 `HealthResponse(status="ok")`, no dependency touched.
    - `GET /health/ready` - readiness: runs every check in `checks` (`postgres`, `redis`), each
      with a short timeout; 200 if all pass, else 503 with the failing names in `checks`.
      A slow or raising check counts as `down`, it never makes the endpoint hang or 500.
    - `GET /metrics` - the API process's Prometheus registry in text format. The LLM metrics are
      recorded in the worker, so they are served on the worker's metrics port
      (`telemetry.start_metrics_server`), not here.
    - A middleware binds `X-Request-ID` (or `new_request_id()`), echoes it in the response and
      logs one JSON line per request.
    - `POST /documents` - multipart upload: `store.save_document`, enqueues an `IngestJob`
      with the current `request_id` and returns 202 `UploadResponse`. 503 if the queue is
      unavailable; 413/422 for an empty or oversized file.
    """
    raise NotImplementedError


async def check_postgres(database_url: str) -> bool:
    """`SELECT 1` against PostgreSQL with a short timeout; `False` on any failure."""
    raise NotImplementedError


async def read_upload(file: UploadFile, max_bytes: int) -> bytes:
    """Read the upload, raising `HTTPException(413)` past `max_bytes` and 422 when empty."""
    raise NotImplementedError


def response_models() -> tuple[type[HealthResponse], type[UploadResponse]]:
    """Kept so the imported response models are used until you wire them into the routes."""
    return HealthResponse, UploadResponse
