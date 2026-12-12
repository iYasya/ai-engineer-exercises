"""In-flight stream accounting and graceful shutdown: the core of the rolling-update guarantee."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager


class StreamTracker:
    """Counts active streams and implements drain-on-SIGTERM.

    The in-flight count is also the metric the HPA scales on (`gateway_inflight_requests`).
    """

    @property
    def inflight(self) -> int:
        """Number of streams currently open."""
        raise NotImplementedError

    @property
    def draining(self) -> bool:
        """True once `begin_drain` was called."""
        raise NotImplementedError

    @contextmanager
    def track(self) -> Iterator[None]:
        """Count one stream for the duration of the `with` block, also on exceptions.

        Raises:
            RuntimeError: draining already started. The API maps this to 503 so a request that
                raced past the endpoint removal is retried on another pod instead of being cut.
        """
        raise NotImplementedError
        yield

    def begin_drain(self) -> None:
        """Stop accepting new streams (idempotent). Readiness starts failing at the same moment."""
        raise NotImplementedError

    async def wait_drained(self, timeout_seconds: float) -> bool:
        """Wait until `inflight == 0`. Return False if the timeout elapsed first (then the
        remaining streams are the ones that will be cut)."""
        raise NotImplementedError
