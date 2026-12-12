"""Shared data types. Every synthetic example carries its provenance; real Bitext rows say so."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

Complexity = Literal["simple", "medium", "hard"]
Source = Literal["synthetic", "bitext"]


class Dimensions(BaseModel):
    """One cell of the generation grid."""

    model_config = ConfigDict(frozen=True)

    persona: str
    category: str  # a Bitext `category`, e.g. "REFUND"
    complexity: Complexity


class Provenance(BaseModel):
    """Where an example came from. Enough to regenerate or audit it."""

    model_config = ConfigDict(frozen=True)

    config_hash: str  # `GenerationConfig.config_hash()` of the run that produced it
    generator_model: str  # the exact model id the provider reported
    prompt_version: str
    seed: int  # the per-example seed (derived from the run seed and the cell index)
    dimensions: Dimensions
    seed_example_ids: tuple[str, ...] = ()  # seeds shown to the generator, if any
    created_at: datetime


class Example(BaseModel):
    """One question/answer pair. A generated one (`source="synthetic"`) always has a `Provenance`;
    a real Bitext row (`source="bitext"`: a seed, a held-out question or a real training row) has
    none, because nothing generated it."""

    id: str  # stable: a hash of the question and the answer, so re-runs do not renumber
    question: str
    category: str  # the Bitext `category` label; the target of the downstream classifier
    answer: str
    source: Source = "synthetic"
    provenance: Provenance | None = None

    @model_validator(mode="after")
    def _provenance_matches_source(self) -> Example:
        if self.source == "synthetic" and self.provenance is None:
            raise ValueError("a synthetic example needs a provenance")
        if self.source == "bitext" and self.provenance is not None:
            raise ValueError("a real Bitext row has no generation provenance")
        return self


class JudgeVerdict(BaseModel):
    critique: str  # written before the verdict
    passed: bool = Field(alias="pass")
    model_config = ConfigDict(populate_by_name=True)


class FilterStat(BaseModel):
    """One pipeline stage: how many examples entered, how many left, and why the rest dropped."""

    name: str
    entered: int
    passed: int
    dropped_ids: dict[str, str] = Field(default_factory=dict)  # example id -> reason

    @property
    def pass_rate(self) -> float:
        raise NotImplementedError("entered == 0 -> 1.0, otherwise passed / entered")
