"""Data shapes of the pipeline: raw support logs in, conversational dialogues out."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

Role = Literal["system", "user", "assistant"]


class Message(BaseModel):
    role: Role
    content: str


class RawLog(BaseModel):
    """One raw support-log row as exported from the helpdesk (before any cleaning)."""

    ticket_id: str
    customer_id: str
    turns: list[tuple[str, str]]  # (speaker, text); speaker is "customer" or "agent"


class Dialogue(BaseModel):
    """One SFT example in the conversational format (`{"messages": [...]}` in JSONL)."""

    id: str
    customer_id: str  # kept for the split; dropped when the dataset is published
    messages: list[Message]


def validate_messages(messages: list[Message]) -> None:
    """Raise `ValueError` unless the messages are a valid SFT dialogue.

    Rules: an optional leading `system` message, then `user` and `assistant` strictly alternating,
    starting with `user`; the last message is from `assistant`; no message text is empty or
    whitespace-only. The error message names the offending index.
    """
    raise NotImplementedError


def logs_to_dialogues(logs: list[RawLog]) -> list[Dialogue]:
    """Convert raw logs to dialogues: map `customer` to `user` and `agent` to `assistant`,
    merge consecutive turns of one speaker, drop a trailing customer turn (there is no answer to
    learn from) and skip logs that cannot form a valid dialogue (return only valid ones).
    `Dialogue.id` is the ticket id. Deterministic: the output order follows the input order."""
    raise NotImplementedError
