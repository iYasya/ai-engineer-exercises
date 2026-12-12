"""Plain data types shared by the whole platform."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

Metrics = dict[str, float]

# Tag and param names every tracked run must carry (criterion 1). Keep them in one place.
TAG_GIT_COMMIT = "git.commit"
TAG_GIT_DIRTY = "git.dirty"
TAG_DATA_VERSION = "data.version"
TAG_DATA_PATH = "data.path"
TAG_ENVIRONMENT = "environment"  # JSON string, see `environment.collect_environment`


@dataclass(frozen=True, slots=True)
class TrainConfig:
    """Everything that decides the trained model besides the data. All of it is logged as params."""

    n_estimators: int = 100
    max_depth: int = 3
    learning_rate: float = 0.1
    seed: int = 0
    test_size: float = 0.25


@dataclass(frozen=True, slots=True)
class DataRef:
    """A dataset file plus its DVC pointer file (`<name>.dvc`), if it is DVC-tracked."""

    path: Path
    dvc_file: Path | None = None


@dataclass(frozen=True, slots=True)
class GitState:
    commit: str
    dirty: bool


@dataclass(frozen=True, slots=True)
class ReproductionReport:
    """Result of retraining a registered model version from its logged information."""

    model_name: str
    model_version: str
    source_run_id: str
    original: Metrics
    reproduced: Metrics
    tolerance: float
    deviations: dict[str, float] = field(default_factory=dict)  # metric name -> |orig - repro|

    @property
    def within_tolerance(self) -> bool:
        return all(d <= self.tolerance for d in self.deviations.values())


@dataclass(frozen=True, slots=True)
class PromotionDecision:
    """Outcome of comparing a candidate with the current champion."""

    promoted: bool
    candidate_version: str
    champion_version: str | None
    metric: str
    candidate_value: float
    champion_value: float | None
    margin: float
    reason: str


@dataclass(frozen=True, slots=True)
class SearchResult:
    parent_run_id: str
    n_trials: int
    n_pruned: int
    best_trial_number: int
    best_params: dict[str, float | int]
    best_value: float
