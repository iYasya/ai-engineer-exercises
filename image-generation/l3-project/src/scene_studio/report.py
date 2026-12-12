"""Comparison report for two configurations (e.g. full steps vs a distilled few-step model)."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from PIL import Image

from scene_studio.models import ConfigReport, SceneRequest
from scene_studio.ports import ClipScorer
from scene_studio.service import SceneService


def percentile(values: Sequence[float], q: float) -> float:
    """Linear-interpolated percentile, q in [0, 100]. Raises ValueError for empty input or q out
    of range."""
    raise NotImplementedError


def cost_per_image(*, gpu_price_per_hour: float, seconds_per_image: float) -> float:
    """Amortised GPU cost of one image. The price is an input; there is no default."""
    raise NotImplementedError


def build_report(
    name: str, latencies_s: Sequence[float], clip_scores: Sequence[float], cost_per_image: float
) -> ConfigReport:
    """One row: p50/p95 latency, mean CLIPScore, given cost. Lengths of both sequences must match
    (ValueError otherwise)."""
    raise NotImplementedError


def render_markdown(rows: Sequence[ConfigReport]) -> str:
    """A markdown table, one row per configuration, with the header line
    `config | p50 latency | p95 latency | cost per image | mean CLIPScore`."""
    raise NotImplementedError


def measure_config(
    name: str,
    service: SceneService,
    cases: Sequence[tuple[Image.Image, Image.Image, SceneRequest]],
    scorer: ClipScorer,
    *,
    cost_per_image: float,
    timer: Callable[[], float],
    warmup: int = 1,
) -> ConfigReport:
    """Run every `(photo, mask, request)` case through `service.generate` and build one row.

    Latency of each call is measured with `timer` (seconds, monotonic; `time.perf_counter` in
    real runs, a scripted fake in tests). Before the measured cases, `cases[0]` is run `warmup`
    extra times (model loading, CUDA warm-up); those runs are not timed and not counted, so every
    case in `cases` gives one row entry. CLIPScore is `scorer.score(image, request.scene_prompt)` on
    the generated image. The project's run is 10 photos x 2 scenes = 20 cases per configuration
    (30-step SDXL inpainting vs a distilled few-step setup), on the same GPU.
    A blocked case raises `ContentBlockedError`: benchmark prompts must be clean.
    Raises `ValueError` when `cases` is empty or `warmup` is negative."""
    raise NotImplementedError
