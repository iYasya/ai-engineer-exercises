"""RFC 9457 `application/problem+json` errors with a request id and no internals."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel


class Problem(BaseModel):
    type: str = "about:blank"
    title: str
    status: int
    detail: str | None = None
    instance: str | None = None
    request_id: str | None = None


def register_problem_handlers(app: FastAPI) -> None:
    """Handle `NotFoundError` (404), `InvalidArgumentError` (422), `RequestValidationError` (422),
    `HTTPException` and any unexpected exception (500 with a generic `detail`, never a traceback).
    Every response has `Content-Type: application/problem+json` and the request id (also in the
    `X-Request-ID` header)."""
    raise NotImplementedError
