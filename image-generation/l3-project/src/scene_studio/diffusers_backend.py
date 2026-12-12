"""Real inpainting backend on diffusers (SDXL inpainting or ControlNet). Needs the `diffusion`
extra and a GPU; import heavy libraries inside functions so the package imports without them."""

from __future__ import annotations

from PIL import Image

from scene_studio.models import GenerationParams, ModelRef, SafetyVerdict

SAFETY_CHECKER_ID = "CompVis/stable-diffusion-safety-checker"  # the image check; pin a revision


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
        scheduler named in params, and run with `torch.Generator(device).manual_seed(seed)`.
        The same method serves both configurations of the report: 30-step SDXL inpainting and a
        distilled few-step setup (SDXL-Lightning or LCM-LoRA, 4-8 steps, its own scheduler and
        guidance in `params`), on the same GPU (a free Colab T4 or a rented L4)."""
        raise NotImplementedError

    def environment(self) -> dict[str, str]:
        """torch / diffusers versions, device, dtype."""
        raise NotImplementedError


class TorchmetricsClipScorer:
    """Implements `ClipScorer` with torchmetrics `CLIPScore`."""

    def score(self, image: Image.Image, prompt: str) -> float:
        raise NotImplementedError


class TransformersSafetyClassifier:
    """Implements `SafetyClassifier`: a `transformers` text-classification pipeline for prompts
    (you pick and pin the model) and `SAFETY_CHECKER_ID` (`CompVis/stable-diffusion-safety-checker`,
    `StableDiffusionSafetyChecker` plus its CLIP feature extractor) as the check on generated
    images, each pinned to a revision.

    Load lazily on first use (model download = network, `heavy` tests only). For prompts, a
    label in `blocked_labels` with a score >= `threshold` blocks, with that label as `category`.
    The image checker returns a per-image NSFW flag; a flagged image is blocked with category
    "nsfw". The verdict never carries the prompt or the image.
    """

    def __init__(
        self,
        *,
        prompt_model: str,
        prompt_revision: str,
        image_revision: str,
        image_model: str = SAFETY_CHECKER_ID,
        blocked_labels: frozenset[str],
        threshold: float,
        device: str = "cuda",
    ) -> None:
        raise NotImplementedError

    def check_prompt(self, prompt: str) -> SafetyVerdict:
        raise NotImplementedError

    def check_image(self, image: Image.Image) -> SafetyVerdict:
        raise NotImplementedError
