"""Structured logs with a request id. Implement the functions below."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from contextvars import ContextVar

from fastapi import Request, Response

request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)


def configure_logging(level: str) -> None:
    """One JSON object per log line, with `request_id` from `request_id_var` when set."""
    raise NotImplementedError


async def request_id_middleware(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    """Use the incoming `X-Request-ID` or generate one, store it in `request_id_var`,
    echo it in the response header, and log method, path, status and duration in ms.
    """
    raise NotImplementedError
