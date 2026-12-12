"""Shared data models. A log entry is one billable event of a task (an LLM call, an embedding,
a retrieval, a review). Tasks are identified by `task_id`; success is in `TaskOutcome`."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class Component(StrEnum):
    LLM = "llm"
    EMBEDDING = "embedding"
    RETRIEVAL = "retrieval"
    VECTOR_DB = "vector_db"
    COMPUTE = "compute"
    HUMAN_REVIEW = "human_review"


class LogEntry(BaseModel):
    """One event from the call logs.

    LLM and embedding entries carry token counts and `model`; priced through `PriceTable`.
    The token fields follow Anthropic `usage`: `input_tokens` excludes cache reads
    (`cached_input_tokens` = `cache_read_input_tokens`) and cache writes
    (`cache_write_input_tokens` = `cache_creation_input_tokens`); thinking is in `output_tokens`.
    Other components carry a ready `cost_usd`. `attempt` is 1 for the first try, >1 for retries.
    """

    model_config = ConfigDict(frozen=True)

    task_id: str
    user_id: str
    plan: str
    month: str  # "YYYY-MM"
    component: Component
    attempt: int = 1
    model: str | None = None
    input_tokens: int = 0
    output_tokens: int = 0
    cached_input_tokens: int = 0
    cache_write_input_tokens: int = 0
    cost_usd: float | None = None


class TaskOutcome(BaseModel):
    """Final status of a task; failed tasks still cost money."""

    model_config = ConfigDict(frozen=True)

    task_id: str
    successful: bool
