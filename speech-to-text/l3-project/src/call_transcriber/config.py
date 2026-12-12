"""Engine selection by config. Prices are inputs: nothing is assumed."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class Settings(BaseModel):
    engine: Literal["local", "api"]
    # local: a faster-whisper model size, e.g. "small"; api: a provider model name.
    model: str
    # Cost of one audio hour. For an API it is the price list; for a local engine the learner's
    # own estimate (for example GPU hour price / throughput). Fill it in, there is no default.
    cost_per_audio_hour: float = Field(ge=0)
    chunk_seconds: float = Field(default=600.0, gt=0)
    overlap_seconds: float = Field(default=5.0, ge=0)
    vad_filter: bool = True
    initial_prompt: str | None = None


def load_settings(path: Path) -> Settings:
    """Read a TOML file into `Settings`.

    Raises `pydantic.ValidationError` for an unknown engine or a missing price, and
    `FileNotFoundError` when `path` does not exist.
    """
    raise NotImplementedError
