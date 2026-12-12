"""The generation pipeline: safety -> inpaint -> composite -> safety -> record -> mark."""

from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

from scene_studio.models import GenerationRecord, SceneRequest
from scene_studio.ports import Clock, Inpainter, RecordStore
from scene_studio.safety import SafetyGate


@dataclass
class GeneratedScene:
    record: GenerationRecord
    png: bytes  # image with the AI-generated marking


class SceneService:
    def __init__(
        self, inpainter: Inpainter, gate: SafetyGate, store: RecordStore, clock: Clock
    ) -> None:
        self.inpainter = inpainter
        self.gate = gate
        self.store = store
        self.clock = clock

    def generate(
        self, photo: Image.Image, mask: Image.Image, request: SceneRequest
    ) -> GeneratedScene:
        """Run the pipeline. Order: prompt check, inpaint, composite the original product back,
        image check, build and store the GenerationRecord (hashes of input, mask and output,
        model + revision, LoRA, seed, params, environment), mark as AI-generated.
        Raises ContentBlockedError (nothing stored, event logged) and ValueError for a
        mask whose size differs from the photo or a ControlNet request lacking a scale."""
        raise NotImplementedError

    def reproduce(self, image_id: str, photo: Image.Image, mask: Image.Image) -> Image.Image:
        """Re-run the stored record's request on the same inputs. The caller passes the original
        photo and mask; their hashes must match the record (ValueError otherwise). Returns the
        regenerated image, which must equal the stored one pixel for pixel in the same
        environment. Raises KeyError for an unknown id."""
        raise NotImplementedError
