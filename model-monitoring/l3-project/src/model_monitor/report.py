"""Step 3: report with trends per model version (Markdown or HTML; a dashboard is optional)."""

from __future__ import annotations

from collections.abc import Sequence

from model_monitor.store import MonitoringStore


def build_report(
    store: MonitoringStore, model_versions: Sequence[str], features: Sequence[str]
) -> str:
    """One section per model version: drift trend per feature in `features` (`drift_history`),
    quality failures (`quality_history`), weekly precision/recall (`performance_history`) and
    fired alerts. Versions are never mixed in one series. A version with no data renders an
    explicit 'no data' line instead of failing."""
    raise NotImplementedError
