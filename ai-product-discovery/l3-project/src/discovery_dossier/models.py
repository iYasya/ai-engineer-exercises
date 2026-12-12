"""Shared data types. Domain: routing support tickets by Bitext category (swap in your feature)."""

from __future__ import annotations

from dataclasses import dataclass, field

from pydantic import BaseModel, ConfigDict, Field


class LabelledExample(BaseModel):
    """One real input with the expected result, labelled by a human."""

    model_config = ConfigDict(frozen=True)

    id: str
    text: str
    expected: str
    note: str = ""


class Prediction(BaseModel):
    """What a categoriser answered for one example. `label=None` means it abstained."""

    model_config = ConfigDict(frozen=True)

    example_id: str
    label: str | None
    latency_s: float = Field(ge=0)
    input_tokens: int = Field(default=0, ge=0)
    output_tokens: int = Field(default=0, ge=0)
    raw_output: str = ""
    error: str | None = None


@dataclass(frozen=True)
class Pricing:
    """Price per million tokens. There are no defaults: fill in the numbers for your model."""

    input_per_mtok: float
    output_per_mtok: float


@dataclass(frozen=True)
class RunResult:
    """All predictions of one system (baseline or model) over the same labelled set."""

    system: str
    predictions: list[Prediction] = field(default_factory=list)
