"""Comparing configs. The written report itself is a deliverable outside the scaffold."""

from __future__ import annotations

from collections.abc import Sequence

from inference_report.models import ConfigReport


def best_config(reports: Sequence[ConfigReport]) -> ConfigReport:
    """Config with the highest goodput; ties go to the lower cost per 1M tokens.

    Raises ValueError on an empty sequence.
    """
    raise NotImplementedError


def render_table(reports: Sequence[ConfigReport], baseline: str) -> str:
    """Markdown table, one row per config, with the columns `config, throughput, goodput, p95 TTFT,
    p95 ITL, $ per 1M output tokens` and each metric's change against `baseline` (a config name).
    Raises KeyError if the baseline is absent."""
    raise NotImplementedError
