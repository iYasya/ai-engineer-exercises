"""Audio cache keyed by text + voice + settings."""

from __future__ import annotations

from typing import Protocol

from reply_narration.models import VoiceSettings


class AudioStore(Protocol):
    """Storage behind the cache. The in-memory fake lives in `tests/fakes.py`."""

    async def get(self, key: str) -> bytes | None: ...

    async def put(self, key: str, audio: bytes) -> None: ...


def cache_key(text: str, settings: VoiceSettings) -> str:
    """Stable hex digest over the text and *every* field of `settings`.

    Same inputs give the same key across processes (no `hash()`); any differing field gives a
    different key. The text must be the normalised text that is actually spoken.
    """
    raise NotImplementedError


class LruAudioStore:
    """In-process `AudioStore` for the running service: least recently used entries are evicted
    beyond `max_entries`. Raises `ValueError` when `max_entries < 1`."""

    def __init__(self, max_entries: int) -> None:
        raise NotImplementedError

    async def get(self, key: str) -> bytes | None:
        raise NotImplementedError

    async def put(self, key: str, audio: bytes) -> None:
        raise NotImplementedError
