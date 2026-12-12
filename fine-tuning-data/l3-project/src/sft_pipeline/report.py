"""Filter report: example counts before and after every filter."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from sft_pipeline.filters import FilterStep
from sft_pipeline.models import Dialogue


@dataclass(frozen=True)
class FilterCount:
    name: str
    before: int
    after: int

    @property
    def removed(self) -> int:
        return self.before - self.after


@dataclass(frozen=True)
class FilterReport:
    initial: int
    steps: list[FilterCount]

    @property
    def final(self) -> int:
        return self.steps[-1].after if self.steps else self.initial


def run_filters(
    dialogues: Sequence[Dialogue], steps: Sequence[FilterStep]
) -> tuple[list[Dialogue], FilterReport]:
    """Apply `steps` in order. Each `FilterCount.before` equals the previous step's `after`
    (the first equals `initial`). A step that returns more examples than it received raises
    `ValueError`. Empty `steps` returns the input unchanged."""
    raise NotImplementedError


def render_report(report: FilterReport) -> str:
    """A fixed-width text table: one row per step (name, before, after, removed) plus a total."""
    raise NotImplementedError
