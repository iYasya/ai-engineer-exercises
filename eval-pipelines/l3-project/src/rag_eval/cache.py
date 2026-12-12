"""On-disk response cache around a `ModelClient`."""

from __future__ import annotations

from pathlib import Path

from rag_eval.ports import ModelClient, ModelRequest, ModelResponse


def cache_key(request: ModelRequest) -> str:
    """Hash over the model, parameters (max_tokens, effort), system prompt and rendered
    prompt. Any change of one of them must change the key; field order must not."""
    raise NotImplementedError


class CachedModelClient:
    """Returns the stored response on a hit and calls `inner` only on a miss.

    A failed inner call stores nothing. A corrupt cache file counts as a miss. Tracks `hits` and
    `misses` so a run can report that a rerun made no API calls."""

    def __init__(self, inner: ModelClient, directory: Path) -> None:
        self.inner = inner
        self.directory = directory
        self.hits = 0
        self.misses = 0

    def complete(self, request: ModelRequest) -> ModelResponse:
        raise NotImplementedError
