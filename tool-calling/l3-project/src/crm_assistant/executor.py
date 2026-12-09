"""Run one tool call safely. Implement `ToolExecutor.execute`."""

from __future__ import annotations

import logging
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

from crm_assistant.auth import UserContext
from crm_assistant.crm import FakeCrm
from crm_assistant.idempotency import IdempotencyStore

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class ToolResult:
    """Goes back to the model as a `tool_result` block."""

    tool_use_id: str
    content: str  # JSON text
    is_error: bool


@dataclass(frozen=True, slots=True)
class ToolCallLog:
    tool: str
    args: dict[str, Any]
    user_id: str
    duration_ms: float
    attempts: int
    outcome: str  # "ok" | "invalid_args" | "access_denied" | "timeout" | "error" | ...


class ToolExecutor:
    def __init__(
        self,
        crm: FakeCrm,
        idempotency: IdempotencyStore,
        *,
        on_log: Callable[[ToolCallLog], None] | None = None,
        sleep: Callable[[float], Awaitable[None]] | None = None,
    ) -> None:
        """`on_log` receives every `ToolCallLog` (tests collect them); `sleep` is the backoff
        sleep, replaceable in tests."""
        self.crm = crm
        self.idempotency = idempotency
        self.on_log = on_log
        self.sleep = sleep

    async def execute(
        self, user: UserContext, tool_use_id: str, name: str, raw_args: dict[str, Any]
    ) -> ToolResult:
        """Unknown tool, invalid args (Pydantic), `AccessDenied`, timeout and any other error
        all become `ToolResult(is_error=True)` with a message the model can act on — never an
        exception. Reads retry on timeout or `ConnectionError`; a write is retried only under
        its idempotency key, so a retry after a lost response creates no duplicate.
        Every call is logged once with its outcome."""
        raise NotImplementedError
