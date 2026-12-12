"""Training configuration loaded from YAML."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field


class TrainConfig(BaseModel):
    """Everything a training run depends on, so a run is reproducible from the file alone.

    `base_model` and `dataset_id` are Hub ids; `base_model_revision` and `dataset_revision` pin
    them (commit hash or tag). Fields below are the minimum; add what your `TrainingArguments`
    need.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    base_model: str
    base_model_revision: str
    dataset_id: str
    dataset_revision: str
    labels: list[str] = Field(min_length=2)
    max_length: int = Field(gt=0)
    seed: int
    learning_rate: float = Field(gt=0)
    num_epochs: int = Field(gt=0)
    batch_size: int = Field(gt=0)
    output_dir: Path
    num_proc: int = Field(default=1, ge=1)


def load_config(path: Path) -> TrainConfig:
    """Read a YAML file into a `TrainConfig`.

    Raises `FileNotFoundError` for a missing file and `pydantic.ValidationError` for unknown or
    invalid keys (extra keys are forbidden, so a typo never silently falls back to a default).
    Use `yaml.safe_load`, never `yaml.load`.
    """
    raise NotImplementedError
