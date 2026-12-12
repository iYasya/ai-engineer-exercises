"""Step 1: log every prediction with model version and features; join labels as they arrive."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime
from typing import Any

from model_monitor.models import LabelRecord, PredictionRecord
from model_monitor.store import MonitoringStore


class PredictionLogger:
    def __init__(
        self,
        store: MonitoringStore,
        model_version: str,
        clock: Callable[[], datetime],
    ) -> None:
        self.store = store
        self.model_version = model_version
        self.clock = clock

    def log(self, request_id: str, features: dict[str, Any], score: float) -> PredictionRecord:
        """Build a `PredictionRecord` stamped with this logger's version and `clock()` (an aware
        UTC datetime; the record rejects naive ones), store it
        and return it. Raises `DuplicateRequestError` on a repeated `request_id` and
        `ValueError` when `score` is outside [0, 1] or `features` is empty. Must not mutate
        `features`."""
        raise NotImplementedError

    def attach_label(self, request_id: str, label: int) -> LabelRecord:
        """Store the delayed label with `clock()` as `labelled_at`. Raises `UnknownRequestError`
        for a request that was never logged; the first label wins on repeats."""
        raise NotImplementedError
