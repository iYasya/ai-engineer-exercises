"""Domain types. Bitext rows have only `instruction` (the ticket text) and `category`."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

# The 5 Bitext categories picked in llm-apis Task 7 (replace with yours). Spelled exactly as in
# the dataset's `category` column, which is UPPERCASE.
Category = Literal["ACCOUNT", "DELIVERY", "INVOICE", "ORDER", "REFUND"]


class AnswerFormatError(Exception):
    """The model's answer is unusable: a missing or invalid tag, a summary that is not one
    sentence, or a reply cut off by `max_tokens`."""


class Ticket(BaseModel):
    id: str
    text: str  # the Bitext `instruction`


class LabelledTicket(Ticket):
    """A row of `eval/dataset.jsonl` or `eval/injections.jsonl`."""

    category: Category


class PromptRef(BaseModel):
    name: str
    version: str


class TriageResult(BaseModel):
    ticket_id: str
    category: Category
    summary: str
    prompts: list[PromptRef]  # the versions that produced this result
