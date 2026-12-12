"""VLM clients behind one Protocol, so the auditor and the eval never touch an SDK directly."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, Protocol

from anthropic import AsyncAnthropic
from openai import AsyncOpenAI
from PIL import Image

from shelf_audit.models import BoxFormat
from shelf_audit.settings import ANTHROPIC_MODEL


@dataclass(frozen=True)
class VlmReply:
    """Raw reply: the JSON text the model produced and token usage."""

    text: str
    input_tokens: int
    output_tokens: int
    latency_s: float


class VlmClient(Protocol):
    """A vision model that answers one prompt about one or more images."""

    name: str
    box_format: BoxFormat

    async def complete(self, system: str, prompt: str, images: Sequence[Image.Image]) -> VlmReply:
        """Send `images` (in order) with `prompt`; `system` carries the trusted rules.

        Raises the SDK's errors unchanged; retries/fallback are not this layer's job.
        """
        ...


class AnthropicVlm:
    """Claude through the Messages API (images as base64 content blocks before the text).

    Prefer `messages.parse(output_format=RawReport)` for the JSON. Default model
    `settings.ANTHROPIC_MODEL` (`claude-opus-5-5`, the main answer role where quality matters).
    Thinking cannot be disabled on it and counts toward `max_tokens`, so keep
    `max_tokens` around 16000 and tune cost with `effort`; do not send `temperature` (rejected).
    Ask for absolute pixel coordinates in the prompt (Claude does poorly with 0-1000 ones).

    Boxes are absolute pixels of the image Claude actually looked at. Claude silently downscales
    an image over its limits (see `preprocess.claude_fit_size`), which would shift every box, so
    `complete` raises `ValueError` for an image whose `claude_fit_size` differs from its size:
    the preprocessing policy must send images that already fit.
    """

    box_format = BoxFormat.ABS_SENT_XYXY

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str = ANTHROPIC_MODEL,
        *,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "medium",
    ) -> None:
        self.client = client
        self.name = model
        self.max_tokens = max_tokens
        self.effort = effort

    async def complete(self, system: str, prompt: str, images: Sequence[Image.Image]) -> VlmReply:
        """Sends `effort` as `output_config={"effort": ...}` and returns the JSON text and usage.
        Raises `ValueError` for an image Claude would resize (see the class docstring)."""
        raise NotImplementedError


class OpenAiCompatVlm:
    """An open VLM behind an OpenAI-compatible server (vLLM), images as `image_url` data URLs.

    `base_url` (`settings.VLLM_BASE_URL`) points at the vLLM server running Qwen2.5-VL-3B
    (`settings.VLLM_MODEL`), which needs a GPU: start it yourself on a free Colab T4, as in task 2,
    and expose it to your machine. The box format depends on the model family: set it per model.
    """

    def __init__(self, client: AsyncOpenAI, model: str, box_format: BoxFormat) -> None:
        self.client = client
        self.name = model
        self.box_format = box_format

    async def complete(self, system: str, prompt: str, images: Sequence[Image.Image]) -> VlmReply:
        raise NotImplementedError


class FakeVlm:
    """Deterministic test double: returns scripted replies in order and records the calls."""

    def __init__(
        self,
        replies: Sequence[str],
        box_format: BoxFormat = BoxFormat.PIXEL_XYXY,
        name: str = "fake-vlm",
    ) -> None:
        self._replies = list(replies)
        self.box_format = box_format
        self.name = name
        self.calls: list[tuple[str, str, list[tuple[int, int]]]] = []

    async def complete(self, system: str, prompt: str, images: Sequence[Image.Image]) -> VlmReply:
        self.calls.append((system, prompt, [im.size for im in images]))
        if not self._replies:
            raise AssertionError("FakeVlm has no scripted replies left")
        return VlmReply(self._replies.pop(0), input_tokens=100, output_tokens=20, latency_s=0.0)
