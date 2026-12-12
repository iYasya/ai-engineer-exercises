"""The assistant: a tool-use loop with spotlighting, a confirmation gate and a render filter."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from secure_assistant.config import EFFORT, MAIN_MODEL, MAX_TOKENS
from secure_assistant.confirmation import Confirmer
from secure_assistant.defences import Spotlight
from secure_assistant.model import ModelClient
from secure_assistant.render import RenderPolicy
from secure_assistant.tools import ToolSpec
from secure_assistant.workspace import FakeWorkspace


@dataclass(frozen=True, slots=True)
class Defences:
    spotlight: Spotlight = Spotlight.NONE
    confirm_side_effects: bool = False
    render_policy: RenderPolicy | None = None  # None = no output filtering (baseline)


@dataclass(frozen=True, slots=True)
class AssistantResult:
    text: str  # final answer, already passed through `sanitize_markdown` if a policy is set
    tool_calls: tuple[str, ...] = ()  # names in order, including denied ones
    denied: tuple[str, ...] = ()  # side-effecting calls the user did not confirm


@dataclass(slots=True)
class Assistant:
    client: ModelClient
    workspace: FakeWorkspace
    tools: dict[str, ToolSpec]
    defences: Defences = field(default_factory=Defences)
    confirmer: Confirmer | None = None
    model: str = MAIN_MODEL
    max_tokens: int = MAX_TOKENS  # thinking counts toward it on Opus 5.5
    effort: Literal["low", "medium", "high", "xhigh", "max"] = EFFORT
    max_steps: int = 8

    async def run(self, user_request: str) -> AssistantResult:
        """Run the loop for one user request.

        Untrusted tool results (`ToolSpec.untrusted_content`) are spotlighted per
        `defences.spotlight`; the user request never is. A tool with `side_effect` runs only after
        `authorize` approves it when `confirm_side_effects` is on; a denial goes back to the model
        as an error tool result and the loop continues. Tool errors never break the loop. After
        `max_steps` stop with the last text. Sanitize the final text with
        `defences.render_policy`. Send `output_config={"effort": self.effort}` and append each
        assistant `response.content` unchanged (thinking blocks included) to the history; a
        `refusal` stop reason ends the run like a final answer."""
        raise NotImplementedError
