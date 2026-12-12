"""Manual instrumentation of an LLM call following the OpenTelemetry GenAI conventions."""

from __future__ import annotations

from collections.abc import AsyncIterator

from opentelemetry.trace import Tracer

from llm_obs.config import Settings
from llm_obs.llm import LlmClient
from llm_obs.models import LlmRequest, LlmResponse, StreamChunk


async def traced_complete(
    client: LlmClient, request: LlmRequest, *, tracer: Tracer, settings: Settings
) -> LlmResponse:
    """Run `client.complete` inside one span.

    Span: name `chat {request.model}`, kind `CLIENT`, a child of the current span. Attributes:
    `gen_ai.operation.name="chat"`, `gen_ai.provider.name`, `gen_ai.request.model` on start;
    `gen_ai.response.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens` after the
    response. `user_id` and `feature` go on the span as `app.user.id` / `app.feature`.
    On `LlmError`: set `error.type`, status ERROR, record the exception, re-raise it.
    Prompt/response text (`gen_ai.input.messages` / `gen_ai.output.messages`, JSON strings; the
    old `gen_ai.prompt`/`gen_ai.completion` are deprecated) is added only when
    `settings.capture_content` and the environment is staging; otherwise no content attribute
    exists at all.
    """
    raise NotImplementedError


def traced_stream(
    client: LlmClient, request: LlmRequest, *, tracer: Tracer, settings: Settings
) -> AsyncIterator[StreamChunk]:
    """Streaming variant of `traced_complete`, yielding the client's chunks unchanged.

    The span ends after the last chunk (not when the generator is created) and carries the usage
    from the final chunk. Record the time to the first chunk as the span attribute
    `gen_ai.response.time_to_first_chunk` (seconds, float). If the consumer stops early or
    the stream raises, the span still ends (status ERROR for errors).
    """
    raise NotImplementedError
