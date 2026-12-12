from __future__ import annotations

from retrain_pipeline.config import GateConfig
from retrain_pipeline.models import EvalReport, GateReport


def evaluate_gate(
    candidate: EvalReport, champion: EvalReport | None, config: GateConfig
) -> GateReport:
    """Decide whether `candidate` may be registered.

    - No champion: pass (first model) and say so in `reasons`.
    - Otherwise pass only if `candidate.overall` is strictly greater than the champion's AND no
      segment with at least `config.min_segment_rows` rows dropped by more than
      `config.max_segment_drop`. A segment missing from the candidate counts as a regression.
    - Always return a report: `regressions` lists the offending segments, `reasons` is
      human-readable and non-empty when `passed` is False. Never raises on a rejection.
    """
    raise NotImplementedError


def render_report(report: GateReport) -> str:
    """Plain-text report printed when the pipeline ends without registering."""
    raise NotImplementedError
