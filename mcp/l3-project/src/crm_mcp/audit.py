"""Call logging: one record per tool call with user, tool, arguments and duration; no tokens."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class CallRecord:
    user: str
    tool: str
    arguments: dict[str, Any]
    duration_ms: float
    is_error: bool


def redact(arguments: dict[str, Any]) -> dict[str, Any]:
    """Copy of `arguments` with secret-looking values (keys like token, authorization, password,
    api_key, at any nesting depth) replaced by "[redacted]". Does not mutate the input."""
    raise NotImplementedError


async def logged_call[T](
    user: str,
    tool: str,
    arguments: dict[str, Any],
    call: Callable[[], Awaitable[T]],
) -> T:
    """Run `call`, then emit a `CallRecord` through the `crm_mcp.audit` logger (also when `call`
    raises: `is_error=True`, then re-raise). Arguments are passed through `redact`."""
    raise NotImplementedError
