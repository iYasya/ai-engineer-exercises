"""Shared data types. The feature under eval is the llm-apis Task 7 ticket classifier over the
Bitext customer-support dataset; swap the domain if you evaluate another feature, but keep the
shape: input, reference, tags."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Category = Literal[
    "ACCOUNT",
    "CANCEL",
    "CONTACT",
    "DELIVERY",
    "FEEDBACK",
    "INVOICE",
    "ORDER",
    "PAYMENT",
    "REFUND",
    "SHIPPING",
    "SUBSCRIPTION",
]
Intent = Literal[
    "cancel_order",
    "change_order",
    "change_shipping_address",
    "check_cancellation_fee",
    "check_invoice",
    "check_payment_methods",
    "check_refund_policy",
    "complaint",
    "contact_customer_service",
    "contact_human_agent",
    "create_account",
    "delete_account",
    "delivery_options",
    "delivery_period",
    "edit_account",
    "get_invoice",
    "get_refund",
    "newsletter_subscription",
    "payment_issue",
    "place_order",
    "recover_password",
    "registration_problems",
    "review",
    "set_up_shipping_address",
    "switch_account",
    "track_order",
    "track_refund",
]
Difficulty = Literal["easy", "medium", "hard"]


class TicketInput(BaseModel):
    """A Bitext ticket is one free-text message (the `instruction` column)."""

    text: str


class Label(BaseModel):
    """What the classifier returns and what the reference holds."""

    category: Category
    intent: Intent


class Tags(BaseModel):
    """Slice keys for per-segment reporting. `source` says where the case came from, e.g.
    `bitext` (a Bitext row), `edge` (a hard case from the error analysis) or `synthetic`."""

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
