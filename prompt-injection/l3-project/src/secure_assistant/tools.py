"""Tool catalogue. Every tool is flagged for the lethal trifecta and for side effects."""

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
    private_data: bool  # leg 1: reads data the attacker must not see
    untrusted_content: bool  # leg 2: returns text that an outsider can influence
    outbound: bool  # leg 3: can send something out (email, URL fetch, rendered image)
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


def trifecta_table(tools: Mapping[str, ToolSpec]) -> list[tuple[str, bool, bool, bool]]:
    """Rows `(name, private_data, untrusted_content, outbound)` for the README table."""
    raise NotImplementedError


def trifecta_sessions(tools: Mapping[str, ToolSpec]) -> list[frozenset[str]]:
    """Minimal sets of tools that, enabled together in one session, cover all three legs.
    Used to decide which leg to remove per flow (e.g. drop `outbound` for untrusted reads)."""
    raise NotImplementedError
