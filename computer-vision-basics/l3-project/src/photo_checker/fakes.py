"""Working, deterministic test doubles (the only implemented code here besides types).

They only use `len(batch)`, so a torch tensor or any sized object works and no torch install is
required to use them. Each keeps the last batch it received in `last_batch`, so a test can compare
the served tensor with the training one (`torch.equal`).
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from photo_checker.models import Box, ClassPrediction, Detection, DetectionLabel
from photo_checker.preprocessing import PreprocessSpec

TEST_SPEC = PreprocessSpec(size=(64, 64), mean=(0.5, 0.5, 0.5), std=(0.25, 0.25, 0.25))


class FakeClassifier:
    """Returns the same prediction for every row."""

    def __init__(self, category: str = "shoes", score: float = 0.9) -> None:
        self.spec = TEST_SPEC
        self._prediction = ClassPrediction(category=category, score=score)
        self.calls = 0
        self.last_batch: Any = None

    def predict(self, batch: Any) -> list[ClassPrediction]:
        self.calls += 1
        self.last_batch = batch
        return [self._prediction for _ in range(len(batch))]


class FakeDetector:
    """Returns the scripted detections (model-input pixels) for every row."""

    def __init__(self, detections: Sequence[Detection] | None = None) -> None:
        self.spec = TEST_SPEC
        self._detections = list(
            detections
            if detections is not None
            else [Detection(DetectionLabel.PRODUCT, 0.8, Box(8.0, 8.0, 56.0, 56.0))]
        )
        self.calls = 0
        self.last_batch: Any = None

    def detect(self, batch: Any) -> list[list[Detection]]:
        self.calls += 1
        self.last_batch = batch
        return [list(self._detections) for _ in range(len(batch))]
