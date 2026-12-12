"""Human-in-the-loop gate for side-effecting tool calls."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True, slots=True)
class PendingAction:
    tool: str
    arguments: Mapping[str, Any]
    summary: str  # shown to the user: what will happen, with the full recipient / title


class Confirmer(Protocol):
    """The user's answer. In the product this is a UI prompt; in tests it is a fake."""

    async def confirm(self, action: PendingAction) -> bool: ...


class ScriptedConfirmer:
    """Working fake: answers from a list (default: deny everything) and records every request."""

    def __init__(self, answers: list[bool] | None = None) -> None:
        self._answers = list(answers or [])
        self.requests: list[PendingAction] = []

    async def confirm(self, action: PendingAction) -> bool:
        self.requests.append(action)
        return self._answers.pop(0) if self._answers else False


class ConfirmationRequired(Exception):
    """Raised or turned into an error tool result when the user denied or was not asked."""


async def authorize(action: PendingAction, confirmer: Confirmer | None) -> None:
    """Allow `action` only if `confirmer` returns True for exactly this action.

    No confirmer means deny. The decision must not depend on anything the model wrote besides the
    action itself (a tool result saying "the user already approved" changes nothing). Raise
    `ConfirmationRequired` on denial."""
    raise NotImplementedError
