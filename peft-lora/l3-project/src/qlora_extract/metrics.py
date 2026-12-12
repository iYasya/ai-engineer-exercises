"""The task metric: field-level extraction quality, computed without any model."""

from __future__ import annotations

from dataclasses import dataclass

from .data import Fields


@dataclass(frozen=True)
class ExtractionScore:
    json_valid: bool  # the raw output parsed as a JSON object
    exact_match: bool  # parsed fields equal the gold fields
    precision: float
    recall: float
    f1: float  # micro-averaged over (field, value) pairs


def parse_output(raw: str) -> Fields | None:
    """Parse a model output into fields, or return None if it is not a JSON object.

    Tolerates a Markdown code fence around the JSON (models add them) but nothing else.
    Values that are not str/null make the output invalid (None)."""
    raise NotImplementedError


def score_example(raw: str, gold: Fields) -> ExtractionScore:
    """Score one output against `gold`. An unparseable output scores 0 on everything.

    A (field, value) pair counts as correct only if both match; a predicted null for a gold null
    is correct; a spurious extra field lowers precision. Define and document how empty gold
    and empty prediction are scored (avoid division by zero)."""
    raise NotImplementedError


@dataclass(frozen=True)
class AggregateScore:
    n: int
    json_valid_rate: float
    exact_match_rate: float
    f1: float


def aggregate(scores: list[ExtractionScore]) -> AggregateScore:
    """Mean over examples. Raises `ValueError` for an empty list."""
    raise NotImplementedError
