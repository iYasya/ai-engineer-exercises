"""VLM captions as the text-embedding alternative to direct CLIP search."""

from __future__ import annotations

from typing import Literal, Protocol

from anthropic import Anthropic


class Captioner(Protocol):
    def caption(self, image_bytes: bytes) -> str:
        """A one-paragraph description that names visible text, colours and small attributes."""
        ...


class FakeCaptioner:
    """Returns a scripted caption per image bytes, else `default`. Counts calls (cost proxy)."""

    def __init__(
        self, captions: dict[bytes, str] | None = None, default: str = "a product"
    ) -> None:
        self._captions = captions or {}
        self._default = default
        self.calls = 0

    def caption(self, image_bytes: bytes) -> str:
        self.calls += 1
        return self._captions.get(image_bytes, self._default)


class ClaudeCaptioner:
    """`Captioner` over the Anthropic Messages API (default model `claude-opus-5-5`) with the
    image as a base64 content block before the text. Detect the media type from the bytes.
    `live` tests only. Thinking cannot be disabled on `claude-opus-5-5` and counts toward
    `max_tokens`, so keep it around 16000 and lower `effort` for cheap captions; do not send
    `temperature` (rejected). Price per token is an explicit input of the cost report, not a
    constant here: `caption` adds each response's `usage.input_tokens` / `usage.output_tokens`
    to the running totals below, which the cost report multiplies by those prices."""

    input_tokens: int
    output_tokens: int

    def __init__(
        self,
        client: Anthropic,
        model: str = "claude-opus-5-5",
        *,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
    ) -> None:
        raise NotImplementedError

    def caption(self, image_bytes: bytes) -> str:
        raise NotImplementedError
