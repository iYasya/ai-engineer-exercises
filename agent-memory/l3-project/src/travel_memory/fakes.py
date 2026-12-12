"""Deterministic test infrastructure (already working): no network, no real model."""

from __future__ import annotations

import hashlib
import math
import re
from collections.abc import Sequence

from travel_memory.models import Message


class WordTokenCounter:
    """One token per whitespace-separated word. Cheap and predictable for budget tests."""

    def count(self, text: str) -> int:
        return len(text.split())


class HashEmbedder:
    """Bag-of-words hashing embedder: texts that share words get a high cosine similarity."""

    def __init__(self, dimensions: int = 64) -> None:
        self.dimensions = dimensions

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        return [self._one(t) for t in texts]

    def _one(self, text: str) -> list[float]:
        vec = [0.0] * self.dimensions
        for word in re.findall(r"[a-z0-9]+", text.lower()):
            digest = hashlib.sha256(word.encode()).digest()
            vec[int.from_bytes(digest[:4], "big") % self.dimensions] += 1.0
        norm = math.sqrt(sum(x * x for x in vec)) or 1.0
        return [x / norm for x in vec]


class ScriptedChatModel:
    """Returns the scripted replies in order and records every call as `(system, messages)`.
    With `echo_context=True` and no script left it answers with the context it was given, so a
    test can check what the agent actually put in front of the model."""

    def __init__(self, replies: Sequence[str] = (), *, echo_context: bool = False) -> None:
        self._replies = list(replies)
        self._echo = echo_context
        self.calls: list[tuple[str, list[Message]]] = []

    def complete(self, system: str, messages: Sequence[Message]) -> str:
        self.calls.append((system, list(messages)))
        if self._replies:
            return self._replies.pop(0)
        if self._echo:
            return system + "\n" + "\n".join(str(m.content) for m in messages)
        raise AssertionError("ScriptedChatModel ran out of replies")
