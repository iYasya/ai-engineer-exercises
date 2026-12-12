"""Safety gate in front of and behind the generator."""

from __future__ import annotations

from PIL import Image

from scene_studio.models import SafetyVerdict
from scene_studio.ports import BlockLog, Clock, SafetyClassifier


class ContentBlockedError(Exception):
    """Raised when a prompt or an image is blocked; carries the verdict and the stage."""

    def __init__(self, stage: str, verdict: SafetyVerdict) -> None:
        super().__init__(f"{stage} blocked: {verdict.category}")
        self.stage = stage
        self.verdict = verdict


class SafetyGate:
    def __init__(self, classifier: SafetyClassifier, log: BlockLog, clock: Clock) -> None:
        self.classifier = classifier
        self.log = log
        self.clock = clock

    def check_prompt(self, prompt: str) -> None:
        """Pass silently when allowed. When blocked: write a BlockedEvent (stage "prompt") to the
        log and raise ContentBlockedError. The event must not store the full prompt if it may
        itself be harmful: decide and document what `detail` contains."""
        raise NotImplementedError

    def check_image(self, image: Image.Image) -> None:
        """Same contract for generated images (stage "image"); a blocked image is never stored."""
        raise NotImplementedError
