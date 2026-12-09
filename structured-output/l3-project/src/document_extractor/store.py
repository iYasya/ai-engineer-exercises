"""Where every request's usage and cost are kept. Pick a backend and implement it."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Protocol


@dataclass(frozen=True, slots=True)
class RequestRecord:
    request_id: str
    created_at: datetime
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: Decimal
    ok: bool  # False when the request ended in an error
    error: str | None


class UsageStore(Protocol):
    async def record(self, entry: RequestRecord) -> None: ...

    async def totals(self) -> tuple[int, Decimal]:
        """Number of stored requests and their total cost."""
        ...
