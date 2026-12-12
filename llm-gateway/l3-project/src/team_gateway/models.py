"""OpenAI-compatible wire types (the subset the gateway needs) and usage."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, computed_field


class Message(BaseModel):
    role: Literal["system", "user", "assistant", "tool"]
    content: str


class ChatCompletionRequest(BaseModel):
    """`POST /v1/chat/completions` body. `model` is the *public alias*, not a provider model."""

    model: str
    messages: list[Message]
    max_tokens: int | None = Field(default=None, gt=0)
    stream: bool = False


class Usage(BaseModel):
    prompt_tokens: int = 0
    completion_tokens: int = 0

    @computed_field  # type: ignore[prop-decorator]
    @property
    def total_tokens(self) -> int:
        """Serialised too: the OpenAI SDK's `CompletionUsage` expects it on the wire."""
        return self.prompt_tokens + self.completion_tokens


class Choice(BaseModel):
    index: int = 0
    message: Message
    finish_reason: str = "stop"


class ChatCompletionResponse(BaseModel):
    """Serialised as is; `object` and `created` make it a valid OpenAI `chat.completion`."""

    id: str
    object: Literal["chat.completion"] = "chat.completion"
    created: int = 0  # unix seconds; set it from the gateway clock
    model: str  # the alias the caller asked for
    choices: list[Choice]
    usage: Usage


class ChatCompletionChunk(BaseModel):
    """Internal chunk of a streamed completion; `usage` is set on the last chunk only. The app
    renders it as an OpenAI `chat.completion.chunk` SSE event."""

    id: str
    model: str
    delta: str = ""
    finish_reason: str | None = None
    usage: Usage | None = None
