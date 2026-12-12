"""Real inpainting backend on diffusers (SDXL inpainting or ControlNet). Needs the `diffusion`
extra and a GPU; import heavy libraries inside functions so the package imports without them."""

from __future__ import annotations

from PIL import Image

from scene_studio.models import GenerationParams, ModelRef, SafetyVerdict


class DiffusersInpainter:
    """Implements the `Inpainter` protocol."""

    def __init__(self, device: str = "cuda") -> None:
        self.device = device

    def generate(
        self,
        image: Image.Image,
        mask: Image.Image,
        prompt: str,
        model: ModelRef,
        params: GenerationParams,
    ) -> Image.Image:
        """Load the pipeline pinned to `model.revision`, apply the LoRA at `lora_scale`, set the
        scheduler named in params, and run with `torch.Generator(device).manual_seed(seed)`."""
        raise NotImplementedError

    def environment(self) -> dict[str, str]:
        """torch / diffusers versions, device, dtype."""
        raise NotImplementedError


class TorchmetricsClipScorer:
    """Implements `ClipScorer` with torchmetrics `CLIPScore`."""

    def score(self, image: Image.Image, prompt: str) -> float:
        raise NotImplementedError


class TransformersSafetyClassifier:
    """Implements `SafetyClassifier` with two Hugging Face classifiers via `transformers`
    pipelines: a text-classification model for prompts and an image-classification model for
    generated images (for example an NSFW detector), each pinned to a revision.

    Load lazily on first use (model download = network, `heavy` tests only). A label in
    `blocked_labels` with a score >= `threshold` blocks, with that label as `category`.
    """

    def __init__(
        self,
        *,
        prompt_model: str,
        prompt_revision: str,
        image_model: str,
        image_revision: str,
        blocked_labels: frozenset[str],
        threshold: float,
        device: str = "cuda",
    ) -> None:
        raise NotImplementedError

    def check_prompt(self, prompt: str) -> SafetyVerdict:
        raise NotImplementedError

    def check_image(self, image: Image.Image) -> SafetyVerdict:
        raise NotImplementedError
