"""Async client for the inference service (uses the generated stubs from `gen/`)."""

from __future__ import annotations

from collections.abc import AsyncIterator


class InferenceClient:
    def __init__(self, target: str, token: str) -> None:
        self.target = target
        self.token = token

    async def summarize(self, document_id: str, *, deadline_seconds: float) -> AsyncIterator[str]:
        """Stream tokens with a deadline (`deadline_seconds`). Surface `DEADLINE_EXCEEDED` and
        `NOT_FOUND` as clear Python exceptions."""
        raise NotImplementedError
        yield ""  # pragma: no cover - makes this an async generator for the type checker
