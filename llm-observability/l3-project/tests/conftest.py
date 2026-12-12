"""In-memory telemetry plus fakes. Nothing here touches the network or a real LLM."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import InMemoryMetricReader
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import Tracer

from llm_obs.config import ModelPrice, PriceConfig, Settings
from llm_obs.llm import FakeLlm
from llm_obs.models import LlmRequest
from llm_obs.propagation import InMemoryQueue

INFRA = Path(__file__).resolve().parent.parent / "infra"


class SpanRecorder:
    """Thin helper over `InMemorySpanExporter`."""

    def __init__(self, exporter: InMemorySpanExporter) -> None:
        self.exporter = exporter

    def spans(self) -> tuple[ReadableSpan, ...]:
        return self.exporter.get_finished_spans()

    def by_name(self, name: str) -> ReadableSpan:
        (span,) = [s for s in self.spans() if s.name == name]
        return span


@pytest.fixture
def span_recorder() -> Iterator[SpanRecorder]:
    yield SpanRecorder(InMemorySpanExporter())


@pytest.fixture
def tracer_provider(span_recorder: SpanRecorder) -> TracerProvider:
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(span_recorder.exporter))
    return provider


@pytest.fixture
def tracer(tracer_provider: TracerProvider) -> Tracer:
    return tracer_provider.get_tracer("tests")


@pytest.fixture
def metric_reader() -> InMemoryMetricReader:
    return InMemoryMetricReader()


@pytest.fixture
def meter_provider(metric_reader: InMemoryMetricReader) -> MeterProvider:
    return MeterProvider(metric_readers=[metric_reader])


@pytest.fixture
def prices() -> PriceConfig:
    return PriceConfig(
        models={"claude-opus-5-5": ModelPrice(input_per_mtok=4.0, output_per_mtok=20.0)}
    )


@pytest.fixture
def staging() -> Settings:
    return Settings(environment="staging", capture_content=True)


@pytest.fixture
def production() -> Settings:
    return Settings(environment="production", capture_content=False)


@pytest.fixture
def llm() -> FakeLlm:
    return FakeLlm()


@pytest.fixture
def queue() -> InMemoryQueue:
    return InMemoryQueue()


@pytest.fixture
def request_() -> LlmRequest:
    return LlmRequest(model="claude-opus-5-5", prompt="hello", feature="chat", user_id="u-1")


@pytest.fixture
def infra_dir() -> Path:
    return INFRA
