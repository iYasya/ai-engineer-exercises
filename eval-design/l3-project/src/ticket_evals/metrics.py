"""Code-based checks. Each check scores one case as a float in [0, 1]; aggregation, tags and
confidence intervals live in `report.py`."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any, Protocol

from ticket_evals.models import GoldenCase, Label, Prediction


class Metric(Protocol):
    """A per-case check. `score` returns 1.0 for pass / the F1 value, 0.0 for fail."""

    name: str

    def score(self, case: GoldenCase, prediction: Prediction) -> float: ...


def exact_match(expected: str, actual: str | None) -> float:
    """1.0 when equal after stripping and lower-casing, else 0.0; `None` actual scores 0.0."""
    raise NotImplementedError


def token_f1(expected: Sequence[str], actual: Sequence[str]) -> float:
    """Set-based F1 between two lists of extracted items (e.g. mentioned products).
    Both empty -> 1.0; one empty -> 0.0. Duplicates count once."""
    raise NotImplementedError


def schema_valid(raw: str, schema: Mapping[str, Any]) -> float:
    """1.0 when `raw` parses as JSON and validates against the JSON Schema, else 0.0.
    Never raises on bad input."""
    raise NotImplementedError


def contains_forbidden(text: str, phrases: Sequence[str]) -> bool:
    """Case-insensitive, word-boundary match of any phrase (so "ass" does not hit "class")."""
    raise NotImplementedError


LABEL_SCHEMA: dict[str, Any] = {}  # TODO: JSON Schema for `Label` (enums, no extra keys)


@dataclass(frozen=True)
class CategoryExactMatch:
    name: str = "category_exact_match"

    def score(self, case: GoldenCase, prediction: Prediction) -> float:
        raise NotImplementedError


@dataclass(frozen=True)
class PriorityExactMatch:
    name: str = "priority_exact_match"

    def score(self, case: GoldenCase, prediction: Prediction) -> float:
        raise NotImplementedError


@dataclass(frozen=True)
class SchemaValidity:
    name: str = "schema_validity"

    def score(self, case: GoldenCase, prediction: Prediction) -> float:
        raise NotImplementedError


@dataclass(frozen=True)
class NoForbiddenPhrases:
    """1.0 when `prediction.raw` holds none of `phrases` (e.g. promises of refunds)."""

    phrases: tuple[str, ...] = ()
    name: str = "no_forbidden_phrases"

    def score(self, case: GoldenCase, prediction: Prediction) -> float:
        raise NotImplementedError


def label_or_none(prediction: Prediction) -> Label | None:
    return prediction.label
