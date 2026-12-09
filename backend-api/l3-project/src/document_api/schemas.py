"""API schemas: separate create / update / read models. Add validators and OpenAPI examples."""

from __future__ import annotations

import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from document_api.models import DocumentStatus


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class DocumentCreate(BaseModel):
    """Metadata sent as form fields next to the uploaded file."""

    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)


class DocumentUpdate(BaseModel):
    """Partial update: only the fields that are set change."""

    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)


class DocumentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    description: str | None
    filename: str
    content_type: str
    size_bytes: int
    status: DocumentStatus
    word_count: int | None
    created_at: datetime
    updated_at: datetime


class DocumentPage(BaseModel):
    items: list[DocumentRead]
    total: int
    limit: int
    offset: int


class ErrorBody(BaseModel):
    code: str  # machine-readable, e.g. "document_not_found"
    message: str  # safe for the client: no stack traces, SQL or paths
    request_id: str | None = None


class ErrorResponse(BaseModel):
    error: ErrorBody
