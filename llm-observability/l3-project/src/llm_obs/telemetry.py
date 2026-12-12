"""SDK wiring: providers, exporters, instrumentation of the web app."""

from __future__ import annotations

from dataclasses import dataclass

from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import MetricReader
from opentelemetry.sdk.trace import SpanProcessor, TracerProvider

from llm_obs.config import Settings


@dataclass(frozen=True, slots=True)
class Telemetry:
    tracer_provider: TracerProvider
    meter_provider: MeterProvider


def setup_telemetry(
    settings: Settings,
    *,
    span_processors: list[SpanProcessor] | None = None,
    metric_readers: list[MetricReader] | None = None,
) -> Telemetry:
    """Build (do not install globally) a `TracerProvider` and `MeterProvider` with a `Resource`
    carrying `service.name` and `deployment.environment.name`.

    With no processors/readers given, export over OTLP/gRPC to `settings.otlp_endpoint`
    (`BatchSpanProcessor` + `PeriodicExportingMetricReader`). Tests pass an in-memory exporter's
    processor and an `InMemoryMetricReader` instead, so nothing touches the network.
    """
    raise NotImplementedError
