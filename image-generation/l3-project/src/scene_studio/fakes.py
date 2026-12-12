"""Working fakes (test infrastructure). Deterministic, no network, no GPU."""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from datetime import UTC, datetime

import numpy as np
from PIL import Image

from scene_studio.models import (
    BlockedEvent,
    GenerationParams,
    GenerationRecord,
    ModelRef,
    SafetyVerdict,
)


def image_sha256(image: Image.Image) -> str:
    """Hash of mode, size and raw pixels (stable across PNG encoders)."""
    h = hashlib.sha256(f"{image.mode}{image.size}".encode())
    h.update(image.tobytes())
    return h.hexdigest()


class FakeInpainter:
    """Seeded noise outside the mask. Like a real VAE round trip it ALSO perturbs the pixels
    inside the keep region by +-`leak` levels, so a pipeline that skips compositing fails the
    pixel-difference test. Same inputs and seed give the same output."""

    def __init__(self, leak: int = 3) -> None:
        self.leak = leak
        self.calls = 0

    def generate(
        self,
        image: Image.Image,
        mask: Image.Image,
        prompt: str,
        model: ModelRef,
        params: GenerationParams,
    ) -> Image.Image:
        self.calls += 1
        material = f"{prompt}|{model.repo_id}|{model.revision}|{params.seed}".encode()
        seed = int.from_bytes(hashlib.sha256(material).digest()[:8], "big")
        rng = np.random.default_rng(seed)
        src = np.asarray(image.convert("RGB"), dtype=np.int16)
        bg = rng.integers(0, 256, size=src.shape, dtype=np.int16)
        leak = rng.integers(-self.leak, self.leak + 1, size=src.shape, dtype=np.int16)
        regen = (np.asarray(mask.convert("L")) > 127)[..., None]
        out = np.where(regen, bg, np.clip(src + leak, 0, 255))
        return Image.fromarray(out.astype(np.uint8), "RGB")

    def environment(self) -> dict[str, str]:
        return {"backend": "fake", "device": "cpu", "dtype": "uint8"}


class KeywordSafety:
    """Blocks prompts containing a banned word; blocks images whose mean red exceeds a bar."""

    def __init__(self, banned: Sequence[str] = ("gore",), max_mean_red: float = 250.0) -> None:
        self.banned = tuple(banned)
        self.max_mean_red = max_mean_red

    def check_prompt(self, prompt: str) -> SafetyVerdict:
        for word in self.banned:
            if word in prompt.lower():
                return SafetyVerdict(allowed=False, category=word, score=1.0)
        return SafetyVerdict(allowed=True)

    def check_image(self, image: Image.Image) -> SafetyVerdict:
        red = float(np.asarray(image.convert("RGB"))[..., 0].mean())
        if red > self.max_mean_red:
            return SafetyVerdict(allowed=False, category="red-flood", score=red / 255)
        return SafetyVerdict(allowed=True, score=red / 255)


class FakeClipScorer:
    """Score in [0, 1] derived from a hash of image and prompt; stable, meaningless."""

    def score(self, image: Image.Image, prompt: str) -> float:
        digest = hashlib.sha256(image_sha256(image).encode() + prompt.encode()).digest()
        return digest[0] / 255


class MemoryStore:
    def __init__(self) -> None:
        self._records: dict[str, GenerationRecord] = {}
        self._images: dict[str, Image.Image] = {}

    def save(self, record: GenerationRecord, image: Image.Image) -> None:
        self._records[record.image_id] = record
        self._images[record.image_id] = image.copy()

    def get(self, image_id: str) -> GenerationRecord:
        return self._records[image_id]

    def load_image(self, image_id: str) -> Image.Image:
        return self._images[image_id].copy()


class MemoryBlockLog:
    def __init__(self) -> None:
        self._events: list[BlockedEvent] = []

    def log(self, event: BlockedEvent) -> None:
        self._events.append(event)

    def events(self) -> Sequence[BlockedEvent]:
        return tuple(self._events)


class FixedClock:
    def __init__(self, at: datetime | None = None) -> None:
        self.at = at or datetime(2026, 1, 1, tzinfo=UTC)

    def now(self) -> datetime:
        return self.at
