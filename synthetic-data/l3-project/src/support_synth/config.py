"""The versioned generation config (criterion 1)."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from support_synth.models import Complexity


class PromptVersions(BaseModel):
    model_config = ConfigDict(frozen=True)

    generator: str  # e.g. "gen-v3"; the text lives in a file or constant keyed by this version
    judge: str


class GenerationConfig(BaseModel):
    """Everything that changes what the generator produces. Frozen: change = a new version."""

    model_config = ConfigDict(frozen=True)

    version: str  # human label, e.g. "2026-12-a"
    personas: tuple[str, ...]
    intents: tuple[str, ...]
    complexities: tuple[Complexity, ...] = ("simple", "medium", "hard")
    seed_examples: tuple[str, ...] = ()  # ids of hand-written seeds shown to the generator
    generator_model: str = "claude-opus-5-5"
    judge_model: str = "claude-opus-5-5"
    prompts: PromptVersions
    seed: int = 0
    target_size: int = Field(gt=0, default=1000)
    heldout_path: Path | None = None  # the real-data held-out set the output must not overlap

    def config_hash(self) -> str:
        """Stable SHA-256 hex of the canonical JSON of every field. The same config always gives
        the same hash; changing any field (including a prompt version) changes it."""
        raise NotImplementedError


def load_config(path: Path) -> GenerationConfig:
    """Read a JSON config. Raises `ValueError` with the file name on invalid content."""
    raise NotImplementedError
