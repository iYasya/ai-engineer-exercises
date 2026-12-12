"""Grid generation (criterion 1): dimensions x seeds -> examples with provenance."""

from __future__ import annotations

from collections.abc import Callable, Iterator, Mapping
from datetime import UTC, datetime

from support_synth.client import LLMClient
from support_synth.config import GenerationConfig
from support_synth.models import Dimensions, Example


def grid_cells(config: GenerationConfig) -> list[Dimensions]:
    """The full cartesian product category x persona x complexity, in a deterministic order."""
    raise NotImplementedError


def plan_cells(config: GenerationConfig) -> list[Dimensions]:
    """Exactly `config.target_size` cells: cycle through the grid, shuffled by `config.seed`, so
    coverage is even (no cell gets more than one more example than another) and the same config
    gives the same plan. An empty grid raises `ValueError`."""
    raise NotImplementedError


def render_generator_prompt(
    config: GenerationConfig, cell: Dimensions, seed_texts: list[str]
) -> tuple[str, str]:
    """`(system, user)` for one cell, selected by `config.prompts.generator`. Must mention every
    dimension value and include the seed texts as examples of style."""
    raise NotImplementedError


def _utc_now() -> datetime:
    return datetime.now(UTC)


class Generator:
    """`seed_texts` maps a seed id from `config.seed_examples` to its text (loaded from `data/`);
    `now` stamps `Provenance.created_at` (inject a fixed clock in tests)."""

    def __init__(
        self,
        client: LLMClient,
        config: GenerationConfig,
        seed_texts: Mapping[str, str],
        now: Callable[[], datetime] = _utc_now,
    ) -> None:
        self.client = client
        self.config = config
        self.seed_texts = seed_texts
        self.now = now

    def generate_one(self, index: int, cell: Dimensions) -> Example | None:
        """One question/answer pair for `cell`, with full provenance (config hash, model reported
        by the provider, prompt version, per-example seed derived from `config.seed` and `index`,
        the seed ids shown, `created_at` from `now`). Raises `KeyError` for a seed id in
        `config.seed_examples` that is missing from `seed_texts`.
        Returns None when the reply cannot be parsed as a question and an answer; transport errors
        propagate."""
        raise NotImplementedError

    def generate(self) -> Iterator[Example]:
        """Yield examples for `plan_cells(config)`, skipping unparseable replies. Never loops
        until the target is met (that would hide a broken prompt): it reports the shortfall via
        the pipeline stats instead."""
        raise NotImplementedError
