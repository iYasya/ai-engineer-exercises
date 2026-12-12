"""VLM captions as the text-embedding alternative to direct image search.

Captioning ~10k catalogue images is a bulk job, so it runs on `claude-haiku-5-5` through the
Message Batches API (50% off, ~$2 in total) instead of the repo default `claude-opus-5-5`.
The model id comes from `config.Settings.caption_model`, not from a literal in a call.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Literal, Protocol

from anthropic import Anthropic


class Captioner(Protocol):
    def caption_many(self, images: Mapping[str, bytes]) -> dict[str, str]:
        """Captions for every `product_id -> image bytes` entry, in one bulk run. A one-paragraph
        description that names visible text, colours and small attributes; the result is keyed by
        the same ids (never by position). An image that could not be captioned is missing from
        the result."""
        ...

    def caption(self, image_bytes: bytes) -> str:
        """One caption right away (a query photo); not the batch path."""
        ...


class FakeCaptioner:
    """Returns a scripted caption per image bytes, else `default`. Counts calls (cost proxy):
    `calls` counts images, `batches` counts `caption_many` runs. Test infrastructure."""

    def __init__(
        self, captions: dict[bytes, str] | None = None, default: str = "a product"
    ) -> None:
        self._captions = captions or {}
        self._default = default
        self.calls = 0
        self.batches = 0

    def caption(self, image_bytes: bytes) -> str:
        self.calls += 1
        return self._captions.get(image_bytes, self._default)

    def caption_many(self, images: Mapping[str, bytes]) -> dict[str, str]:
        self.batches += 1
        return {pid: self.caption(data) for pid, data in images.items()}


class ClaudeCaptioner:
    """`Captioner` over the Anthropic API, model from `Settings.caption_model` (default
    `claude-haiku-5-5`, chosen because captioning many images is a bulk role).

    `caption_many` submits one Message Batches request per image (`custom_id` = product id, the
    image as a base64 content block before the text; detect the media type from the bytes), polls
    until the batch has ended and maps results back by `custom_id`; `errored` / `expired` ones
    are left out of the result. `caption` is a plain Messages call. `live` tests only.

    Haiku 5.5: no `temperature` (non-default values are rejected). Every request sends
    `thinking={"type": thinking}` and `output_config={"effort": effort}`. Thinking is on by default
    on Haiku 5.5 and counts toward `max_tokens`; the default `"disabled"` (accepted only at effort
    `high` or lower, so `"disabled"` with `"xhigh"` / `"max"` raises `ValueError` here) keeps the
    1024-token budget for the caption itself. With `"adaptive"`, raise `max_tokens` (~16000).
    Effort `low` is enough for captions. Price per
    token is an explicit input of the cost report, not a constant here: both paths add each
    response's `usage.input_tokens` / `usage.output_tokens` to the running totals below.
    """

    input_tokens: int
    output_tokens: int

    def __init__(
        self,
        client: Anthropic,
        model: str,
        *,
        max_tokens: int = 1024,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
        thinking: Literal["disabled", "adaptive"] = "disabled",
        poll_seconds: float = 30.0,
    ) -> None:
        raise NotImplementedError

    def caption_many(self, images: Mapping[str, bytes]) -> dict[str, str]:
        raise NotImplementedError

    def caption(self, image_bytes: bytes) -> str:
        raise NotImplementedError
