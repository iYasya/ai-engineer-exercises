"""Safety checks for prompts and input images, and the log of blocked requests."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol

from ad_clips.models import ClipRequest


class BlockReason(StrEnum):
    REAL_PERSON_NO_CONSENT = "real_person_no_consent"
    UNSAFE_PROMPT = "unsafe_prompt"
    UNSAFE_IMAGE = "unsafe_image"


@dataclass(frozen=True)
class SafetyVerdict:
    allowed: bool
    reasons: tuple[BlockReason, ...] = ()


class ImageAnalyzer(Protocol):
    """Looks at an image (face detector, moderation model or a vision LLM). A detected face
    counts as a real person."""

    def contains_real_person(self, image: bytes) -> bool: ...

    def is_unsafe(self, image: bytes) -> bool: ...


class PromptModerator(Protocol):
    def is_unsafe(self, prompt: str) -> bool: ...


class FakeImageAnalyzer:
    """Test infrastructure (already working): the image bytes decide. `b"PERSON"` inside the
    image means a real person, `b"UNSAFE"` means unsafe content."""

    def contains_real_person(self, image: bytes) -> bool:
        return b"PERSON" in image

    def is_unsafe(self, image: bytes) -> bool:
        return b"UNSAFE" in image


class FakePromptModerator:
    """Test infrastructure (already working): a prompt containing `unsafe` is unsafe."""

    def is_unsafe(self, prompt: str) -> bool:
        return "unsafe" in prompt.lower()


class ModelImageAnalyzer:
    """The real `ImageAnalyzer`: a person/face detector and an image-moderation classifier from
    Hugging Face via `transformers` pipelines (`gpu` extra, lazy imports, pinned revisions; model
    download = network, `gpu` tests only). `threshold` is the minimum score that counts."""

    def __init__(
        self,
        *,
        person_model: str,
        person_revision: str,
        moderation_model: str,
        moderation_revision: str,
        threshold: float,
    ) -> None:
        raise NotImplementedError

    def contains_real_person(self, image: bytes) -> bool:
        raise NotImplementedError

    def is_unsafe(self, image: bytes) -> bool:
        raise NotImplementedError


class ModelPromptModerator:
    """The real `PromptModerator`: a text-classification model (pinned revision) or a hosted
    moderation endpoint; `blocked_labels` at or above `threshold` make a prompt unsafe."""

    def __init__(
        self, *, model: str, revision: str, blocked_labels: frozenset[str], threshold: float
    ) -> None:
        raise NotImplementedError

    def is_unsafe(self, prompt: str) -> bool:
        raise NotImplementedError


@dataclass(frozen=True)
class BlockedRecord:
    job_id: str
    reasons: tuple[BlockReason, ...]
    input_image_sha256: str


class BlockLog(Protocol):
    def record(self, entry: BlockedRecord) -> None: ...

    def entries(self) -> list[BlockedRecord]: ...


class InMemoryBlockLog:
    """Test infrastructure (already working)."""

    def __init__(self) -> None:
        self._entries: list[BlockedRecord] = []

    def record(self, entry: BlockedRecord) -> None:
        self._entries.append(entry)

    def entries(self) -> list[BlockedRecord]:
        return list(self._entries)


class SafetyChecker:
    def __init__(self, images: ImageAnalyzer, prompts: PromptModerator, log: BlockLog) -> None:
        raise NotImplementedError

    def check(self, job_id: str, request: ClipRequest) -> SafetyVerdict:
        """Check the prompt and the image.

        A detected face (`contains_real_person`) with `request.consent_confirmed` False is blocked
        with `REAL_PERSON_NO_CONSENT`; with consent confirmed the face alone does not block. All
        applicable reasons are collected, not just the first. Every blocked request is written to
        the log (job id, reasons, image hash) and never contains the image bytes or the prompt
        text.
        """
        raise NotImplementedError
