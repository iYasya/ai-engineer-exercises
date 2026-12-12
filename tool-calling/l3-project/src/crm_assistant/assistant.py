"""The tool-use loop. Implement `Assistant.run`."""

from __future__ import annotations

from dataclasses import dataclass, field

from anthropic import AsyncAnthropic
from anthropic.types import MessageParam

from crm_assistant.auth import UserContext
from crm_assistant.config import EFFORT, MAX_TOKENS, MODEL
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
        model: str = MODEL,
        system: str = "TODO: the assistant's role and rules",
        max_steps: int = 8,
        max_tokens: int = MAX_TOKENS,
        effort: str = EFFORT,
    ) -> None:
        self.client = client
        self.executor = executor
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort
        self.system = system
        self.max_steps = max_steps

    async def run(self, user: UserContext, messages: list[MessageParam]) -> AssistantReply:
        """Call the model (`messages.create` with `tool_definitions()`, `self.max_tokens`,
        `output_config={"effort": self.effort}`, `tool_choice` left on `auto`); while
        `stop_reason == "tool_use"`, run every `tool_use` block (parallel calls included) through
        the executor and send all results back in one user message, matched by `tool_use_id`.
        `StepLimitReached` after `max_steps` model calls."""
        raise NotImplementedError
