"""The narration pipeline: normalise, cache, primary provider, fallback, metrics."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence

from reply_narration.cache import AudioStore
from reply_narration.metrics import Metrics
from reply_narration.models import Clock, VoiceSettings
from reply_narration.normalize import PronunciationDictionary
from reply_narration.providers import TtsProvider


class NarrationService:
    """Streams audio for a reply text."""

    def __init__(
        self,
        providers: Sequence[TtsProvider],
        store: AudioStore,
        dictionary: PronunciationDictionary,
        metrics: Metrics,
        clock: Clock,
    ) -> None:
        """`providers` is the ordered chain: the first is primary, the rest are fallbacks."""
        self._providers = providers
        self._store = store
        self._dictionary = dictionary
        self._metrics = metrics
        self._clock = clock

    def narrate(self, text: str, settings: VoiceSettings) -> AsyncIterator[bytes]:
        """Yield audio chunks for `text`.

        Order: `normalize_text`, then the dictionary, then the cache lookup (record hit/miss).
        On a hit, replay the stored bytes in chunks. On a miss, stream from the first provider
        that works and store the full audio only after the stream completes. Record TTFA at the
        first yielded chunk. If a provider raises `ProviderError` before any chunk was yielded,
        record a fallback and try the next one; after the first chunk, the error propagates
        (the client already has audio). All providers failing re-raises the last `ProviderError`.
        A client that disconnects mid-stream must not leave a partial entry in the cache.
        """
        raise NotImplementedError
