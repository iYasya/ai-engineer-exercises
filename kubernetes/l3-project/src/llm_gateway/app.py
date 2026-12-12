"""FastAPI app: three probe endpoints, the SSE chat stream and the Prometheus metrics."""

from __future__ import annotations

from collections.abc import Callable

from fastapi import FastAPI
from prometheus_client import CollectorRegistry

from llm_gateway.lifecycle import StreamTracker
from llm_gateway.llm import TokenStreamer
from llm_gateway.settings import Settings

# A readiness check returns True when the dependency is usable. Own dependencies only:
# the loaded config file, never the LLM provider.
ReadinessCheck = Callable[[], bool]


def create_app(
    settings: Settings,
    streamer: TokenStreamer,
    tracker: StreamTracker,
    readiness_checks: dict[str, ReadinessCheck],
    registry: CollectorRegistry,
) -> FastAPI:
    """Build the app. Endpoints:

    - `GET /startupz` — 200 once startup finished, 503 before. Startup finishes when the JSON
      file at `settings.config_path` has been loaded; until then each `/startupz` call retries
      the load (so a test can point `config_path` at a file that appears later).
    - `GET /readyz` — 200 only if startup finished, not draining and every check in
      `readiness_checks` passes; else 503 with a `ProbeStatus` body naming the failing check.
      Must NOT call the LLM provider.
    - `GET /livez` — 200 whenever the process can answer. Checks nothing external, so a provider
      outage never restarts pods.
    - `POST /v1/chat/stream` — `ChatRequest` -> `text/event-stream`: `token` events, then one
      `done` event. Counted by `tracker.track()`; 503 with `Retry-After` while draining; a stream
      longer than `settings.max_stream_seconds` ends with an `error` event; a
      `ProviderUnavailable` becomes an `error` event, not a dropped connection.
    - `GET /metrics` — Prometheus text with `gateway_inflight_requests` (gauge) and a request
      counter labelled by outcome, all registered on `registry` (a fresh `CollectorRegistry` per
      app, so tests can build many apps; `server.main` passes the process-wide one).
    """
    raise NotImplementedError
