"""`FakeProvider` replays a script per attempt: a response, an error to raise, or a list of
stream chunks that may end early (a broken stream). Tests never touch the network or sleep."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from dataclasses import dataclass

import pytest

from llm_gateway.config import Timeouts
from llm_gateway.errors import GatewayError, StreamBroken
from llm_gateway.models import ChatRequest, ChatResponse, StreamChunk, TokenUsage
from llm_gateway.tracing import CallTrace


@dataclass
class BrokenStream:
    """Yield these chunks, then raise `StreamBroken` instead of the final chunk."""

    chunks: list[str]


Step = ChatResponse | GatewayError | list[StreamChunk] | BrokenStream


def ok(text: str = "hi", provider: str = "fake") -> ChatResponse:
    return ChatResponse(
        text=text,
        usage=TokenUsage(input_tokens=10, output_tokens=5),
        provider=provider,
        model="fake-1",
        request_id="req_1",
    )


class FakeProvider:
    def __init__(self, name: str, script: Sequence[Step]) -> None:
        self.name = name
        self.script = list(script)
        self.calls = 0

    def _next(self) -> Step:
        self.calls += 1
        return self.script.pop(0)

    async def complete(self, request: ChatRequest, model: str, timeouts: Timeouts) -> ChatResponse:
        step = self._next()
        if isinstance(step, GatewayError):
            raise step
        assert isinstance(step, ChatResponse), f"script step {step!r} is not a response"
        return step

    async def stream(
        self, request: ChatRequest, model: str, timeouts: Timeouts
    ) -> AsyncIterator[StreamChunk]:
        step = self._next()
        if isinstance(step, GatewayError):
            raise step
        if isinstance(step, BrokenStream):
            for text in step.chunks:
                yield StreamChunk(text=text)
            raise StreamBroken("stream ended without its final event")
        assert isinstance(step, list), f"script step {step!r} is not a stream"
        for chunk in step:
            yield chunk


class RecordingTracer:
    def __init__(self) -> None:
        self.traces: list[CallTrace] = []

    def record(self, trace: CallTrace) -> None:
        self.traces.append(trace)


class FakeSleep:
    def __init__(self) -> None:
        self.delays: list[float] = []

    async def __call__(self, seconds: float) -> None:
        self.delays.append(seconds)


@pytest.fixture
def tracer() -> RecordingTracer:
    return RecordingTracer()


@pytest.fixture
def fake_sleep() -> FakeSleep:
    return FakeSleep()
