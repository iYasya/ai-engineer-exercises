"""REST API v1. `openapi.yaml` is the source of truth; the app must match it."""

from __future__ import annotations

from fastapi import APIRouter, FastAPI, Header, Request, Response
from pydantic import BaseModel, Field

from doc_service.llm import LlmClient
from doc_service.rest.idempotency import IdempotencyStore
from doc_service.store import Store


class DocumentIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1)


class DocumentOut(BaseModel):
    id: str
    title: str
    text: str
    created_at: str


class DocumentPage(BaseModel):
    items: list[DocumentOut]
    next_cursor: str | None


class GenerationIn(BaseModel):
    document_id: str
    prompt: str = Field(min_length=1)


class JobOut(BaseModel):
    id: str
    status: str
    poll_interval: int | None = Field(default=None, description="Seconds until the next poll.")
    result: str | None = None


class ClassificationOut(BaseModel):
    document_id: str
    label: str


class AppState:
    """What handlers need, held on `app.state` so tests can swap fakes in `create_app`."""

    def __init__(self, store: Store, llm: LlmClient) -> None:
        self.store = store
        self.llm = llm
        self.idempotency = IdempotencyStore()


router = APIRouter(prefix="/v1")


@router.get("/documents", response_model=DocumentPage)
async def list_documents(
    request: Request, limit: int = 20, cursor: str | None = None, sort: str = "created_at"
) -> DocumentPage:
    """200 with a keyset page (`rest/pagination.py`). 422 problem for a bad cursor or limit."""
    raise NotImplementedError


@router.post("/documents", response_model=DocumentOut, status_code=201)
async def create_document(body: DocumentIn, request: Request, response: Response) -> DocumentOut:
    """201 with `Location: /v1/documents/{id}` and an `ETag`."""
    raise NotImplementedError


@router.get("/documents/{document_id}", response_model=DocumentOut)
async def get_document(
    document_id: str,
    request: Request,
    response: Response,
    if_none_match: str | None = Header(default=None),
) -> DocumentOut | Response:
    """200 with `ETag`; when `If-None-Match` matches, return a bare `Response(status_code=304)`
    with the `ETag` and no body; 404 problem when unknown."""
    raise NotImplementedError


@router.patch("/documents/{document_id}", response_model=DocumentOut)
async def update_document(
    document_id: str,
    body: DocumentIn,
    request: Request,
    if_match: str | None = Header(default=None),
) -> DocumentOut:
    """Needs `If-Match`: missing -> 428, stale -> 412, success bumps the version and the ETag."""
    raise NotImplementedError


@router.delete("/documents/{document_id}", status_code=204)
async def delete_document(document_id: str, request: Request) -> None:
    """204, or 404 problem when unknown."""
    raise NotImplementedError


@router.post("/generations", status_code=202)
async def create_generation(
    body: GenerationIn,
    request: Request,
    response: Response,
    idempotency_key: str = Header(),
) -> JobOut:
    """202 with `Location: /v1/jobs/{id}`. A retry with the same key and body replays the stored
    response with no new LLM call; same key with another body is 422. On completion the job result
    is stored; clients poll `GET /v1/jobs/{id}`."""
    raise NotImplementedError


@router.post("/documents/{document_id}/classification", response_model=ClassificationOut)
async def classify_document(document_id: str, request: Request) -> ClassificationOut:
    """One `llm.classify` call for the document text (the bulk, cheap model role). 404 problem when
    unknown. This is the REST side of the style comparison in `benchmarks/compare_styles.py`."""
    raise NotImplementedError


@router.get("/jobs/{job_id}", response_model=JobOut)
async def get_job(job_id: str, request: Request) -> JobOut:
    """Status of a job; `poll_interval` while it is queued or running."""
    raise NotImplementedError


def create_app(store: Store, llm: LlmClient) -> FastAPI:
    """Build the app: state, router, problem handlers and
    `X-Request-ID`. `openapi.yaml` is checked against `app.openapi()` in the contract tests."""
    raise NotImplementedError
