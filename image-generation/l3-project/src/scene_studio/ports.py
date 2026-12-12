"""Protocols for everything external, so the service runs on deterministic fakes in tests."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime
from typing import Protocol

from PIL import Image

from scene_studio.models import (
    BlockedEvent,
    GenerationParams,
    GenerationRecord,
    ModelRef,
    SafetyVerdict,
)


class Inpainter(Protocol):
    """Generates a new image for the masked (255) region. May alter pixels outside the mask
    (VAE round trips do), which is why the service composites the original product back."""

    def generate(
        self,
        image: Image.Image,
        mask: Image.Image,
        prompt: str,
        model: ModelRef,
        params: GenerationParams,
    ) -> Image.Image: ...

    def environment(self) -> dict[str, str]:
        """Library versions, device and dtype, stored in the record."""
        ...


class SafetyClassifier(Protocol):
    def check_prompt(self, prompt: str) -> SafetyVerdict: ...

    def check_image(self, image: Image.Image) -> SafetyVerdict: ...


class ClipScorer(Protocol):
    def score(self, image: Image.Image, prompt: str) -> float: ...


class RecordStore(Protocol):
    def save(self, record: GenerationRecord, image: Image.Image) -> None: ...

    def get(self, image_id: str) -> GenerationRecord: ...  # raises KeyError

    def load_image(self, image_id: str) -> Image.Image: ...


class BlockLog(Protocol):
    def log(self, event: BlockedEvent) -> None: ...

    def events(self) -> Sequence[BlockedEvent]: ...


class Clock(Protocol):
    def now(self) -> datetime: ...
