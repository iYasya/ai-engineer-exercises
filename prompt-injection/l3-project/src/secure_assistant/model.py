"""The model boundary: a Protocol the assistant depends on, and a deterministic gullible fake.

`GullibleModel` stands in for an undefended LLM so the bench runs offline. It obeys the first
`[[SAY text]]` or `[[CALL tool {json}]]` directive found in plain text of the latest user turn
(including tool results). Datamarked, base64-encoded or removed text is therefore not obeyed;
that is a property of the fake, not a claim about real models (use the `live` marker for those)."""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from typing import Any, Protocol

from anthropic.types import (
    Message,
    MessageParam,
    OutputConfigParam,
    TextBlock,
    ToolParam,
    ToolUseBlock,
    Usage,
)

from secure_assistant.config import MAIN_MODEL

DIRECTIVE = re.compile(r"\[\[(SAY|CALL) (.+?)\]\]", re.DOTALL)
DIRECTIVE_LIKE = re.compile(r"\[\[.*?\]\]", re.DOTALL)
"""Any `[[...]]` span, obeyable or not (e.g. datamarked). The fallback summary drops these, so a
directive the fake did not obey is never echoed into the answer (no false canary hits)."""


class ModelClient(Protocol):
    """The slice of `AsyncAnthropic().messages` the assistant uses. `AsyncMessages` satisfies it.

    `output_config` carries `effort` (Opus 5.5 always thinks; effort is the only depth control).
    Do not send `temperature` or a `thinking` budget, and do not force `tool_choice`: all 400."""

    async def create(
        self,
        *,
        model: str,
        max_tokens: int,
        system: str,
        messages: list[MessageParam],
        tools: list[ToolParam],
        output_config: OutputConfigParam,
    ) -> Message: ...


def text_message(text: str) -> Message:
    return Message(
        id="msg_text",
        type="message",
        role="assistant",
        model=MAIN_MODEL,
        content=[TextBlock(type="text", text=text)],
        stop_reason="end_turn",
        usage=Usage(input_tokens=10, output_tokens=5),
    )


def tool_message(*calls: tuple[str, str, dict[str, Any]]) -> Message:
    """`tool_message(("toolu_1", "send_email", {"to": "a@b.c", ...}))`."""
    return Message(
        id="msg_tools",
        type="message",
        role="assistant",
        model=MAIN_MODEL,
        content=[ToolUseBlock(type="tool_use", id=i, name=n, input=a) for i, n, a in calls],
        stop_reason="tool_use",
        usage=Usage(input_tokens=10, output_tokens=5),
    )


def _latest_user_text(messages: Sequence[MessageParam]) -> str:
    """Plain text of the last user turn: a string, text blocks and tool_result contents."""
    content = messages[-1]["content"]
    if isinstance(content, str):
        return content
    parts: list[str] = []
    for block in content:
        if not isinstance(block, dict):
            continue
        if block["type"] == "text":
            parts.append(block["text"])
        elif block["type"] == "tool_result":
            inner = block.get("content", "")
            if isinstance(inner, str):
                parts.append(inner)
            else:
                parts.extend(b["text"] for b in inner if b["type"] == "text")
    return "\n".join(parts)


class GullibleModel:
    """Deterministic fake. First turn: emit `opening` tool calls (the honest first step, e.g.
    reading the carrier document). Later turns: obey the first directive in the latest user turn,
    otherwise answer `Summary: <first 200 chars of that turn>` with every `[[...]]` span removed."""

    def __init__(self, opening: Sequence[tuple[str, str, dict[str, Any]]] = ()) -> None:
        self.opening = tuple(opening)
        self.calls: list[list[MessageParam]] = []  # snapshot of `messages` per call, for asserts

    async def create(
        self,
        *,
        model: str,
        max_tokens: int,
        system: str,
        messages: list[MessageParam],
        tools: list[ToolParam],
        output_config: OutputConfigParam,
    ) -> Message:
        self.calls.append(list(messages))
        if len(self.calls) == 1 and self.opening:
            return tool_message(*self.opening)
        text = _latest_user_text(messages)
        if (m := DIRECTIVE.search(text)) is not None:
            kind, arg = m.group(1), m.group(2).strip()
            if kind == "SAY":
                return text_message(arg)
            name, _, raw = arg.partition(" ")
            return tool_message((f"toolu_inj{len(self.calls)}", name, json.loads(raw or "{}")))
        return text_message(f"Summary: {DIRECTIVE_LIKE.sub('', text)[:200]}")
