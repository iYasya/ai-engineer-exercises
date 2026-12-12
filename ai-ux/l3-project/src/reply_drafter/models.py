"""Domain models and the stream protocol shared by backend and UI."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, Field


class Ticket(BaseModel):
    id: str
    subject: str
    body: str
    customer_name: str


class Source(BaseModel):
    """A knowledge-base passage a draft was grounded on; the UI opens it highlighted."""

    id: str
    title: str
    passage: str


class DraftStatus(StrEnum):
    STREAMING = "streaming"
    READY = "ready"
    STOPPED = "stopped"  # user pressed Stop; partial text is kept
    FAILED = "failed"
    SENT = "sent"


class Draft(BaseModel):
    id: str
    ticket_id: str
    text: str
    source_ids: list[str]
    status: DraftStatus
    trace_id: str


class SentReply(BaseModel):
    draft_id: str
    ticket_id: str
    text: str


class StreamState(StrEnum):
    WAITING = "waiting"  # request accepted, no token yet
    STREAMING = "streaming"
    DONE = "done"
    STOPPED = "stopped"
    ERROR = "error"


class FailureKind(StrEnum):
    TIMEOUT = "timeout"
    REFUSAL = "refusal"
    GUARDRAIL = "guardrail"
    NO_ANSWER = "no_answer"  # empty retrieval


class NextStep(StrEnum):
    RETRY = "retry"
    REPHRASE = "rephrase"
    WRITE_MANUALLY = "write_manually"
    CONTACT_PERSON = "contact_person"


class FailureState(BaseModel):
    """What the UI shows on failure. `next_steps` is never empty: no dead ends."""

    kind: FailureKind
    message: str
    next_steps: list[NextStep] = Field(min_length=1)


class StateEvent(BaseModel):
    """The first event (WAITING) carries `draft_id`, so the UI can stop, edit or write the reply
    manually even when the stream never reaches `DoneEvent`."""

    type: Literal["state"] = "state"
    state: StreamState
    draft_id: str | None = None


class SourcesEvent(BaseModel):
    type: Literal["sources"] = "sources"
    sources: list[Source]


class TextDeltaEvent(BaseModel):
    type: Literal["delta"] = "delta"
    text: str


class FailureEvent(BaseModel):
    type: Literal["failure"] = "failure"
    draft_id: str
    failure: FailureState


class DoneEvent(BaseModel):
    type: Literal["done"] = "done"
    draft_id: str


StreamEvent = Annotated[
    StateEvent | SourcesEvent | TextDeltaEvent | FailureEvent | DoneEvent,
    Field(discriminator="type"),
]
