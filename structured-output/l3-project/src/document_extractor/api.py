"""HTTP API. Implement `create_app`."""

from __future__ import annotations

from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, Field

from document_extractor.extractor import Extractor
from document_extractor.schema import DocumentData
from document_extractor.store import UsageStore


class ExtractRequest(BaseModel):
    text: str = Field(min_length=1)


class ExtractResponse(BaseModel):
    request_id: str
    data: DocumentData
    input_tokens: int
    output_tokens: int
    cost_usd: Decimal


class ErrorResponse(BaseModel):
    code: str  # "invalid_document" | "extraction_failed" | "validation_error"
    message: str
    request_id: str


def create_app(extractor: Extractor, store: UsageStore) -> FastAPI:
    """`POST /extract` → `ExtractResponse`; `POST /extract/stream` → `text/event-stream` with
    partial JSON events and a final `result` event carrying `ExtractResponse`.

    `InvalidDocument` → 422, `ExtractionFailed` → 502, both as `ErrorResponse`; never a bare 500.
    Every request, failed ones included, is recorded in `store`.
    """
    raise NotImplementedError
