"""The LLM client the app depends on, and a deterministic fake (test infrastructure)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable
from typing import Protocol

from anthropic import AsyncAnthropic

from llm_obs.models import LlmError, LlmRequest, LlmResponse, StreamChunk, Usage

# The model id lives here (one constant), not inline in calls. This is the main answer role where
# quality matters, so it stays Opus; bulk roles (judges, classifiers) would use `claude-haiku-5-5`.
DEFAULT_MODEL = "claude-opus-5-5"


class LlmClient(Protocol):
    provider: str

    async def complete(self, request: LlmRequest) -> LlmResponse: ...

    def stream(self, request: LlmRequest) -> AsyncIterator[StreamChunk]: ...


class AnthropicLlm:
    """The real `LlmClient` (`provider = "anthropic"`). Live use only; never in the default tests.

    `complete`: `client.messages.create(model=request.model, max_tokens=request.max_tokens,
    output_config={"effort": request.effort}, messages=[...])` (no `temperature`: current models
    reject sampling parameters). Join the text blocks, take `usage.input_tokens` /
    `usage.output_tokens` and the concrete `response.model`.
    `stream`: `client.messages.stream(...)` with the same parameters; yield text deltas only
    (thinking blocks are skipped), and put usage and the response model on the final chunk.
    Both map SDK errors (`RateLimitError`, `APITimeoutError`, `InternalServerError`,
    `APIConnectionError`, other `APIStatusError`) to `LlmError` with a low-cardinality
    `error_type` ("rate_limit", "timeout", "server_error", "connection", "client_error").
    """

    provider = "anthropic"

    def __init__(self, client: AsyncAnthropic) -> None:
        self._client = client

    async def complete(self, request: LlmRequest) -> LlmResponse:
        raise NotImplementedError

    def stream(self, request: LlmRequest) -> AsyncIterator[StreamChunk]:
        raise NotImplementedError


class FakeLlm:
    """Working fake: echoes the prompt, reports fixed usage, optionally raises. Real Anthropic
    calls go through `AnthropicLlm`."""

    def __init__(
        self,
        *,
        provider: str = "anthropic",
        usage: Usage | None = None,
        response_model: str = "claude-opus-5-5-20260101",
        fail_with: LlmError | None = None,
        on_call: Callable[[LlmRequest], None] | None = None,
    ) -> None:
        self.provider = provider
        self.usage = usage or Usage(input_tokens=12, output_tokens=7)
        self.response_model = response_model
        self.fail_with = fail_with
        self.on_call = on_call  # e.g. to inspect the active span from inside the call

    async def complete(self, request: LlmRequest) -> LlmResponse:
        if self.on_call:
            self.on_call(request)
        if self.fail_with:
            raise self.fail_with
        return LlmResponse(
            text=f"echo: {request.prompt}",
            usage=self.usage,
            response_model=self.response_model,
            provider=self.provider,
        )

    async def stream(self, request: LlmRequest) -> AsyncIterator[StreamChunk]:
        if self.on_call:
            self.on_call(request)
        if self.fail_with:
            raise self.fail_with
        words = f"echo: {request.prompt}".split()
        for word in words[:-1]:
            yield StreamChunk(text=word + " ")
        yield StreamChunk(text=words[-1], usage=self.usage, response_model=self.response_model)
