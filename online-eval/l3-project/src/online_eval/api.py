"""The endpoint under evaluation: the ticket classifier behind FastAPI (the "as in Task 2" feature).

`simulate_traffic` calls the same `classify` function this endpoint wraps, so a simulated run and a
real run log identical traces.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping

from fastapi import FastAPI
from pydantic import BaseModel

from online_eval.models import FeedbackKind, Variant
from online_eval.store import TraceStore


class ClassifyRequest(BaseModel):
    user_id: str
    text: str


class ClassifyResponse(BaseModel):
    trace_id: str
    label: str
    variant: Variant


class FeedbackRequest(BaseModel):
    trace_id: str
    kind: FeedbackKind
    comment: str | None = None


def create_app(
    store: TraceStore,
    classify: Callable[[str, str], str],
    variant_prompts: Mapping[Variant, str],
) -> FastAPI:
    """Build the app (no global state, no network at import time).

    - `POST /classify` (`ClassifyRequest` -> 200 `ClassifyResponse`): assign the user's variant
      (`experiment.assign_variant`), call `classify(prompt, text)` with that variant's prompt, and
      persist the answer with `feedback.log_answer` (trace id, prompt and model versions, variant,
      latency) BEFORE returning it, so a failed response never loses the trace. A `classify`
      error is a 502 problem response and logs nothing as an answer.
    - `POST /feedback` (`FeedbackRequest` -> 204): `feedback.record_feedback`; 404 for an unknown
      trace id.
    - `GET /health/live` -> 200.

    Endpoint tests use `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app), base_url=...)`
    with `InMemoryTraceStore` and a scripted `classify`.
    """
    raise NotImplementedError
