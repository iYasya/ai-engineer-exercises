"""The versioned generation config (criterion 1): dimensions (category x persona x complexity),
Bitext seeds, models and prompt versions."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from support_synth.models import Complexity

# Generation and judging are bulk roles (thousands of calls), so both default to the cheap model:
# ~$2-5 for 1,000+ examples plus judge calls. `claude-opus-5-5` ($4/$20 per MTok, thinking cannot
# be turned off) would cost about $20+ for the same run; put it in the config only where measured
# quality needs it. Model ids live in the config file, never inline in a call.
BULK_MODEL = "claude-haiku-5-5"


class PromptVersions(BaseModel):
    model_config = ConfigDict(frozen=True)

    generator: str  # e.g. "gen-v3"; the text lives in a file or constant keyed by this version
    judge: str


class GenerationConfig(BaseModel):
    """Everything that changes what the generator produces. Frozen: change = a new version."""

    model_config = ConfigDict(frozen=True)

    version: str  # human label, e.g. "2026-12-a"
    personas: tuple[str, ...]
    categories: tuple[str, ...]  # Bitext `category` values
    complexities: tuple[Complexity, ...] = ("simple", "medium", "hard")
    seed_examples: tuple[str, ...] = ()  # ids of Bitext seed rows shown to the generator
    generator_model: str = BULK_MODEL
    judge_model: str = BULK_MODEL
    prompts: PromptVersions
    seed: int = 0
    target_size: int = Field(gt=0, default=1000)
    # the 500 held-out real Bitext questions the output must not overlap
    heldout_path: Path | None = None

    def config_hash(self) -> str:
        """Stable SHA-256 hex of the canonical JSON of every field. The same config always gives
        the same hash; changing any field (including a prompt version) changes it."""
        raise NotImplementedError


def load_config(path: Path) -> GenerationConfig:
    """Read a JSON config. Raises `ValueError` with the file name on invalid content."""
    raise NotImplementedError
