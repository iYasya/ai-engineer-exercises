"""FastAPI service: an HTTP endpoint that calls the LLM directly or through the job queue."""

from __future__ import annotations

from fastapi import FastAPI
from opentelemetry.trace import TracerProvider

from llm_obs.config import Settings
from llm_obs.llm import LlmClient
from llm_obs.metrics import LlmMetrics
from llm_obs.propagation import JobQueue


def create_app(
    *,
    client: LlmClient,
    queue: JobQueue,
    metrics: LlmMetrics,
    tracer_provider: TracerProvider,
    settings: Settings,
) -> FastAPI:
    """Build the app. Routes:

    - `POST /chat` `{prompt, feature, user_id?}`: calls the LLM through `traced_complete` with an
      `LlmRequest` whose model is `llm.DEFAULT_MODEL` (the body has no model field),
      records metrics (including errors, status = error type) and returns `{text}`.
      A provider `LlmError` becomes HTTP 502 and the span is still ended and recorded.
    - `POST /chat/stream` same body: SSE of the text deltas through `traced_stream`; records the
      call with `ttfc_s` (time to the first chunk), the only source of the dashboard's TTFT panel.
      An `LlmError` mid-stream ends the stream with an `error` event and is recorded as an error.
    - `POST /jobs` same body: enqueues a background LLM call with the trace context and returns
      202 right away. `run_worker_once` later does the call in the same trace.
    - `GET /healthz`: 200, not traced as an LLM call.

    The FastAPI instrumentation (`FastAPIInstrumentor.instrument_app(app,
    tracer_provider=tracer_provider)`) provides the SERVER span the LLM span hangs under; take the
    tracer for `traced_complete`/`enqueue` from the same provider, so tests see every span without
    a global provider. Log one JSON line per request via `JsonTraceFormatter`.
    """
    raise NotImplementedError


def build_app_from_env() -> FastAPI:
    """Production wiring for the compose stack (`uvicorn --factory llm_obs.app:build_app_from_env`).

    `Settings` and the price file path from the environment (`OTEL_EXPORTER_OTLP_ENDPOINT`,
    `ENVIRONMENT`, `PRICES_PATH`), `setup_telemetry(settings)` with OTLP exporters,
    `AnthropicLlm(AsyncAnthropic())`, an `InMemoryQueue`, and `LlmMetrics` on the meter provider.
    A FastAPI lifespan runs a worker loop (`run_worker_once` in a background task) so `/jobs` calls
    reach the LLM in the same process, and on shutdown cancels it and flushes/shuts down both
    providers so the last spans and metrics are exported. Not called by the default tests.
    """
    raise NotImplementedError
