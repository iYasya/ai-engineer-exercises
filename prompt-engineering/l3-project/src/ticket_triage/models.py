"""Domain types. Change the categories if your support domain needs other ones."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

Category = Literal["billing", "technical", "account", "feature_request", "other"]
Priority = Literal["low", "medium", "high", "urgent"]


class Ticket(BaseModel):
    id: str
    subject: str
    body: str


class LabelledTicket(Ticket):
    """A row of `eval/dataset.jsonl` or `eval/injections.jsonl`."""

    category: Category
    priority: Priority


class PromptRef(BaseModel):
    name: str
    version: str


class TriageResult(BaseModel):
    ticket_id: str
    category: Category
    priority: Priority
    summary: str
    prompts: list[PromptRef]  # the versions that produced this result
