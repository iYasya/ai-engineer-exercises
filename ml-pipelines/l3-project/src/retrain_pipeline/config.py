from __future__ import annotations

from dataclasses import dataclass, field

from retrain_pipeline.models import DateRange


@dataclass(frozen=True)
class GateConfig:
    """No default for `max_segment_drop`; the project value is 0.02 (2 percentage points), e.g.
    `GateConfig(max_segment_drop=0.02)`. The learner writes why that suits the segment sizes."""

    max_segment_drop: float
    """A candidate fails when any segment metric is lower than the champion's by more than this."""
    min_segment_rows: int = 1
    """Segments with fewer eval rows are reported but not gated."""


@dataclass(frozen=True)
class RetryConfig:
    attempts: int = 3
    backoff_seconds: float = 1.0


@dataclass(frozen=True)
class PipelineConfig:
    window: DateRange
    gate: GateConfig
    champion_alias: str = "champion"
    min_rows: int = 100
    seed: int = 0
    """Passed to the training function; part of the train step's cache key."""
    retry: RetryConfig = field(default_factory=RetryConfig)
    work_dir: str = ".pipeline"
