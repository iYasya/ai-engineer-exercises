"""Provider-neutral types: the calling code never sees an SDK type."""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Literal

Role = Literal["user", "assistant"]


@dataclass(frozen=True, slots=True)
class ChatMessage:
    role: Role
    content: str


@dataclass(frozen=True, slots=True)
class TokenUsage:
    input_tokens: int
    output_tokens: int


@dataclass(frozen=True, slots=True)
class ProviderReply:
    text: str
    usage: TokenUsage
    provider: str  # "anthropic" | "openai"
    model: str  # the model id the provider reports
    stop_reason: str  # raw value: Anthropic `stop_reason`, OpenAI `finish_reason`
    truncated: bool  # True when the reply was cut by the token limit


@dataclass(frozen=True, slots=True)
class ChatTurn:
    conversation_id: uuid.UUID
    reply: ProviderReply
