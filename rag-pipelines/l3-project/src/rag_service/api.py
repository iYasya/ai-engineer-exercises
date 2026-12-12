"""FastAPI layer. Auth is out of scope: the caller is identified by headers (decide and
document how groups are passed; never trust them in a real deployment without a gateway)."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from rag_service.ingestion import Indexer
from rag_service.models import Principal
from rag_service.service import RagService


class AskRequest(BaseModel):
    question: str


class CitationOut(BaseModel):
    chunk_id: str
    doc_id: str
    link: str
    section: str | None = None
    page: int | None = None


class AskResponse(BaseModel):
    status: str
    answer: str
    citations: list[CitationOut]
    request_id: str


class IndexResponse(BaseModel):
    doc_id: str
    status: str
    chunks: int


def principal_from_headers(x_user_id: str, x_groups: str = "") -> Principal:
    """`X-User-Id` required (missing -> 401 at the route), `X-Groups` comma-separated."""
    raise NotImplementedError


def create_app(service: RagService, indexer: Indexer) -> FastAPI:
    """Routes: `POST /ask` (-> `AskResponse`, 422 on blank question), `PUT /documents/{doc_id}`
    (raw body + `Content-Type`, `X-Groups`-style ACL: -> `IndexResponse`; 415 for other types),
    `DELETE /documents/{doc_id}` (204; 404 for unknown id), `GET /health`."""
    raise NotImplementedError
