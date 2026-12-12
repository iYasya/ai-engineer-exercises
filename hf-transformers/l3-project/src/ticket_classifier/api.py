"""FastAPI endpoint for batch ticket classification."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from ticket_classifier.inference import TicketClassifier

MAX_BATCH = 64


class ClassifyRequest(BaseModel):
    """A batch of ticket texts: 1..MAX_BATCH non-empty strings (else HTTP 422)."""

    texts: list[str] = Field(min_length=1, max_length=MAX_BATCH)


class ClassifyItem(BaseModel):
    label: str
    probability: float = Field(ge=0.0, le=1.0)


class ClassifyResponse(BaseModel):
    """`items[i]` belongs to `texts[i]`; `model_revision` is the pinned commit hash served."""

    items: list[ClassifyItem]
    model_revision: str


def create_app(classifier: TicketClassifier, model_revision: str) -> FastAPI:
    """Build the app with `POST /classify` (`ClassifyRequest` -> `ClassifyResponse`) and
    `GET /health`. The classifier is injected so tests use a fake backend; it is never loaded
    inside a request handler. Blank texts -> 422."""
    raise NotImplementedError
