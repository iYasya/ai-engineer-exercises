"""Command line: `gpu-fit CONFIG_JSON --gpu-vram-gb ... --gpu-bandwidth-gb-s ...`."""

from __future__ import annotations

from collections.abc import Sequence

from gpu_fit.models import FitReport


def format_report(report: FitReport) -> str:
    """Human-readable table: weights, KV cache, headroom, total, fits, min TP, decode bound."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments (config path, GPU specs, dtype, context length, concurrency, headroom),
    print `format_report`, and return the exit code: 0 when it fits, 1 when it does not,
    2 on bad input (message on stderr)."""
    raise NotImplementedError
