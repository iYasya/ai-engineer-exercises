"""HTTP layer. Endpoints resolve the tenant from the credential, then call gateway / queue."""

from __future__ import annotations

from dataclasses import dataclass

from fastapi import FastAPI
from pydantic import BaseModel

from knowledge_assistant.gateway import Gateway
from knowledge_assistant.ingestion import Embedder, JobQueue, VectorStore
from knowledge_assistant.tenancy import TenantDirectory
from knowledge_assistant.tracing import Tracer


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    model: str
    sources: list[str]


class IngestRequest(BaseModel):
    document_id: str
    text: str


class IngestAccepted(BaseModel):
    job_id: str


@dataclass(frozen=True, slots=True)
class Deps:
    directory: TenantDirectory
    gateway: Gateway
    queue: JobQueue
    store: VectorStore
    embedder: Embedder
    tracer: Tracer


def create_app(deps: Deps) -> FastAPI:
    """Build the app. Auth: `Authorization: Bearer <api key>` -> `directory.tenant_for_key` ->
    `resolve_tenant`; a missing or unknown key (or `UnknownTenant`) is 401. Routes:

    - `POST /ask` -> embed the question, `store.search` for the caller's tenant, build a prompt
      with the chunks, `gateway.complete`, return the answer with source document ids.
      QuotaExceeded -> 429 + `Retry-After`; AllModelsFailed -> 503.
    - `POST /documents` -> enqueue a job (trace context injected) and return 202 with a job id.
    - `GET /jobs/{job_id}` -> status; a job of another tenant is 404, not 403.

    Every request opens an `api.*` root span and sets the tenant context.
    """
    raise NotImplementedError
