"""Shared data types between API and worker."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel

CheckStatus = Literal["ok", "down"]


class IngestJob(BaseModel):
    """Queue message: one document to index. Serialised as JSON on the Redis list."""

    document_id: str
    filename: str
    attempts: int = 0
    request_id: str  # from the API request, so the worker logs carry the same id


class UploadResponse(BaseModel):
    document_id: str
    status: Literal["queued"]


class HealthResponse(BaseModel):
    """Liveness (`/health/live`) and readiness (`/health/ready`) body."""

    status: Literal["ok", "degraded"]
    checks: dict[str, CheckStatus] = {}


@dataclass(frozen=True)
class LlmUsage:
    input_tokens: int
    output_tokens: int
    cost_usd: float
    latency_seconds: float


@dataclass(frozen=True)
class LlmAnswer:
    text: str
    usage: LlmUsage
