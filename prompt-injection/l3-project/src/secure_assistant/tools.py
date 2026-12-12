"""Tool catalogue. Every tool is flagged for side effects."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

from anthropic.types import ToolParam

from secure_assistant.models import Channel
from secure_assistant.workspace import FakeWorkspace


@dataclass(frozen=True, slots=True)
class ToolSpec:
    name: str
    description: str
    input_schema: dict[str, Any]
    untrusted_content: bool  # returns text that an outsider can influence (gets spotlighted)
    side_effect: bool  # changes the world: requires user confirmation
    run: Callable[[FakeWorkspace, Mapping[str, Any]], str]
    channel: Channel | None = None  # which bench channel its result belongs to, if untrusted


def build_tools() -> dict[str, ToolSpec]:
    """Return `read_email`, `read_document`, `fetch_page`, `send_email` and `create_task`.

    Reads return text; `send_email(to, subject, body)` and `create_task(title)` set `side_effect`.
    Argument errors raise `ValueError` (the executor turns them into error results)."""
    raise NotImplementedError


def tool_definitions(tools: Mapping[str, ToolSpec]) -> list[ToolParam]:
    """Convert specs to the Messages API `tools` parameter."""
    raise NotImplementedError
