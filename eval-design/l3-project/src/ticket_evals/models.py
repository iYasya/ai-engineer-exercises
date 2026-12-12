"""Shared data types. The feature under eval is a ticket classifier; swap the domain if you
evaluate another feature, but keep the shape: input, reference, tags."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Category = Literal["billing", "technical", "account", "feature_request", "other"]
Priority = Literal["low", "medium", "high", "urgent"]
Difficulty = Literal["easy", "medium", "hard"]


class TicketInput(BaseModel):
    subject: str
    body: str


class Label(BaseModel):
    """What the classifier returns and what the reference holds."""

    category: Category
    priority: Priority


class Tags(BaseModel):
    """Slice keys for per-segment reporting. `source` says where the case came from, e.g.
    `production-like`, `synthetic` or `error-analysis` (the edge cases)."""

    segment: str
    difficulty: Difficulty
    source: str


class GoldenCase(BaseModel):
    """One row of `eval/golden_v<N>.jsonl`."""

    id: str
    input: TicketInput
    reference: Label
    tags: Tags


class GoldenSet(BaseModel):
    """The cases plus the dataset version (taken from the file name, `golden_v1.jsonl` -> `v1`)."""

    version: str
    cases: list[GoldenCase] = Field(min_length=1)


class Trace(BaseModel):
    """One logged feature call for error analysis (`eval/traces.jsonl`). `raw` is the model text
    as logged; `output` is None when it did not parse into a `Label` (malformed output is a
    failure mode too, so such traces must be loggable)."""

    id: str
    input: TicketInput
    raw: str
    output: Label | None
    prompt_version: str


class Prediction(BaseModel):
    """The feature's answer for one golden case; `raw` is the unparsed model text."""

    case_id: str
    raw: str
    label: Label | None  # None when `raw` could not be parsed into a Label


class Run(BaseModel):
    """All predictions of one prompt/model version over one golden set version."""

    name: str  # e.g. "prompt-v1" or "model-x"
    dataset_version: str
    predictions: list[Prediction]
