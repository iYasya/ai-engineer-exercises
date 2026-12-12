"""Comparison report for two configurations (own GPU vs hosted API)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Pricing:
    """Explicit inputs; the scaffold has no defaults, take them from your GPU rental invoice or
    the vendor price page."""

    gpu_usd_per_hour: float | None = None  # self-hosted
    api_usd_per_second: float | None = None  # hosted


@dataclass(frozen=True)
class ConfigRun:
    """Measurements of one configuration over the same set of inputs."""

    name: str
    generation_seconds: list[float]
    clip_seconds: list[float]  # duration of each output clip (frames / fps)
    neighbour_consistency: list[float]  # `consistency_score` per clip
    peak_vram_bytes: list[int] | None  # self-hosted only
    pricing: Pricing


@dataclass(frozen=True)
class ConfigSummary:
    name: str
    mean_generation_seconds: float
    cost_per_video_second_usd: float
    mean_consistency: float
    max_peak_vram_bytes: int | None


def cost_per_video_second(run: ConfigRun) -> float:
    """Total cost divided by total clip seconds.

    Self-hosted: sum(generation_seconds) / 3600 * gpu_usd_per_hour. Hosted:
    sum(clip_seconds) * api_usd_per_second. Raises `ValueError` if the needed price is missing,
    or `clip_seconds` sums to zero.
    """
    raise NotImplementedError


def summarise(run: ConfigRun) -> ConfigSummary:
    """Raises `ValueError` for an empty run or lists of different lengths."""
    raise NotImplementedError


def render_report(a: ConfigRun, b: ConfigRun) -> str:
    """Markdown table comparing the two summaries (time, cost per video second, consistency and,
    where present, peak VRAM), followed by the caveats you observed."""
    raise NotImplementedError
