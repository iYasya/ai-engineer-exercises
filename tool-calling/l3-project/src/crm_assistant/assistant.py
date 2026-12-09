"""The tool-use loop. Implement `Assistant.run`."""

from __future__ import annotations

from dataclasses import dataclass, field

from anthropic import AsyncAnthropic
from anthropic.types import MessageParam

from crm_assistant.auth import UserContext
from crm_assistant.executor import ToolExecutor


class StepLimitReached(Exception):
    pass


@dataclass
class AssistantReply:
    text: str
    messages: list[MessageParam]  # full history, tool calls and results included
    tool_calls: list[str] = field(default_factory=list)  # tool names in call order


class Assistant:
    def __init__(
        self,
        client: AsyncAnthropic,
        executor: ToolExecutor,
        *,
        model: str = "claude-opus-5-5",
        system: str = "TODO: the assistant's role and rules",
        max_steps: int = 8,
    ) -> None:
        self.client = client
        self.executor = executor
        self.model = model
        self.system = system
        self.max_steps = max_steps

    async def run(self, user: UserContext, messages: list[MessageParam]) -> AssistantReply:
        """Call the model with `tool_definitions()`; while `stop_reason == "tool_use"`, run every
        `tool_use` block (parallel calls included) through the executor and send all results
        back in one user message, matched by `tool_use_id`. `StepLimitReached` after
        `max_steps` model calls."""
        raise NotImplementedError
