"""Entry points: the one-command build and the loss-mask script."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from sft_pipeline.hub import DatasetVersion, HubClient
from sft_pipeline.masking import ChatTokenizer
from sft_pipeline.report import FilterReport


@dataclass(frozen=True)
class BuildConfig:
    """Every knob `build` needs, so one command reproduces the dataset. Thresholds have no
    defaults: the values you choose (and why) belong in your build command or config."""

    raw_logs: Path  # JSONL of `RawLog`
    out_dir: Path
    repo_id: str | None  # None means do not publish
    val_fraction: float
    test_fraction: float
    min_tokens: int
    max_tokens: int
    pii_patterns: tuple[str, ...]  # regexes for `filters.pii_filter`
    forbidden_phrases: tuple[str, ...]  # for `filters.quality_filter`
    min_answer_chars: int
    near_dup_threshold: float
    seed: int = 0


def build(
    config: BuildConfig, *, tokenizer: ChatTokenizer, hub: HubClient | None
) -> tuple[DatasetVersion, FilterReport]:
    """Whole pipeline: load logs, convert, validate, split by customer, run filters (dedup,
    near dedup, length, PII, quality, decontamination of train against val and test; every
    threshold comes from `config`, token counts from `tokenizer`), write the versioned
    dataset, print the report and, when `config.repo_id` and `hub` are set, publish it (one commit
    tagged with the version).
    Raises `ValueError` if `repo_id` is set without a `hub`."""
    raise NotImplementedError


def show_example(tokenizer: ChatTokenizer, dataset_dir: Path, index: int = 0) -> str:
    """Return the rendered example `index` of `train.jsonl` with its loss mask
    (see `masking.render_masked`). `IndexError` if the split is smaller."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`sft-pipeline build ...` and `sft-pipeline show ...`; builds the real tokenizer
    (`transformers.AutoTokenizer`) and `HfDatasetHub` lazily, only here.
    Returns the exit code."""
    raise NotImplementedError
